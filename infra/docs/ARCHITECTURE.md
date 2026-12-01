# MCore Portable Microservice & MicroVM Architecture

- **Organization:** Meticulous Core Ltd. (`MCore`) — Founder `MCORE-FDR-AIS-001` (Aminul Islam Shamim / AIS)
- **Authoritative Git Remote:** `git@github.com:aminul-du/mcore-ai-arena.git`
- **Canonical Git Identity:** `aminul-du <aminul@aminul-du.com>`
- **Isolated Runtime Principal:** `mcore-ai-arena` (`UID:1003`)
- **SSH Key Fingerprint:** `SHA256:3TgDIb+Nn/uberMqc+AdldoU82ph9VlN0/sJ+GuVOM0 aminul@aminul-du.com`
- **Microservice Topology:**
  - `arena-frontend` & `arena-backend` + `redis` (`127.0.0.1:18088`) -> `https://arena.mcoreai.com`
  - `mcp-gemini-router` (`127.0.0.1:18089`) -> `https://mcp.mcoreai.com`
  - `pulse-server` (`127.0.0.1:18090`) -> `https://pulse.mcoreai.com`
- **Multi-Cloud / MicroVM Portability:**
  1. `git clone git@github.com:aminul-du/mcore-ai-arena.git /srv/mcore/mcore-ai-arena`
  2. `cp .env.example .env` and populate secrets
  3. `sudo bash deploy/bootstrap.sh`
