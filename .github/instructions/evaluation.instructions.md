---
applyTo: "s06/**/*.py,s09/evaluate.py,s*/data/golden_dataset.json"
---

# WealthDesk Evaluation

- Keep evaluation datasets representative of WealthDesk routing, grounding, compliance, and failure cases. Do not copy real customer PII into fixtures.
- Evaluation code must mock or isolate provider calls unless the task explicitly requires a live LangSmith or model run.
- Preserve each dataset's existing schema and expected labels. Use deterministic assertions for routing and tool behavior, and distinguish deterministic checks from model-graded scores.
- Report baseline, current score, and exact runner. Do not describe a live-provider evaluation when only local/unit checks ran.
- Store golden examples under the session's existing `data/` location. Avoid replacing source-of-truth SQLite or policy content with evaluation-only facts.
- When changing prompts or graphs, include at least one positive, negative, and unavailable-data case in the relevant evaluation or test coverage.
