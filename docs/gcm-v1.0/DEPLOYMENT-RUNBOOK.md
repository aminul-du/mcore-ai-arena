# GCM v1.0 Deployment Runbook

## Current state
This is a plan only. No GCM service has been installed, no cloud credentials have been configured, and no production route has been created.

## Preflight
- Confirm host capacity, OS, container runtime, network routes and storage.
- Confirm a dedicated service identity and secret-manager integration.
- Confirm backup destination, retention and restore owner.
- Confirm firewall allowlists and outbound provider endpoints.
- Verify current Arena :18088, MCP :18089, Pulse :18090 and Cloudflare tunnel remain healthy.
- Do not reuse or expose unresolved legacy credentials.

## Deployment stages
1. Local developer environment with mock provider.
2. Isolated staging namespace and non-production database.
3. Ganeti adapter read-only connection using restricted credentials.
4. Security, load, restore and rollback tests.
5. Production change request with explicit owner approval.
6. Canary rollout; observe health and error budget.
7. Expand only after acceptance evidence.

## Rollback
Stop GCM workloads only; preserve shared Arena/MCP/Pulse services and data. Revert to the last tagged GCM release, restore GCM database from verified backup if schema rollback requires it, validate health, and record incident evidence. Never run destructive rollback commands without a reviewed change plan.

## Evidence checklist
Build ID, source commit, SBOM, image digest, test report, security scan, config version (no secrets), deployment log, health snapshot, backup/restore evidence, approval record and rollback result.
