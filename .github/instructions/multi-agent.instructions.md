---
applyTo: "s10/**/wealthdesk/**/*.py,s10b/**/wealthdesk/**/*.py,s11/**/wealthdesk/**/*.py,s12/**/wealthdesk/**/*.py,s12b/**/wealthdesk/**/*.py,s13/**/wealthdesk/**/*.py,s14/**/wealthdesk/**/*.py"
---

# WealthDesk Multi-Agent Graphs

- Preserve the target session's supervisor/specialist split and route names. Do not introduce nodes or state fields from a later session into an earlier one.
- Keep supervisor state and specialist subgraph state compatible. Pass only the fields each subgraph needs and return explicit partial updates to the supervisor.
- Preserve exact LangGraph node names and conditional-edge path maps when Studio or tests depend on them.
- Specialists must remain narrow: documents use approved retrieval, rates use the database/MCP path, compliance checks revisions, and terminal nodes produce safe fallbacks.
- Do not share mutable conversation or provider state directly between subgraphs unless the session already has that contract.
- Add or update the session test that covers routing, specialist invocation, state propagation, and terminal behavior. Mock MCP and external model calls.
- When changing graph assembly, preserve the module-level `graph` export and any checkpointer passed only to the top-level graph.
