# SOC 2 Technical Control Readiness Matrix (Provisional / Non-Attested)

- **Governance:** MCORE-UCIAA v3.4 | **Verification:** MCORE-D8 | **Timestamp:** 2026-12-02T01:09:40Z
- **SOC 2 Control Readiness:** `PARTIAL`
- **Formal Attestation:** `NOT_PERFORMED` (Technical readiness evidence only; no formal Type I/II audit claim is made.)

| Control ID & Criteria | Owner | Implementation | Test Procedure | Evidence | Timestamp | Result | Remaining Gap | Remediation |
|---|---|---|---|---|---|---|---|---|
| **CC6.1-SEC** (Security: Access & Tunnel) | `mcore-ai-arena` (1003) | Dedicated `mcore-ai-plane` tunnel & local origins | Verify `mcore-cf-tunnel.service` & ports | `evidence/acceptance.json` | `2026-12-02T01:09:40Z` | `PASS` | External MCP/Pulse Access policies pending CF write scope | Apply MCP service token & Pulse identity Access policies |
| **CC6.6-SEC-INC** (Security: Legacy Credential) | Security / AIS | Stopped legacy connector; isolated `ee70463d-b74c-4f11-b2ef-3280f04068b0` | Check local container & CF token status | `docs/INCIDENT-ROOT-CAUSE.md` | `2026-12-02T01:09:40Z` | `BLOCKED` | Rotate/revoke exposed credential for `ee70463d-b74c-4f11-b2ef-3280f04068b0` | Rotate/revoke token & purge stale connections |
| **A1.2-AVAIL** (Availability: Backup & Restore) | DevSecOps | SHA-256 backup & non-destructive rollback drill | Run `sha256sum -c SHA256SUMS` & hash check | `docs/BACKUP-RECOVERY.md` | `2026-12-02T01:09:40Z` | `PASS/PASS` | None for local snapshot integrity | Retain verified snapshots before edits |
| **PI1.1-PROC** (Processing Integrity: MCP & Demo) | Arena Eng | MCP initialize/tools/list/call & explicit DEMO flag | Run local MCP checks & demo adapter test | `scripts/local/provider_mode_adapter.py` | `2026-12-02T01:09:40Z` | `PASS/PASS/VERIFIED` | External auth probe needs service token credentials | Provide CF service token ID/secret for external test |
| **C1.1-CONF** (Confidentiality: Secrets & Logs) | Security | Redacted logging, `0600`/`0640` perms, no committed secrets | Check Git diff patterns & file modes | `docs/SECURITY-HARDENING.md` | `2026-12-02T01:09:40Z` | `PASS` | None | Keep secret scans active before pushes |
| **P1.1-PRIV** (Privacy: Synthetic & Demo Separation) | Governance / AIS | Synthetic test payloads & marked simulated output | Verify `simulated: True` in DEMO mode | `docs/SOC2-CONTROL-MATRIX.md` | `2026-12-02T01:09:40Z` | `VERIFIED` | Dhaka VPS retention schedule review | Complete retention policy before VPS cutover |
