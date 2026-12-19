---
applyTo: "s*/tests/**/*.py"
---

# Session Tests

- Keep tests scoped to the session under test. Because sessions reuse the `wealthdesk` import name, follow the test suite's existing `sys.path` and `sys.modules` isolation pattern.
- Prefer deterministic unit tests with mocked LLM, MCP, network, and provider calls. Do not require real credentials or live services for routine tests.
- Assert externally observable behavior: state shape, routing, graph output, safety decisions, and error handling. Avoid coupling tests to implementation details unless the structure itself is the contract.
- Preserve the session's existing fixtures, test style, and dependency assumptions. Do not import another session's package by accident.
- Run the narrowest relevant test first, typically `pytest sXX/tests/ -v` from the repository root.
- Some tests select `starter/` or `solution/` based on the session's setup. Inspect that selection before relying on a passing test as proof that a particular tree was exercised.
