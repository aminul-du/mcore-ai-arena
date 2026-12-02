# Next Implementation Sequence

MCORE-AIA-NEXT-001 · v1.1 · 2026-12-02 · Parent: MCORE-UCIAA v3.4 · Overall D8: PARTIAL

Continue from verified remote CI baseline `a750f477cdc97446b5565bc6c644edc43ab7ec7a` on `feature/enterprise-uiux-v21-migration`. Both [Enterprise Integration](https://github.com/aminul-du/mcore-ai-arena/actions/runs/46811082317) and [Isolated CI](https://github.com/aminul-du/mcore-ai-arena/actions/runs/46811082507) passed. Recheck new commits. Operator logs verify public static UI, hybrid local workspace, four CLI installations, scheduler, recovery and browser integration. Local SHA after the CI repair has not been independently checked.

| Stage | Priority | Deliverable and acceptance |
|---|---|---|
| 01 Identity & security | P0 | Named identities, credential/session lifecycle, RBAC, ownership-scoped workspace/jobs, audit and legacy shared-token migration. Test expiry, revocation, cross-user denial, privilege escalation denial and rollback. |
| 02 Native AI execution | P1 | Provider-neutral executable adapters, isolated credentials/workspaces, tool restrictions, bounded jobs, cancellation, streaming, real usage accounting. Test fixtures first, then approved live calls; unknown usage is null. |
| 03 Secure terminal | P1 | Authorized target registry, strict host-key verification, scoped credentials, controlled SSH/SFTP operations, timeouts and audit. Test isolated fixtures before approved targets. |
| 04 Public full stack | P0 | Reviewed authenticated gateway, safe proxy/TLS handling, CSRF where applicable, request limits, rate limits and error handling. Public browser/API/denial/rollback tests. Preserve domain and port 18088, legacy 18288, staging 18192; no Cloudflare edits. |
| 05 DevSecOps | P0 | Maintain CI, pin actions, reproducible deployment, SAST/SCA/secrets/container scans, SBOM, recovery rehearsal, evidence and AIS acceptance. |

CI and independent security/fixture work may run in parallel. Do not block local implementation on external credentials. Never equate fixture tests or installed CLI versions with live execution. Public UI availability is not public API readiness.

## Execution contract

Read [master plan](REMAINING-MASTER-EXECUTION-PLAN.md), [architecture](../MASTER-ARCHITECTURE.md) and [evidence](../TECHNOLOGY-EVIDENCE-REGISTER.md). Inspect relevant source and current branch before editing; implement actual features, not readiness-only loops. Preserve completed work, use consolidated CLI entrypoints with independent validation gates, record actual results and unresolved risks. No blind upgrades, destructive resets, force pushes, paid calls, secret disclosure, unrelated service changes or automatic main merge. Keep production backend blocked until security gates and AIS approval. Persist source, tests, sanitized deployment/rollback procedure and evidence. D8 statuses: COMPLETE, PARTIAL, BLOCKED, IN PROGRESS, NOT TESTED, NOT APPLICABLE.
