# GEMINI.md — MCore AI Arena Operational & Continuity Charter
- **Governance:** MCORE-UCIAA v3.4 | **Verification:** MCORE-D8 | **Authority:** AIS
- **Host:** MCORE-FDR-AIS-001 | **Runtime User:** mcore-ai-arena (UID/GID 1003)
- **Repositories:** `/srv/mcore/mcore-ai-arena` (canonical `git@github.com:aminul-du/mcore-ai-arena.git`, branch `main`) & `/home/mcore-ai-arena/mcore-ai-infra`
- **Target Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`), QUIC, config `/home/mcore-ai-arena/.cloudflared/mcore-ai-plane.yml`
- **Service Mappings:** `arena.mcoreai.com` -> `127.0.0.1:18088`, `mcp.mcoreai.com` -> `127.0.0.1:18089`, `pulse.mcoreai.com` -> `127.0.0.1:18090`, fallback `http_status:404`
- **Boundaries:** Never modify AIS001 or AIS-PMSA-PMICS-DUCSE or tunnel `78d7fa3b-c30b-44eb-a474-d3d0aa2d963d`; never modify `mcoreai.dev`/`mcoreai.tech` automatically; never initiate Dhaka VPS cutover without separate AIS authorization.
