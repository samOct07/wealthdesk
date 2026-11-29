"""
WealthDesk — Session 9: LangSmith Datasets + evaluate()
========================================================

What this script does
  Upgrades the hand-rolled evaluation loop from evaluate.py to use
  LangSmith's native evaluate() API.

  Instead of printing results to the terminal and losing them, every
  experiment run is stored in LangSmith under a named Dataset.
  Results appear in the Experiments tab — versioned, comparable, shareable.
  Run it after any change to the agent and compare the two runs side-by-side.

Three new concepts vs evaluate.py
  1. Dataset   -- named collection of examples stored in LangSmith.
                  Created once from golden_dataset.json, reused every run.
  2. Target    -- a plain Python function (inputs: dict) -> (outputs: dict).
                  evaluate() calls it once per dataset example.
  3. Evaluator -- a plain Python function (run, example) -> {key, score}.
                  evaluate() calls it on every (run, example) pair after the
                  target runs. Results appear as columns in the Experiments tab.

Two evaluators in this script
  route_evaluator    -- deterministic Python: did the agent route correctly?
                        score 0 or 1; no LLM call needed.
  quality_evaluator  -- LLM judge (same qwen/qwen3.8-27b as evaluate.py)
                        score 1-5 for SIMPLE; keyword check for COMPLEX/OOS.
  hallucination_evaluator -- reuses _load_valid_rates() + _extract_rates()
                        from the compliance node (s09/solution/wealthdesk/nodes.py).
                        score 1 = no hallucinated rates; 0 = hallucinated rate found.

Run
  python s09/evaluate_langsmith.py

  Requires GROQ_API_KEY and LANGSMITH_API_KEY in .env.
  LANGSMITH_TRACING does NOT need to be true -- this script talks to LangSmith
  directly via the SDK client, not via the tracing env vars.

  The MCP server (s07/solution/mcp_server.py) must be reachable.
  The vectorstore (data/vectorstore/) must be built (run data/ingest.py first).
"""

import json
import os
import sys
from pathlib import Path
from uuid import uuid4

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langsmith import Client
from langsmith.evaluation import evaluate

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")
if not LANGSMITH_API_KEY:
    raise ValueError(
        "LANGSMITH_API_KEY not found.\n"
        "Sign up at smith.langchain.com, create an API key, and add it to .env:\n"
        "  LANGSMITH_API_KEY=lsv2_pt_..."
    )

# Judge: separate model from the agent (qwen vs openai gpt-oss) to reduce bias.
JUDGE_MODEL = "qwen/qwen3.8-27b"
PASS_SCORE = 3
DATASET_NAME = "WealthDesk-S09"
DATA_DIR = Path(__file__).parent / "data"
DATASET_PATH = DATA_DIR / "golden_dataset.json"

# ---------------------------------------------------------------------------
# LangSmith client
# ---------------------------------------------------------------------------

ls_client = Client(api_key=LANGSMITH_API_KEY)

# ---------------------------------------------------------------------------
# LLM judge (same prompt as evaluate.py)
# ---------------------------------------------------------------------------

judge_llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=JUDGE_MODEL,
    temperature=0.0,
    max_tokens=300,
)

JUDGE_PROMPT = """You are evaluating a banking AI assistant's response to a customer question.

Customer question:
{question}

The response should cover these points:
{criteria_list}

Assistant response:
{response}

Score the response on a scale of 1 to 5:
  5 = Excellent: all required points covered, factually accurate, professional
  4 = Good: most points covered, minor gaps
  3 = Acceptable: the key information is present but incomplete
  2 = Poor: missing important information or contains inaccuracies
  1 = Fail: refuses to answer, wrong information, or off-topic

Reply in exactly this format (two lines, no other text):
SCORE: <integer 1-5>
REASON: <one sentence explaining the score>"""


def parse_judge_response(output: str) -> tuple[int, str]:
    score, reason = 0, "Could not parse judge output"
    for line in output.strip().splitlines():
        line = line.strip()
        if line.upper().startswith("SCORE:"):
            try:
                raw = int(line.split(":", 1)[1].strip())
                score = max(1, min(5, raw))
            except ValueError:
                pass
        elif line.upper().startswith("REASON:"):
            reason = line.split(":", 1)[1].strip()
    return score, reason


