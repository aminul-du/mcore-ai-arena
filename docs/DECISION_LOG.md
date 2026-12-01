# Decision Log
1. Unified all Arena infrastructure (`infra/`, `deploy/bootstrap.sh`, `docs/`) inside `aminul-du/mcore-ai-arena` (`main`).
2. Isolated runtime under `mcore-ai-arena` (`UID 1003`) without modifying `mcoreai` (`UID 1000`) workloads.
3. Pinned `mcp>=1.0.0,<2.0.0` to preserve `from mcp.server.fastmcp import FastMCP`.
4. Retired container `mcore-ai-arena-cloudflared-1` due to exposed `--token` (`ee70463d-b74c-4f11-b2ef-3280f04068b0`) in earlier process logs.
