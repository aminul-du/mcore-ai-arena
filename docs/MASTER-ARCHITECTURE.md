# MCORE AI Arena — Master Architecture (v4.0.0)
- **Timestamp (UTC):** 20261202T005235Z
- **Host:** MCORE-FDR-AIS-001 | **Runtime Identity:** `mcore-ai-arena` (`1003:1003`)
- **Repository:** `/srv/mcore/mcore-ai-arena` (`aminul-du/mcore-ai-arena`)
- **Dedicated Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`) -> `391d621e-508e-428d-8a14-452db9e825e8.cfargotunnel.com` (locally managed via `mcore-cf-tunnel.service`)

## Origin Topology
| Hostname | Origin Target | Access Policy |
| :--- | :--- | :--- |
| `arena.mcoreai.com` | `http://127.0.0.1:18088` | Public application |
| `mcp.mcoreai.com` | `http://127.0.0.1:18089` | Authenticated AI clients (CF Access Service Auth) |
| `pulse.mcoreai.com` | `http://127.0.0.1:18090` | Authorized operators (CF Access identity policy) |

## Mode & Isolation Boundaries
- Provider adapter (`scripts/local/provider_mode_adapter.py`) supports `DEMO`, `DEVELOPMENT`, and `PRODUCTION`, tagging `DEMO` outputs with `[SIMULATED-DEMO]`.
- Unrelated services, tunnels, and repositories remain untouched.
