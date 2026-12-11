# Test and Acceptance Strategy

## Test layers
1. Static: formatting, type checks, dependency and secret scans, schema lint.
2. Unit: domain normalization, capability evaluation, freshness, policy decisions.
3. Contract: adapter fixtures, provider API response mapping, error envelope.
4. Integration: API + database + Redis + adapter mocks.
5. Security: authentication, tenant isolation, authorization negatives, injection, SSRF, rate limits, audit redaction.
6. Resilience: provider timeout, rate limiting, circuit breaker, queue retry, stale data.
7. UI: responsive behavior, accessibility, loading/empty/error states, keyboard navigation.
8. Operational: backup restore, rollback, deployment health, alert routing.
9. Lab acceptance: Ganeti read-only inventory against a disposable or approved test cluster.

## Acceptance gates
- A provider can be unavailable without blocking other provider inventory.
- Every resource includes provider, native ID, observation time, freshness and source.
- Unsupported operations are explicit and never silently emulated.
- All API and MCP endpoints enforce authentication and authorization.
- No write operation is possible in read-only mode.
- Metrics show units, sampling window and data provenance.
- Predictions expose explanation, confidence, input window and limitations.
- Every privileged operation has actor, reason, approval, idempotency key, result and audit trail.
- Restore and rollback are demonstrated before production rollout.

## Definition of done
Code reviewed; automated tests pass; security checks pass; docs and runbooks updated; evidence attached; version and checksum recorded; release owner accepts. A successful demo is not production acceptance.
