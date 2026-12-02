# Arena v2.1.0 incremental migration

Design baseline accepted 2026-12-02. Original release `v1.0.0-uiux-baseline`, SHA `42bb2581f8544b2339d172576be6ef675e1010a7`, remains untouched. This feature branch adds Rust core, gateway, WASM and a separate static preview under the existing frontend; existing React/Python, MCP/Pulse and deployment files remain canonical until migrated and tested. No production promotion or VPS cutover.

```mermaid
flowchart LR
  A[Existing React and Python] --> B[Compatibility contracts]
  C[New browser preview] --> D[Rust gateway and WASM]
  D --> B
  B --> E[Isolated CI and staging]
  E --> F[Approved promotion only]
```

## Gaps retained

- Existing production workflows are copied to a branch-only quarantine directory and removed from workflow discovery to avoid automatic deployment. Restore/review before merge; do not merge this branch as-is.
- Current MCP/Pulse authentication, legacy credential revocation, origin isolation, restore validation and Cloudflare authorization remain unresolved until evidenced. SOC 2 formal attestation not performed; HACK13 provisional/unverified.
- Preview is not the final AIS Tutor visual audit or React redesign. It has seven themes and local text-file operations, but SSH, remote files, native providers, real quotas, persistent jobs, bilingual UI and edge routing are not implemented here.
- Python lock records resolved versions, not hashes. Rust and npm locks must be generated and verified locally. CI action tags are not immutable commit pins yet. SBOM, browser E2E, runtime parity, canonical Compose normalization and full clean-checkout verification remain open.
- No unrelated cron, NativeBox, tunnel or systemd change is made. Existing nested source snapshots remain until ownership and runtime dependencies are verified.
