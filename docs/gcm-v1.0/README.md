# MCore GCM v1.0 — Engineering Foundation

Status: architecture and implementation foundation; not a production deployment.
Repository baseline: main @ 6f3bd81af481488aaab897a5eb2f22bd1759c575 (2026-12-09).
Working branch: feature/mcore-gcm-v1.0-foundation

## Purpose
Build a provider-neutral control plane that normalizes inventory, telemetry, policy, operations, and audit across Ganeti, Proxmox, OpenStack, AWS, Google Cloud, and Azure.

## Release boundary
v1.0 delivers a secure foundation and a demonstrable Ganeti-first vertical slice. It does not claim six production-ready provider adapters, automated production failover, or cloud-provider certification.

## Documents
- ARCHITECTURE.md — layers, components, data flow and trust boundaries
- PROVIDER-CONTRACT.md — adapter interface and capability model
- API-OPENAPI.yaml — proposed control-plane API contract
- CAPABILITY-SCHEMA.json — machine-readable provider capability descriptor
- SECURITY-THREAT-MODEL.md — threats, controls and residual risks
- DELIVERY-PLAN.csv — phased work breakdown and acceptance gates
- TEST-AND-ACCEPTANCE.md — verification strategy and release gates
- DEPLOYMENT-RUNBOOK.md — safe deployment, rollback and evidence capture
- ADR-001-provider-neutral-control-plane.md — key architecture decision
- GCM-FLOWCHART.mmd — end-to-end Mermaid flowchart
- CONFIG.example.yaml — non-secret example configuration

## Existing environment integration
The current Arena repository uses React 18 + Vite for its frontend and FastAPI for backend services. Existing origins are Arena :18088, MCP :18089 and Pulse :18090 on MCORE-FDR-AIS-001. Existing MCP/Pulse access-control and credential-remediation gaps remain open in the root GAP-REGISTER.md. GCM must not weaken those controls.

## Non-negotiable safety rules
1. Begin with read-only discovery and inventory.
2. No secrets in Git, examples, logs, artifacts, screenshots or telemetry.
3. No production writes, VM lifecycle changes, migration, or failover without explicit per-action authorization.
4. Provider outages must never be hidden by stale cached data; show freshness and source.
5. Preserve current Arena, MCP, Pulse, tunnel and rollback paths.
6. Never claim production readiness based only on a successful build or simulated adapter.
