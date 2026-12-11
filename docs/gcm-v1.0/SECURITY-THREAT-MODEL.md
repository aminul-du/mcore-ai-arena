# Security Threat Model — GCM v1.0

## Assets
Provider credentials and tokens; cloud inventory; workload metadata; network topology; operational commands; approvals; audit/evidence; prediction data; tenant and user identities.

## Trust boundaries
Browser to edge; edge to API; API to identity/policy; control plane to adapter; adapter to provider API; telemetry pipeline to analytics; MCP client to MCP gateway; operator approval to job executor.

## Primary threats and required controls
| Threat | Required controls | Verification evidence |
|---|---|---|
| Credential theft | Secret manager, short-lived credentials, rotation, no secret logging | Secret scan + rotation drill |
| Cross-tenant access | Tenant-scoped authorization on every object and query | Negative authorization tests |
| MCP tool abuse | Explicit tool allowlist, schema validation, per-tool scopes, rate limits, approval for writes | MCP authorization tests |
| SSRF / endpoint injection | Provider endpoint allowlist, DNS/IP validation, egress restrictions | Adapter security tests |
| Replay / duplicate job | Idempotency keys, expiry, signed approval context | Replay tests |
| Privilege escalation | Least-privilege service identities, RBAC/ABAC, separation of duties | Policy tests |
| Stale or poisoned telemetry | Provenance, timestamps, freshness windows, validation and anomaly flags | Data-quality tests |
| Unsafe failover | Human approval, quorum/health checks, fencing, rollback and recovery plan | Lab failover drill |
| Supply-chain compromise | Pinned dependencies, SBOM, image scan, signed build artifacts | CI evidence |
| Audit tampering | Append-only audit store, restricted deletion, external backup | Integrity verification |

## Release security gates
- No secrets or live provider keys in source control.
- Read-only provider scopes for the first vertical slice.
- Authentication and authorization tested for UI, API and MCP paths.
- All actions correlated across request, job, provider response and audit event.
- Rate limits, timeouts, retry budgets and circuit breakers enabled.
- Backup restore and rollback rehearsed.
- No automated production failover in v1.0.

## Known inherited risks
The existing Arena root GAP-REGISTER.md tracks unresolved Cloudflare Access policy, legacy credential revocation, DNS validation and VPS migration gates. GCM deployment must not bypass or silently close these issues.
