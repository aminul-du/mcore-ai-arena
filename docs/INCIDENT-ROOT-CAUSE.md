# Incident Root Cause & Remediation Record

- **Timestamp:** 2026-12-02T01:09:40Z
- **Exposed Legacy Credential:** Associated with tunnel `ee70463d-b74c-4f11-b2ef-3280f04068b0`. Local Docker connector stopped; full credential rotation/revocation and connection purge require Cloudflare Zero Trust authorization.
- **Cloudflare API Responses:** Host check recorded `verify=400,zone=400,tunnel=400,access=400`; Cloudflare AI Assistant reported `403` on Access writes and `401` on tunnel read when write scopes were absent.
