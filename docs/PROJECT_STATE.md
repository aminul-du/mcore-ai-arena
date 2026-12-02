# Project State — MCore AI Arena
- **Local Stack:** Arena (`18088`), Gemini MCP (`18089`, `initialize` + `tools/list` verified), and Pulse (`18090`) run under UID/GID 1003.
- **Tunnel Config:** `/home/mcore-ai-arena/.cloudflared/mcore-ai-plane.yml` targets UUID `391d621e-508e-428d-8a14-452db9e825e8` across `arena`, `mcp`, and `pulse` with `http_status:404` catch-all.
- **DNS Baseline:** `arena.mcoreai.com` (record `005c02fc89fc48490a7006aded690651`) previously pointed to `ee70463d-b74c-4f11-b2ef-3280f04068b0`; `mcp.mcoreai.com` and `pulse.mcoreai.com` lacked DNS records prior to reconciliation.
- **Dhaka VPS Migration:** Held pending separate AIS authorization and full MCORE-D8 gate satisfaction.
