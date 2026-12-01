# MCore AI Arena — Deployment & Recovery Runbook

- **Timestamp (UTC):** `2026-12-01T22:40:05Z`
- **Runtime Identity:** `mcore-ai-arena` (`UID:1003`)
- **Tunnel UUID:** `391d621e-508e-428d-8a14-452db9e825e8` (`~/.cloudflared/mcore-ai-plane.yml`)

## Service Management (UID 1003 User Systemd)
- MCP (`18089`) & Pulse (`18090`) & Tunnel (`mcore-ai-plane`) run under `mcore-ai-arena` (`UID:1003`) via `systemctl --user`.
- Backups are stored under `/srv/mcore/mcore-ai-arena/.backups/final-repair-20261201T224005Z` without overwriting unrelated `UID:1000` services.
- Never force-push to `main` or commit `.env`, keys, tokens, or credentials.
