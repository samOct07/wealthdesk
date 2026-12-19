---
applyTo: "s09/**/wealthdesk/**/*.py,s13/**/wealthdesk/**/*.py,s13/tests/**/*.py,s13/instructor_notes.md"
---

# WealthDesk Banking Security

- Security-critical controls must be deterministic where possible. PII, injection, prompt-guard, and compliance decisions must not rely solely on a model-generated explanation.
- Treat customer messages, retrieved chunks, tool results, model-generated arguments, and history as untrusted. Never interpolate these values into SQL or executable instructions.
- Preserve existing safe fallback responses and human-in-the-loop boundaries. Do not turn the guardrails into logging or disclosure paths for sensitive values.
- Normalize and inspect user text before matching only to improve detection; do not mutate or fabricate the original customer message.
- Keep provider and detector failures fail-safe or explicitly fail-open only if that is the session's established behavior. Never expose provider exceptions or internal scores in user-facing text.
- Add adversarial tests for PII, injection variants, invisible Unicode, unsafe tool arguments, compliance violations, and provider/checker failures.
