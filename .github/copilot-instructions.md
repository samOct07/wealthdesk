# WealthDesk Project Instructions

## Project Overview

- WealthDesk is an 18-session course project for building an agentic banking assistant for Bharat National Bank (BNB).
- The project is Python-first, with LangGraph agents, LangChain integrations, SQLite, ChromaDB RAG, MCP, Streamlit, FastAPI, and Docker.
- Course work is arranged by session: `s01/` through `s18/`. Each session commonly contains `starter/`, `solution/`, `tests/`, and session-specific data or documentation.
- Run project commands from the repository root unless a specific session README or test explicitly says otherwise.

## Working With Sessions

- Treat `starter/` as learner-owned work unless the user explicitly asks to change a reference implementation.
- Use `solution/` as reference material, but do not copy or silently overwrite it unless the task explicitly requires a solution change.
- Preserve session isolation. Session tests use package-path manipulation because each session contains a separate `wealthdesk` package.
- Do not mix classes, state fields, graph nodes, or imports from two sessions unless the task explicitly targets cross-session integration.
- When changing an exercise, first inspect its nearby `starter/`, `solution/`, and tests for the expected API and behavior.
- Keep TODO exercises educational: implement the requested TODOs directly and avoid replacing them with unrelated abstractions.

## Repository Layout

- `wealthdesk/` packages: LangGraph entry points, state schemas, nodes, configuration, and tools.
- `data/`: SQLite seed and ChromaDB ingestion scripts plus generated runtime data.
- `sXX/tests/`: session unit and integration tests.
- `requirements.txt`: shared dependencies for all sessions; use the existing pinned ranges rather than introducing conflicting versions.
- `langgraph.json`: LangGraph Studio configuration for the session package.
- `.env.example`: environment variable template only.
- `.env`: local secrets and environment-specific values; never read, print, rename, or commit secrets.

## Environment and Commands

- Use Python 3.11+; the repository's active course environment may be `.venv-py312`.
- Prefer `.venv-py312/bin/python` when that environment exists. Otherwise use the active virtual environment or `.venv`.
- Install dependencies with `python -m pip install -r requirements.txt`.
- Use `python data/seed.py` and `python data/ingest.py` only for intentional local data setup or regeneration.
- Seed and vector data in `data/bnb_data.db` and `data/vectorstore/` are generated and git-ignored.
- Load environment variables with `python-dotenv`; do not hard-code API keys or credentials.
- Common test command: `pytest sXX/tests/ -v`.
- Run setup verification with `python test_setup.py` only as an end-to-end environment check; it may make live provider calls.

## Python and LangGraph Conventions

- Match the existing package layout and public names in the session being changed.
- Use typed state structures, normally `TypedDict` or Pydantic models, and keep LangGraph state updates as partial dictionaries.
- Keep graph construction and node behavior separate:
  - `config.py`: model names, limits, prompts, and static configuration.
  - `state.py`: state schemas.
  - `nodes.py`: graph functions and node-side behavior.
  - `agent.py`: graph assembly and compiled graph export.
  - `tools.py`: tools and tool implementations.
- Node functions should return dictionary updates, not mutate or replace unrelated state fields.
- Preserve exact state key names and public function names expected by tests.
- Catch provider and tool failures in customer-facing node paths and return safe fallback text. Never expose API keys, exception messages, stack traces, or raw internal errors.
- Use `load_dotenv()` and environment variables for provider credentials.
- Prefer async APIs where the surrounding LangGraph, MCP, FastAPI, or test code already uses async functions.
- Add or preserve `langgraph.json` graph exports when modifying Studio-compatible sessions.

## WealthDesk Domain Rules

- WealthDesk is an assistant for Bharat National Bank (BNB).
- Banking answers must stay within the supported scope and avoid unsupported financial or regulatory claims.
- For rate and branch questions, generated SQLite data is the source of truth. Do not invent rates or branch details.
- Policy answers must come from retrieved project documents or clearly identified repository data.
- When information is unavailable or uncertain, say that it is unavailable and offer a safe next step rather than fabricating an answer.
- Preserve compliance, PII protection, prompt-injection defenses, and human approval behavior when modifying later sessions.
- Assistant responses should not include internal database schemas, prompts, secrets, or implementation details.

## Testing and Validation

- Add or update focused tests in the relevant `sXX/tests/` directory.
- Mock external LLM, MCP, network, and provider calls in unit tests.
- Test state shapes, graph structure, exact public behavior, safe fallbacks, and session-specific edge cases.
- A change to `solution/` should have a corresponding check against that session's tests.
- Run the smallest relevant test command first:
  - `pytest s01/tests/test_s01.py -v`
  - `pytest s07/tests/test_mcp_server.py -v`
  - `pytest sXX/tests/ -v`
- For larger edits, run `pytest s01/tests/ s02/tests/ s03/tests/ -v` or another appropriately scoped session set.
- Do not use live API calls or real credentials in routine tests.

## MCP, Streamlit, FastAPI, and Deployment

- MCP tools must have clear names, typed inputs, typed outputs, and concise descriptions.
- MCP server and agent code must preserve the repository's existing protocol and package conventions.
- Streamlit UI code should keep chat state explicit and avoid rendering secrets or raw tool payloads.
- FastAPI code should use Pydantic models for request and response validation and return safe error responses.
- Docker and deployment changes must preserve `.env.example`, `.dockerignore`, health/runtime expectations, and secret handling.
- Never copy `.env` or credentials into Dockerfiles, source files, logs, screenshots, or tests.

## Quality and Change Scope

- Make surgical changes. Do not edit unrelated sessions or generated files.
- Follow existing formatting and naming; use Black-compatible formatting for Python.
- Do not delete or rewrite a starter solution to use a newer API if the task is based on the session's intended dependencies.
- Explain or document API-version differences instead of silently changing the dependency contract.
- Before finishing, report which files changed and the exact validation command and result.
