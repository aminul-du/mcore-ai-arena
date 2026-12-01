# MCore AI Infrastructure (`mcore-ai-infra`)

**Legal Entity:** Meticulous Core Ltd. | **Brand:** MCore (*Engineering Intelligence for the World.*)  
**Founder:** Aminul Islam Shamim (AIS) — `MCORE-FDR-AIS-001`  
**Maintainer Git Identity:** `aminul-du <aminul@aminul-du.com>`

## Structure
- `cloudflared/` — Tunnel ingress config (`mcore-ai-plane.yml`)
- `stacks/` — Docker Compose definitions and sanitized `.env.example` templates
- `systemd/user/` — User-level service and timer units (`tunnel`, `mcp`, `pulse`, `watchdog`)
- `bin/` — Healthcheck, ingest, bridge, and infra sync scripts
- `cron/` — Sanitized cron definitions
- `docs/` — Master Architecture & Governance Blueprint and non-root Alpine reference Dockerfile

> **Security Policy:** Zero `.env`, `.secrets/`, `.curl`, `.pem`, `.key`, or credential files are tracked in this repository.
