---
applyTo: "s*/starter/app.py,s*/solution/app.py,s*/starter/Dockerfile,s*/solution/Dockerfile"
---

# Streamlit UI and Deployment

- Preserve the existing Streamlit chat flow, session-state lifecycle, graph invocation, streaming callback, and human-review interactions.
- Keep pure formatting and state-construction helpers separate from Streamlit rendering when the surrounding app already follows that pattern.
- Use Streamlit session state deliberately; handle reruns and new conversations without losing or mixing customer threads.
- Surface setup errors with clear, safe guidance. Do not render environment values, credentials, raw tool payloads, or internal exception traces to users.
- For container changes, preserve the repository's build context assumptions, generated data setup, health check, exposed port, and exec-form startup command.
- Pass secrets at runtime through the supported environment or deployment secret store. Never bake `.env`, API keys, or credentials into an image or Docker build layer.
- Validate UI behavior with focused tests or a local smoke check where practical; do not make real provider calls in unit tests.