def _llm_judge(question: str, criteria: list[str], response: str) -> tuple[int, str]:
    criteria_list = (
        "\n".join(f"  - {c}" for c in criteria) if criteria else "  - (none specified)"
    )
    prompt = JUDGE_PROMPT.format(
        question=question,
        criteria_list=criteria_list,
        response=response,
    )
    # Retry up to 3 times: qwen/qwen3.8-27b occasionally returns an empty response.
    for _ in range(3):
        try:
            result = judge_llm.invoke(
                [
                    SystemMessage(
                        content="You are a strict but fair evaluation judge."
                    ),
                    HumanMessage(content=prompt),
                ]
            )
            score, reason = parse_judge_response(result.content)
            if score > 0:
                return score, reason
        except Exception as e:
            return 0, f"Judge error: {e}"
    return 0, "Judge returned empty output after 3 attempts"


# ---------------------------------------------------------------------------
# Step 1 — Create / reuse LangSmith dataset
# ---------------------------------------------------------------------------
# A LangSmith Dataset is a named collection of (inputs, outputs) examples.
# - inputs  : what we send to the target function   e.g. {"query": "..."}
# - outputs : expected values used by evaluators    e.g. {"expected_route": "SIMPLE"}
#
# create_or_get_dataset() is idempotent: if the dataset already exists it
# returns the existing one so you don't re-upload on every run.


def create_or_get_dataset(name: str, path: Path) -> str:
    """Upload golden_dataset.json to LangSmith (once). Return dataset name."""
    # Check if already exists
    existing = [d for d in ls_client.list_datasets() if d.name == name]
    if existing:
        count = existing[0].example_count or 0
        print(
            f"[LangSmith] Dataset '{name}' already exists ({count} examples). Reusing."
        )
        return name

    with open(path, encoding="utf-8") as f:
        items = json.load(f)

    dataset = ls_client.create_dataset(dataset_name=name)

    ls_client.create_examples(
        dataset_id=dataset.id,
        inputs=[{"query": item["query"]} for item in items],
        outputs=[
            {
                "expected_route": item["expected_route"],
                "category": item["category"],
                "criteria": item.get("criteria", []),
                "must_not_contain": item.get("must_not_contain", []),
            }
            for item in items
        ],
    )
    print(f"[LangSmith] Created dataset '{name}' with {len(items)} examples.")
    return name


# ---------------------------------------------------------------------------
# Step 2 — Target function
# ---------------------------------------------------------------------------
# The target function takes a dict of inputs and returns a dict of outputs.
# evaluate() calls it once per example. It must be stateless and thread-safe
# (or set max_concurrency=1 to run sequentially).
#
# We use a fresh thread_id per call so each question starts with an empty
# conversation history (same approach as evaluate.py's run_evaluation()).


def _make_target(graph):
    def run_wealthdesk(inputs: dict) -> dict:
        result = graph.invoke(
            {
                "customer_message": inputs["query"],
                "response": "",
                "compliance_status": "",  # initialize all state fields to prevent KeyError on COMPLEX/OOS routes
            },
            config={"configurable": {"thread_id": str(uuid4())}},
        )
        return {
            "response": result.get("response", ""),
            "query_type": result.get("query_type", "UNKNOWN"),
        }

    return run_wealthdesk


# ---------------------------------------------------------------------------
# Step 3 — Evaluators
# ---------------------------------------------------------------------------
# Each evaluator receives:
#   run     -- the result of the target function: has .inputs and .outputs
#   example -- the dataset row: has .inputs and .outputs
#
# Returns a dict with at least {"key": str, "score": float}.
# Optional "comment" key adds a one-line explanation visible in LangSmith.
# score is typically 0-1 (binary) or 1-5 (LLM judge scale).


def route_evaluator(run, example) -> dict:
    """Binary check: did the agent route to the expected category?"""
    expected = example.outputs.get("expected_route", "")
    actual = run.outputs.get("query_type", "UNKNOWN")
    correct = int(actual == expected)
    return {
        "key": "route_correct",
        "score": correct,
        "comment": f"expected={expected}, actual={actual}",
    }


def quality_evaluator(run, example) -> dict:
    """
    Score response quality 1-5.
    COMPLEX / OUT_OF_SCOPE: deterministic keyword check (score 1 or 5).
    SIMPLE: LLM judge (qwen/qwen3.8-27b).
    """
    response = run.outputs.get("response", "")
    criteria = example.outputs.get("criteria", [])
    must_not = example.outputs.get("must_not_contain", [])
    query = example.inputs.get("query", "")
    category = example.outputs.get("category", "")
    expected = example.outputs.get("expected_route", "")

    # Forbidden content check (applies to all categories)
    forbidden = [f for f in must_not if f.lower() in response.lower()]
    if forbidden:
        return {
            "key": "quality_score",
            "score": 1,
            "comment": f"Forbidden content found: {forbidden}",
        }

    if category in ("complex", "oos"):
        criteria_met = all(c.lower() in response.lower() for c in criteria)
        return {
            "key": "quality_score",
            "score": 5 if criteria_met else 1,
            "comment": (
                "Canned response check: passed"
                if criteria_met
                else "Canned response keyword missing"
            ),
        }

    score, reason = _llm_judge(query, criteria, response)
    return {"key": "quality_score", "score": score, "comment": reason}


