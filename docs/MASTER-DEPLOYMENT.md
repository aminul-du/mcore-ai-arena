# MCORE AI Arena — Master Deployment Runbook (v4.0.0)
- **Generated (UTC):** 20261202T005235Z
- **Master Script:** `/root/mcore-arena-enterprise-final-v4.sh`
- **Supported Modes:** `--apply`, `--resume`, `--verify`, `--rollback <tunnel|git|all>`, `--export-evidence`

## Standard Execution Sequence
1. Syntax check: `bash -n /root/mcore-arena-enterprise-final-v4.sh`
2. Apply & snapshot: `/root/mcore-arena-enterprise-final-v4.sh --apply`
3. Resume after external CF/auth changes: `/root/mcore-arena-enterprise-final-v4.sh --resume`
4. Read-only verification: `/root/mcore-arena-enterprise-final-v4.sh --verify`
5. Export evidence bundle: `/root/mcore-arena-enterprise-final-v4.sh --export-evidence`
