# MCore AI Arena

**Governance:** MCORE-UCIAA v3.4 | **Verification:** MCORE-D8 (PARTIAL - Dev Baseline) | **Security:** SOC 2 Readiness (Provisional) + HACK13 (Provisional 13-Domain)
**Host:** MCORE-FDR-AIS-001 | **Runtime:** mcore-ai-arena (UID/GID 1003/1003) | **Tunnel:** mcore-ai-plane (391d621e-508e-428d-8a14-452db9e825e8)

## Executive Overview

MCore AI Arena coordinates multi-provider AI orchestration, MCP routing (127.0.0.1:18089), Pulse monitoring (127.0.0.1:18090), and the core Arena application origin (127.0.0.1:18088). Tag v1.0.0-uiux-baseline establishes a clean, version-controlled development baseline for the next UI/UX phase without claiming formal production security certification.

## Architecture Diagram

```mermaid
flowchart LR
  subgraph Clients["Clients"]
    U["Web UI / Arena User"]
    AI["Authenticated MCP Client"]
    OP["Authorized Operator"]
  end
  subgraph Edge["Cloudflare Edge (mcoreai.com)"]
    DNS["Proxied CNAMEs -> 391d621e-508e-428d-8a14-452db9e825e8.cfargotunnel.com"]
    ZT["Zero Trust Access (Pending Write Scope)"]
  end
  subgraph Host["MCORE-FDR-AIS-001 (UID/GID 1003)"]
    CF["mcore-cf-tunnel.service (mcore-ai-plane)"]
    A1["Arena Origin :18088"]
    M1["MCP Router :18089"]
    P1["Pulse Monitor :18090"]
    RD["Redis / Shared State"]
  end
  subgraph Planned["Planned UI/UX & Dhaka VPS"]
    UI2["Enterprise UI/UX Upgrade"]
    VPS2["Bangladesh Dhaka VPS (Not Cut Over)"]
  end
  U --> DNS --> CF --> A1
  AI --> DNS --> ZT -.-> CF --> M1
  OP --> DNS --> ZT -.-> CF --> P1
  A1 --> RD
  M1 --> RD
  P1 --> RD
  UI2 -.-> A1
  VPS2 -.-> Host
```

## Live Endpoints & Policy

* **Arena:** https://arena.mcoreai.com -> http://127.0.0.1:18088 (Public application)
* **MCP:** https://mcp.mcoreai.com -> http://127.0.0.1:18089 (Authenticated AI clients)
* **Pulse:** https://pulse.mcoreai.com -> http://127.0.0.1:18090 (Authorized operators)
* **Dhaka VPS Cutover:** NOT_EXECUTED until gates pass and AIS approves.

## Documentation Index

* [ARCHITECTURE.md](./ARCHITECTURE.md)
* [DEPLOYMENT.md](./DEPLOYMENT.md)
* [API-REFERENCE.md](./API-REFERENCE.md)
* [UI-UX-BASELINE.md](./UI-UX-BASELINE.md)
* [UI-UX-ROADMAP.md](./UI-UX-ROADMAP.md)
* [GAP-REGISTER.md](./GAP-REGISTER.md)
* [SYSTEM-PACKAGES.md](./SYSTEM-PACKAGES.md)
* [DEPENDENCY-MATRIX.md](./DEPENDENCY-MATRIX.md)
* [SECURITY.md](./SECURITY.md)
* [CHANGELOG.md](./CHANGELOG.md)
* [CONTRIBUTING.md](./CONTRIBUTING.md)
* [ROADMAP.md](./ROADMAP.md)
* [PROJECT-HANDOVER.md](./PROJECT-HANDOVER.md)
* [VERIFICATION-STATUS.md](./VERIFICATION-STATUS.md)
