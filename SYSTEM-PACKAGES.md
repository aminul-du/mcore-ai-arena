# System Packages & Software Inventory

* **Captured At:** 2026-12-02T01:53:18Z | **Host:** MCORE-FDR-AIS-001 | **User:** mcore-ai-arena (1003:1003)

| Layer | Component | Observed Version | Notes |
|---|---|---|---|
| OS & Kernel | Linux / systemd | Linux 6.18.58.1-microsoft-standard-WSL2 x86_64 GNU/Linux | User systemd units enabled via loginctl enable-linger |
| Runtimes | Python / Node.js | Python 3.14.0 / v26.13.1 | Preserve working versions unless a task requires change |
| Tunnel & Containers | cloudflared / Docker | cloudflared version 2026.11.2 (built 2026-11-23-13:03 UTC) / Docker version 26.1.5+dfsg1, build a72d7cd | Dedicated tunnel 391d621e-508e-428d-8a14-452db9e825e8; preserve unrelated containers |
| Services & Ports | Arena / MCP / Pulse | 18088 / 18089 / 18090 | Loopback origins; Redis for state/caching |
