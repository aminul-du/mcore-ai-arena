# MCORE AI Arena — Master Deployment Runbook (v4.1.0)
- **Generated (UTC):** 20261202T005741Z
- **Master Script:** `/root/mcore-arena-enterprise-final-v4.sh`
- **Modes:** `--apply`, `--resume`, `--verify`, `--rollback <tunnel|git|all>`, `--export-evidence` (read-only evidence bundle)

## Execution Rules
1. Validate syntax first: `bash -n /root/mcore-arena-enterprise-final-v4.sh`
2. Execute remediation: `/root/mcore-arena-enterprise-final-v4.sh --apply`
3. Resume incomplete checkpoints only: `/root/mcore-arena-enterprise-final-v4.sh --resume`
4. Verify non-destructively: `/root/mcore-arena-enterprise-final-v4.sh --verify`
5. Export sanitized read-only bundle: `/root/mcore-arena-enterprise-final-v4.sh --export-evidence`
