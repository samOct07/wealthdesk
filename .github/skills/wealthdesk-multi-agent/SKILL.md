---
name: wealthdesk-multi-agent
description: Implement or debug WealthDesk supervisor, specialist subgraph, routing, state propagation, and compliance-agent workflows.
---

# WealthDesk Multi-Agent Development

Use this workflow for sessions with supervisor and specialist graphs, including S10 through S13.

1. Identify the target session and inspect the top-level graph, supervisor nodes, specialist factories/subgraphs, state schema, and tests together.
2. Preserve the session-specific route taxonomy and exact conditional-edge path map. Do not reuse state fields or graph contracts from a later session.
3. Treat subgraphs as isolated implementations:
   - Documents specialists use approved retrieved content.
   - Rates specialists use the SQLite/MCP data path.
   - Compliance specialists validate and revise outputs safely.
   - Terminal routes produce explicit safe fallbacks.
4. Pass a complete or intentionally partial subgraph input without accidental state leakage. Merge only the needed specialist outputs back into the supervisor state.
5. Preserve module-level `graph` exports and top-level checkpointer behavior. Do not move persistence into specialist subgraphs unless the target session explicitly requires it.
6. Add focused tests for route selection, subgraph invocation, state propagation, history updates, compliance revisions, escalation, and decline.
7. Mock MCP and provider calls, then run only the target session tests and report any graph features not covered locally.
