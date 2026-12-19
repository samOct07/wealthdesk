---
applyTo: "s*/starter/wealthdesk/**/*.py,s*/solution/wealthdesk/**/*.py"
---

# Session Agent Code

- Work only within the session named in the task. Each session has a separate `wealthdesk` package and may use a different graph, state shape, and dependency API.
- Treat `starter/` as the learner implementation and `solution/` as reference code. Do not copy changes between them unless explicitly requested.
- Read the session's `agent.py`, `state.py`, `nodes.py`, `config.py`, `tools.py`, and tests as applicable before changing behavior. Not every session has all of these modules.
- Keep state keys and public function names compatible with the session's graph and tests. Nodes should return partial state updates instead of mutating unrelated state.
- Preserve the graph's routing, persistence, streaming, and tool-call behavior unless the task specifically changes it.
- Read dynamic configuration such as API keys from the environment; never put secrets in source, prompts, tests, or logs.
- Use typed state and function signatures where consistent with nearby code. Avoid broad exception catches and silent fallback behavior; customer-facing failures must be safe and actionable without leaking internals.
- Do not add made-up loan rates, branch details, or bank policy. Use structured database tools for current numeric data and retrieved documents for policy or procedure.
- Add focused session tests for changed behavior and mock external model and tool calls.
