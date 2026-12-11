# Provider Adapter Contract

## Required adapter methods
- discover(): enumerate configured accounts, clusters, regions/zones and supported resources.
- get_inventory(scope): return normalized inventory with provider-native references.
- get_health(): report connector health, authentication status (without secrets), API latency and last successful sync.
- get_capabilities(): return a machine-readable capability descriptor.
- get_metrics(resource_ids, window): return timestamped metrics with units and source.
- validate_action(action): dry-run validation; no mutation.
- execute_action(action, context): disabled by default in v1.0 until authorization and approval gates exist.
- reconcile(job_id): compare intended and observed state after an operation.

## Capability states
supported | unsupported | preview | disabled_by_policy | requires_approval.
Never infer support from provider brand or API availability. Record provider version, adapter version, API version and evidence.

## Normalized lifecycle
unknown, provisioning, running, stopped, degraded, failed, deleting, deleted.
Preserve provider-native status as raw_status for diagnostics.

## Error envelope
code, message, retryable, provider, operation, correlation_id, occurred_at, safe_details.
Never include access tokens, passwords, private keys, session cookies or full authorization headers.

## Ganeti-first scope
Phase 1: authenticated read-only RAPI connectivity, cluster/node/instance inventory, cluster health, CPU/memory/storage snapshots, sync freshness, audit of read operations.
Phase 2: dry-run job planning and explicit approval model.
Phase 3: narrowly scoped lifecycle actions in a lab cluster only, after tests and operator sign-off.
Ganeti adapter must be independently testable with mocked RAPI responses and a disposable test cluster.

## Provider roadmap
Ganeti: first reference adapter.
Proxmox, OpenStack, AWS, Google Cloud, Azure: contract conformance and discovery adapters in later releases. Each adapter is separately versioned and tested; do not imply parity until its conformance report passes.
