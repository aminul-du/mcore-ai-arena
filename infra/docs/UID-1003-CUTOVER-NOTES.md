# UID-1003 Service Isolation Notes (`mcore-ai-arena`)

- **Target Runtime Account:** `mcore-ai-arena` (`UID:1003`), isolated from `mcoreai` (`UID:1000`).
- **Tunnel & Ports:** `cloudflared` (`391d621e-508e-428d-8a14-452db9e825e8`) routing `arena.mcoreai.com` (`127.0.0.1:18088`), `mcp.mcoreai.com` (`127.0.0.1:18089`), and `pulse.mcoreai.com` (`127.0.0.1:18090`).
- **Pre-Switch Check:** Confirm no duplicate bind/port conflicts exist on `18088–18090` before stopping `mcoreai` user units.
