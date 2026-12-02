# Cloudflare Mapping — mcoreai.com
- **Zone:** `mcoreai.com` (Account: `41903f4febb2c66dffd4ffcae558e692`)
- **Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`), CNAME target `391d621e-508e-428d-8a14-452db9e825e8.cfargotunnel.com` (proxied, TTL auto)
- **Routes:**
  - `arena.mcoreai.com` (record `005c02fc89fc48490a7006aded690651`) -> `http://127.0.0.1:18088`
  - `mcp.mcoreai.com` -> `http://127.0.0.1:18089`
  - `pulse.mcoreai.com` -> `http://127.0.0.1:18090`
  - Catch-all -> `http_status:404`
- **Out-of-Scope Zones:** `mcoreai.dev` and `mcoreai.tech` are excluded from automatic modification.
