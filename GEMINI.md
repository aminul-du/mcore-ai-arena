# GEMINI.md — MCore AI Arena Operational & Continuity Charter
- **Governance:** MCORE-UCIAA v3.4 / MCORE-D8 | **Authority:** AIS (`MCORE-FDR-AIS-001`)
- **Runtime Identity:** `mcore-ai-arena` (`UID 1003` / `GID 1003`)
- **Canonical Repo:** `git@github.com:aminul-du/mcore-ai-arena.git` (`main`)
- **Service Endpoints:** Arena (`18088`), Gemini MCP (`18089`, requires `mcp<2`), Pulse (`18090`), Tunnel `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`)
- **Strict Rules:** Never touch `UID 1000` (`mcoreai`) services or unrelated tunnels; never force-push; never commit secrets; always verify MCP JSON-RPC `initialize` + `tools/list`.
