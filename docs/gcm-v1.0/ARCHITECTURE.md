# MCore GCM v1.0 — Logical Architecture

## Design principle
A provider-neutral control plane owns identity, policy, inventory normalization, orchestration intent, audit and user experience. Provider-specific adapters own translation to provider APIs. The control plane must not leak provider-specific identifiers or assumptions into shared domain contracts.

## Logical flow
```mermaid
flowchart TB
  U[Operator / User / AI Agent] --> UI[MCore Control Center]
  UI --> GW[API Gateway + Identity]
  AI[MCP Client] --> MCP[MCP Gateway]
  MCP --> GW
  GW --> IAM[RBAC / ABAC / Policy Engine]
  IAM --> ORCH[Control Plane API + Orchestrator]
  ORCH --> INV[Normalized Inventory]
  ORCH --> OBS[Telemetry + Event Pipeline]
  ORCH --> AUD[Immutable Audit / Evidence]
  ORCH --> ADP[Adapter Manager]
  ADP --> G[Ganeti Adapter]
  ADP --> P[Proxmox Adapter - planned]
  ADP --> O[OpenStack Adapter - planned]
  ADP --> AWS[AWS Adapter - planned]
  ADP --> GC[Google Cloud Adapter - planned]
  ADP --> AZ[Azure Adapter - planned]
  G --> GAPI[Ganeti RAPI / cluster]
  P --> PAPI[Proxmox API]
  O --> OAPI[OpenStack APIs]
  AWS --> AAPI[AWS APIs]
  GC --> GCAPI[Google Cloud APIs]
  AZ --> AZAPI[Azure APIs]
  OBS --> AIENG[Predictive Analytics / Rules]
  AIENG --> UI
  AIENG --> AUD
```

## Layers
1. Experience: responsive web UI, operator workflows, dashboards, accessibility.
2. Edge and identity: TLS, session/authentication, service identity, rate limits, tenant boundary.
3. API and policy: versioned REST API, MCP tool facade, RBAC/ABAC, approval workflow, idempotency.
4. Control plane: provider registry, inventory normalization, job orchestration, scheduler, reconciliation.
5. Adapter plane: isolated, least-privilege provider connectors with explicit capabilities and health.
6. Data plane: PostgreSQL system-of-record, Redis ephemeral cache/queue, event store/object storage for evidence.
7. Intelligence: rules first, anomaly detection later; forecast confidence and explanations are mandatory.
8. Platform: containers, CI, observability, backup, recovery, secrets management and deployment automation.

## Canonical domain objects
Provider, ProviderAccount, RegionOrZone, Cluster, Host, Workload, Network, StoragePool, Image, CapacitySnapshot, MetricSample, Alert, ChangeRequest, Job, Approval, AuditEvent, Prediction, Policy.

Every object carries: id (MCore UUID), provider, provider_native_id, tenant_id, observed_at, source, freshness, lifecycle_state, labels, and schema_version where applicable.

## Control-plane invariants
- Read models may be cached; write actions must revalidate against provider state.
- Adapter capabilities are explicit; unsupported actions return a typed not-supported result.
- Long-running work is asynchronous and represented by durable Jobs.
- All mutating actions require policy evaluation, approval as configured, idempotency key, audit record and post-action reconciliation.
- Predictive output is advisory, never an implicit authorization to mutate infrastructure.
- Multi-cloud is additive: one provider's failure cannot block inventory for healthy providers.

## Deployment topology (initial)
Reuse the existing MCore host only for a non-disruptive development/demo deployment. Keep GCM services logically isolated from Arena, MCP and Pulse. Production placement is a later decision after resource, network, identity, backup and security validation.
