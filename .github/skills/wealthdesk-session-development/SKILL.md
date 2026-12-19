---
name: wealthdesk-session-development
description: Implement or debug a WealthDesk course-session feature in the correct starter or solution tree, preserve session-specific LangGraph contracts, and verify it with focused tests.
---

# WealthDesk Session Development

Use this workflow for feature work in a session folder (`s01/`, `s02/`, and so on).

1. Identify the exact session, requested target (`starter/` or `solution/`), relevant tests, and current session status. Never assume a later session's architecture applies to an earlier one.
2. Read the nearby graph entry point, state, nodes, config, tools, and tests. Note expected state keys, graph routing, persistence, streaming, model integrations, and dependency versions.
3. Implement the smallest change in the requested tree. Keep the starter educational, preserve intentional TODOs, and avoid copying from `solution/` unless requested.
4. Add or adjust focused tests. Mock external providers and tools, and ensure the test imports the intended session package rather than a previously loaded package with the same name.
5. Run the narrowest applicable test command from the repository root, for example `pytest s10/tests/ -v`. Report the command and result, and mention any untested external integration.

## WealthDesk behavior

- Ground numeric rates and branch facts in structured SQLite-backed tools.
- Ground policy and procedural answers in approved repository documents and retrieval.
- Preserve safe fallbacks, compliance checks, guardrails, and customer privacy behavior already present in the target session.
- Never expose secrets, stack traces, or internal tool details in customer-facing output.
