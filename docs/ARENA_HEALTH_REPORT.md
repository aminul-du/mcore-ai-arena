# MCore AI Arena — Health & Isolation Verification Report

- **Timestamp (UTC):** `2026-12-01T21:51:13Z`
- **Host:** `MCORE-FDR-AIS-001`

## Endpoint Verification
| Service | Endpoint | Status |
| :--- | :--- | :--- |
| Arena API | `http://127.0.0.1:18088/api/health` | `HTTP 200` |
| Gemini MCP (Streamable-HTTP Initialize) | `http://127.0.0.1:18089/mcp` | `HTTP 000000` |
| Pulse Server | `http://127.0.0.1:18090/` | `HTTP 000000` |
| Public Arena Edge | `https://arena.mcoreai.com/api/health` | `HTTP 200` |

## Active UID 1003 Processes
```text
mcore-a+  1003   13420 /usr/bin/cloudflared tunnel --config /home/mcore-ai-arena/.cloudflared/mcore-ai-plane.yml run mcore-ai-plane
```
