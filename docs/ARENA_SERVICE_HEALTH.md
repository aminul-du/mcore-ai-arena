# MCore AI Arena — Service Health & Endpoint Report

- **Timestamp (UTC):** `2026-12-01T22:40:05Z`
- **Host:** `MCORE-FDR-AIS-001`

## Endpoint Results
| Component | Endpoint / Protocol | Result |
| :--- | :--- | :--- |
| Arena Local | `http://127.0.0.1:18088/api/health` | `HTTP 200` |
| Arena Public | `https://arena.mcoreai.com/api/health` | `HTTP 200` |
| Pulse Local | `http://127.0.0.1:18090/` | `HTTP 200` |
| Pulse Public | `https://pulse.mcoreai.com/` | `HTTP 000000` |
| MCP Public | `https://mcp.mcoreai.com/mcp` | `HTTP 000000` |

## MCP Streamable HTTP JSON-RPC Evidence
### `initialize`
```text
curl: (7) Failed to connect to 127.0.0.1 port 18089 after 0 ms: Could not connect to server
```

### `tools/list`
```text
curl: (7) Failed to connect to 127.0.0.1 port 18089 after 0 ms: Could not connect to server
```

## Listening Sockets (18088–18090)
```text
LISTEN 0      4096        127.0.0.1:18088      0.0.0.0:*    users:(("docker-proxy",pid=1740,fd=4))   
LISTEN 0      2048          0.0.0.0:18090      0.0.0.0:*    users:(("uvicorn",pid=28007,fd=6))       
```
