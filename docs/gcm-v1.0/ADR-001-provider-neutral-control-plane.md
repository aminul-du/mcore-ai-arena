# ADR-001: Provider-Neutral Control Plane

- Status: Accepted as v1.0 design baseline
- Date: 2026-12-11
- Decision owners: MCore architecture / project owner

## Context
MCore intends to integrate Ganeti, Proxmox, OpenStack, AWS, Google Cloud and Azure. Binding the domain model or orchestration logic to one virtualization provider would increase switching cost and constrain multi-cloud operations.

## Decision
Use a provider-neutral domain model and versioned adapter contract. Provider-specific APIs and IDs remain inside adapters and provider reference fields. Begin with Ganeti read-only discovery as the reference implementation. Keep the control plane independent of any one hypervisor or cloud.

## Consequences
Positive: consistent inventory, policy and UI; adapter-level testing; incremental provider onboarding.
Trade-offs: normalization requires careful capability modeling; not every provider feature maps one-to-one; adapter maintenance is ongoing.
Guardrails: capability discovery, raw provider status preservation, explicit unsupported states, provider conformance tests, and no lowest-common-denominator feature assumptions.
