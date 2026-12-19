---
name: wealthdesk-deployment
description: Prepare or troubleshoot a WealthDesk Streamlit or Docker deployment while preserving startup behavior, local data requirements, health checks, and secret handling.
---

# WealthDesk Deployment

Use this workflow for Streamlit runtime issues, Docker packaging, or deployment configuration.

1. Identify the exact session and deployment target. Later sessions may copy `app.py`, MCP server code, data scripts, and documents into a self-contained directory; use that session's files and build context.
2. Trace startup order, environment loading, API-key validation, graph imports, MCP process configuration, data paths, and Streamlit port. Check that local and container paths resolve to the intended files.
3. Keep secrets in runtime environment variables or the deployment's secret manager. Never copy `.env` into images, print its contents, or put credentials in code, logs, tests, or build arguments.
4. Preserve generated-data prerequisites and rebuild steps. Avoid destructive seed/ingest runs unless needed and explicitly scoped.
5. Preserve a minimal image, container health check, correct interface binding, and exec-form command where the existing Docker setup uses them.
6. Validate with the smallest relevant unit tests, Docker build, or local smoke test that is available. Do not claim a live deployment is verified when only static checks ran.
7. Report exact validation and any manual provider/deployment steps still required.
