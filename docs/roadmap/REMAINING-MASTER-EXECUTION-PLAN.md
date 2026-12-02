# Remaining Master Execution Plan

MCORE-AIA-REMAIN-001 · v1.1 · 2026-12-02 · MCORE-UCIAA v3.4 / MCORE-D8 · AIS human authority · Overall PARTIAL

Companion: [Next implementation sequence](NEXT-IMPLEMENTATION-SEQUENCE.md). Operator evidence and direct GitHub verification support this register; it is not a new host audit.

| ID | Priority | Requirement | D8 status | Acceptance evidence |
|---|---|---|---|---|
| R01 | P0 | Remote CI repair | COMPLETE at a750f47 | Both workflows success; repeat on new release SHA. |
| R02 | P0 | Multi-user IAM/RBAC | BLOCKED | Named users, sessions, revocation, roles, negative authorization and data isolation tests. |
| R03 | P0 | Public authenticated backend | BLOCKED | Approved security review, HTTPS browser/API tests, denial and rollback. |
| R04 | P1 | Native provider application execution | NOT TESTED | Real adapter execution through application, cancellation, isolation, approved live calls. |
| R05 | P1 | Provider usage accounting | NOT TESTED | Actual provider usage, attribution, quotas, unknown states and budget enforcement. |
| R06 | P1 | SSH/SFTP broker | PARTIAL | Target allowlist, pinned host keys, scoped permissions, audit, fixture and approved remote tests. |
| R07 | P1 | Full Pulse telemetry | PARTIAL | Authenticated metrics/events, correlation, latency/errors/usage and dashboard tests. TCP reachability alone insufficient. |
| R08 | P1 | Complete corporate UI | PARTIAL | Actual AI, workspace, terminal and IAM workflows, themes, responsive and accessibility acceptance. |
| R09 | P0 | Reproducible deployment/rollback | PARTIAL | Git-versioned sanitized procedures, pins, persistent port override, recovery rehearsal. |
| R10 | P0 | Supply-chain security | PARTIAL | Application/container SBOM, SAST/SCA/secrets, immutable CI references, remediation or risk acceptance. |
| R11 | P0 | MCP/Pulse exposure remediation | PARTIAL | Review reported wildcard listeners 18089/18090 and authentication, approved remediation. |
| R12 | P0 | Full enterprise production acceptance | BLOCKED | Mandatory gates, evidence, recovery and AIS authorization. |

## Verified baseline

Remote CI repair SHA: `a750f477cdc97446b5565bc6c644edc43ab7ec7a`. [Enterprise Integration](https://github.com/aminul-du/mcore-ai-arena/actions/runs/46811082317) and [Isolated CI](https://github.com/aminul-du/mcore-ai-arena/actions/runs/46811082507): completed/success. Earlier operator-verified local/remote SHA: `17770b41e1da34cc621547634c4e1a1634f797c7`. Do not claim local synchronization to newer commits without evidence.

Public UI restored on port 18088 with public privileged APIs blocked; legacy on 18288; hybrid on 18192; workspace on 18191. Cloudflare unchanged. Four CLIs installed (Gemini 0.70.0, Claude 2.1.334, OpenCode 2.4.3, Codex 0.173.0), actual application execution not tested. Original seven-theme preview/WASM, React integration, local scheduler, persistence, restore, Python/Rust audits and secret scans verified within their test scopes.

## Authorization and evidence

Credentials may be configured later via approved secret storage. Never request tokens in chat or commit keys, tokens, databases or rendered secret-bearing configuration. Paid calls and remote SSH targets require explicit approval; verify host keys. Production backend promotion is separate from UI-only cutover.

Each milestone records ID, previous/current D8 status, timestamp, source SHA, command/test, result/exit code, evidence path or URL, risk, next action and approval reference. Update entries in place, add new gaps, preserve source and recovery path. No completion claims without evidence. Next: R02 with negative tests, parallel independent fixture-based R04/R06 and security work.
