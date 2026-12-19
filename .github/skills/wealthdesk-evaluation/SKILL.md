---
name: wealthdesk-evaluation
description: Design or run WealthDesk evaluation datasets and score graph, routing, RAG, MCP, compliance, and safety behavior with reproducible local or LangSmith checks.
---

# WealthDesk Evaluation

Use this workflow for golden datasets, evaluators, LLM-as-judge checks, and baseline comparisons.

1. Identify the exact session, target tree, dataset, evaluator, and provider dependency. Inspect existing test fixtures and golden-data schema before adding cases.
2. Separate deterministic assertions from model-graded judgments. Deterministic checks should cover routes, state keys, tool calls, source grounding, banned phrases, PII, and unavailable-data behavior.
3. Keep evaluation cases privacy-safe. Do not add real customer PII or provider credentials.
4. Build a fixture set with representative positive, negative, ambiguous, and failure cases. Preserve existing labels and result fields.
5. Mock live providers for routine tests. An explicit LangSmith or live-model evaluation may be run only for the requested task and must be reported separately from unit tests.
6. Before changing a prompt or graph for a score, record the baseline when feasible and compare the same dataset and parameters.
7. Run the narrowest local test or evaluation command and report the runner, case count, pass/fail or score, and any provider-dependent gaps.

Do not claim a model quality improvement from a single anecdotal response or from a run that changes prompts, data, provider settings, and test cases simultaneously.
