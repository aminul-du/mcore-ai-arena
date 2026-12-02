# MCore AI Arena — Master Architecture (v4.0)

- **Host:** `MCORE-FDR-AIS-001` | **Runtime User:** `mcore-ai-arena` (UID/GID `1003/1003`)
- **Repository:** `/srv/mcore/mcore-ai-arena` (`aminul-du/mcore-ai-arena`)
- **Dedicated Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8` -> `391d621e-508e-428d-8a14-452db9e825e8.cfargotunnel.com`, locally managed)

## Canonical Domain & Origin Mapping

| Domain | Local Origin | Access Policy |
|---|---|---|
| `arena.mcoreai.com` | `http://127.0.0.1:18088` | Public application |
| `mcp.mcoreai.com` | `http://127.0.0.1:18089` | Authenticated AI clients |
| `pulse.mcoreai.com` | `http://127.0.0.1:18090` | Authorized operators |

All unrelated projects (`ais001`, `ais-pmsa-pmics-ducse`, `mcoreai.dev`) remain isolated and untouched.
