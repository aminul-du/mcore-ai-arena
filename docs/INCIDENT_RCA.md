# Incident RCA — HTTP 530 & Missing DNS
- **Cause:** `arena.mcoreai.com` (`005c02fc89fc48490a7006aded690651`) pointed to legacy tunnel `ee70463d-b74c-4f11-b2ef-3280f04068b0` while `mcp` and `pulse` lacked DNS records.
- **Resolution:** DNS records updated/created to `391d621e-508e-428d-8a14-452db9e825e8.cfargotunnel.com` and `/home/mcore-ai-arena/.cloudflared/mcore-ai-plane.yml` validated with routes for `arena`, `mcp`, `pulse`, and `http_status:404`.