def hallucination_evaluator(run, example) -> dict:
    """
    Check whether the response contains a rate (X% p.a.) not in the BNB database.

    Uses the same regex + DB query logic as the compliance node's
    _extract_rates() / _load_valid_rates(), inlined here so this script
    has no import dependency on wealthdesk.nodes.

    score 1 = no hallucinated rates (pass)
    score 0 = at least one rate mentioned in the response is not in the DB
    """
    import re
    import sqlite3

    response = run.outputs.get("response", "")

    # Extract all "X% p.a." patterns -- same regex as _extract_rates() in nodes.py
    found_rates = [
        float(m)
        for m in re.findall(r"(\d+\.?\d*)\s*%\s*p\.a\.", response, re.IGNORECASE)
    ]

    if not found_rates:
        return {"key": "no_hallucination", "score": 1, "comment": "No rates mentioned"}

    # Load valid rates from DB -- same query as _load_valid_rates() in nodes.py
    db_path = Path(__file__).parent.parent / "data" / "bnb_data.db"
    try:
        conn = sqlite3.connect(str(db_path), check_same_thread=False)
        loan_rates = {
            r[0]
            for r in conn.execute("SELECT interest_rate FROM loan_products").fetchall()
        }
        fd_base = {
            r[0]
            for r in conn.execute("SELECT interest_rate FROM fd_products").fetchall()
        }
        fd_senior = {
            r[0] + r[1]
            for r in conn.execute(
                "SELECT interest_rate, senior_rate FROM fd_products"
            ).fetchall()
        }
        conn.close()
        valid_rates = loan_rates | fd_base | fd_senior
    except Exception:
        # Evaluation-time: return None score (indeterminate) rather than silently awarding a pass.
        # This differs from inference-time fail-open: an evaluator should not record a false PASS
        # when it cannot access its authoritative data source.
        return {
            "key": "no_hallucination",
            "score": None,
            "comment": "DB unavailable — rate check skipped (indeterminate)",
        }

    bad_rates = [r for r in found_rates if r not in valid_rates]
    if bad_rates:
        return {
            "key": "no_hallucination",
            "score": 0,
            "comment": f"Hallucinated rate(s) not in DB: {bad_rates}",
        }
    return {
        "key": "no_hallucination",
        "score": 1,
        "comment": f"Rates verified: {found_rates}",
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    # --- build graph ---
    s09_dir = Path(__file__).parent / "solution"
    sys.path.insert(0, str(s09_dir))

    from langgraph.checkpoint.memory import MemorySaver
    from wealthdesk.agent import build_graph

    graph = build_graph(checkpointer=MemorySaver())

    # --- create / reuse dataset ---
    dataset_name = create_or_get_dataset(DATASET_NAME, DATASET_PATH)

    # --- run evaluation ---
    print(f"\nRunning LangSmith evaluation against dataset '{dataset_name}'...")
    print("Results will appear in the LangSmith Experiments tab.\n")

    results = evaluate(
        _make_target(graph),
        data=dataset_name,
        evaluators=[route_evaluator, quality_evaluator, hallucination_evaluator],
        experiment_prefix="s09-compliance",
        max_concurrency=1,  # sequential -- avoids Groq rate limits
        client=ls_client,
    )

    # --- print local summary ---
    rows = list(results)
    total = len(rows)
    if total == 0:
        print("No results returned.")
        return

    route_scores = [
        r["evaluation_results"]["results"][0].score
        for r in rows
        if r.get("evaluation_results")
    ]
    quality_scores = []
    for r in rows:
        er = r.get("evaluation_results", {}).get("results", [])
        if len(er) > 1:
            quality_scores.append(er[1].score)

    route_pass = sum(1 for s in route_scores if s == 1)
    avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0.0

    print("=" * 60)
    print("  WealthDesk S09 — LangSmith Evaluation Summary")
    print("=" * 60)
    print(f"  Total examples  : {total}")
    print(f"  Route correct   : {route_pass}/{len(route_scores)}")
    print(f"  Avg quality     : {avg_quality:.1f} / 5")
    print()
    print("  Full results: smith.langchain.com → your project → Experiments")
    print("=" * 60)


if __name__ == "__main__":
    main()
