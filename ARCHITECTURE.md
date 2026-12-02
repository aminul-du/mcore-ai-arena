# System Architecture

- **Web App (`mcore-ai-arena-app`):** `127.0.0.1:18088` -> `https://arena.mcoreai.com`
- **MCP Router (`mcp-gemini-router`):** `127.0.0.1:18089` -> `https://mcp.mcoreai.com`
- **Telemetry (`mcore-pulse`):** `127.0.0.1:18090` -> `https://pulse.mcoreai.com`
- **Ingress Tunnel (`cloudflared`):** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`)
- **Flowcharts:** See `docs/diagrams/ARENA-FLOWCHARTS.md`.
