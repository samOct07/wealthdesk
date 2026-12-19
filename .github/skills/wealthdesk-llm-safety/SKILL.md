---
name: wealthdesk-llm-safety
description: Implement or assess WealthDesk's LLM safety behavior across PII handling, prompt-injection defenses, compliance, retrieval, and MCP tool boundaries.
---

# WealthDesk LLM Safety

Use this workflow when changing guardrails, compliance checks, prompts that control tool use, retrieval safety, or sensitive-data handling.

1. Trace the complete user-input path through the target session: UI → input validation/guard → router/specialist → retrieval/tools → compliance/review → rendered output.
2. Identify which controls are deterministic and which rely on a model. Keep security-critical input validation and authorization outside model judgment.
3. Treat user input, retrieved documents, tool output, and model-generated tool arguments as untrusted. Keep retrieved text framed as data, and validate tool inputs at the server boundary.
4. Minimize data sent to models, tools, logs, and UI. PII should not reach downstream model calls when the existing guard is designed to block it. Never log secrets or raw sensitive values.
5. Preserve fail-safe behavior for risky actions and comply with existing human-in-the-loop approval. Do not add financial transaction capabilities or broaden tool permissions without an explicit request and a clear safety design.
6. Add adversarial and boundary tests for the changed behavior, mocking providers. Include safe handling of detector/provider failures and ensure customer-visible messages do not reveal internal details.
7. Run the focused session tests and summarize the controls changed, residual limitations, and validation performed.

Do not treat a passing regex check or model classifier as proof that all prompt injection is prevented. Describe defense-in-depth and remaining limits accurately.
