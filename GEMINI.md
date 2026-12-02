# GEMINI.md — MCore AI Arena Operational & Continuity Charter
- **Governance:** MCORE-UCIAA v3.4 | **Verification:** MCORE-D8 | **Authority:** AIS
- **Host:** MCORE-FDR-AIS-001 | **Runtime User:** mcore-ai-arena (UID/GID 1003)
- **Canonical Repo:** `git@github.com:aminul-du/mcore-ai-arena.git` (`main`) at `/srv/mcore/mcore-ai-arena` (Infra repo: `/home/mcore-ai-arena/mcore-ai-infra`)
- **Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`), config `/home/mcore-ai-arena/.cloudflared/mcore-ai-plane.yml`, CNAME target `391d621e-508e-428d-8a14-452db9e825e8.cfargotunnel.com`
- **Ingress:** `arena.mcoreai.com` -> `127.0.0.1:18088`, `mcp.mcoreai.com` -> `127.0.0.1:18089`, `pulse.mcoreai.com` -> `127.0.0.1:18090`, fallback `http_status:404`
- **Dhaka VPS:** Migration package prepared (`infra/dhaka-vps-manifest.json`); cutover strictly blocked without separate AIS authorization.
