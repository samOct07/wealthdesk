---
applyTo: "s*/starter/mcp_server.py,s*/solution/mcp_server.py"
---

# MCP Server and Tools

- Treat model-generated tool names and arguments as untrusted. Validate inputs at the tool boundary and use parameterized SQL for database values.
- Expose only the capabilities needed for the task. Keep banking lookup tools read-only unless the user explicitly requests a different product capability and its safety design.
- Return concise, structured, customer-relevant results. Never return credentials, environment values, raw database internals, stack traces, or unnecessary personal data.
- Preserve the existing MCP SDK/protocol, transport, tool names, and output shape unless the task explicitly changes the contract.
- Handle missing databases, invalid inputs, and tool failures explicitly. Do not fabricate success-shaped results or leak raw exception details.
- Test tools directly with a temporary or mocked database and cover invalid inputs and unavailable-data cases without launching an external MCP service.
