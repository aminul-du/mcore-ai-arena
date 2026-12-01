# MCore AI Arena — Upgrade Report

- **Timestamp (UTC):** `2026-12-01T21:51:13Z`
- **Host:** `MCORE-FDR-AIS-001`
- **Runtime User / UID:** `mcore-ai-arena` (`UID:1003`)
- **Backup Location:** `/srv/mcore/mcore-ai-arena/.backups/upgrade-20261201T215113Z`
- **Compose Validation:** `COMPOSE_CONFIG=VALID`
- **Test Validation:** Backend Python bytecode compilation (py_compile) passed.

## Actions Performed
1. Verified non-interactive SSH authentication and repository sync on `git@github.com:aminul-du/mcore-ai-arena.git`.
2. Backed up existing `docker-compose.*.yml` and `UID:1003` systemd user units.
3. Rebuilt clean `UID:1003` Python virtual environment at `/home/mcore-ai-arena/mcore-isolated/venv` and updated `/srv/mcore/mcp-gemini-router` ownership so `mcore-gemini-mcp.service` (`18089`) and `mcore-pulse.service` (`18090`) execute under `UID:1003` without referencing `/home/mcoreai`.
4. Left healthy `18088` Arena containers and unrelated `UID:1000` services untouched.
