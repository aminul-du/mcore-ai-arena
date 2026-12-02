# MCore AI Arena — Master Deployment Guide (v4.0)

- **User Service:** `mcore-cf-tunnel.service` under `mcore-ai-arena` (UID `1003`) using `/home/mcore-ai-arena/.cloudflared/mcore-ai-plane.yml`.
- **Execution Modes:** `/root/mcore-arena-enterprise-final-v4.sh [--apply|--resume|--verify|--rollback <tunnel|git|all>|--export-evidence]`.
- **Modes Supported:** `DEMO` (explicit simulated responses), `DEVELOPMENT`, and `PRODUCTION`.
