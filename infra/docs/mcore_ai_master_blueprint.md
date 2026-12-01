# MCore AI Master Architecture & Governance Blueprint

**Legal Entity:** Meticulous Core Ltd.  
**Public Brand:** MCore  
**Motto:** Engineering Intelligence for the World.  
**Founder Identity:** Aminul Islam Shamim (AIS) — NID: Md. Aminul Islam | Family Name: Shamim  
**Founder ID:** `MCORE-FDR-AIS-001`  
**Runtime Identity:** `mcore-ai-arena` (`UID:1003`, `GID:1003`, non-root)

## 1. End-to-End Architecture & Zero-Cost Multi-Cloud Strategy
- **Zero-Inbound-Port Ingress:** Outbound-only Cloudflare QUIC/HTTP2 tunnel (`mcore-ai-plane` / `ee70463d-b74c-4f11-b2ef-3280f04068b0`) connects `MCORE-FDR-AIS-001` to Cloudflare Anycast Edge without exposing host firewall ports.
- **Microservices & Ports:**
  - `127.0.0.1:18088` — Arena Frontend & API (`arena.mcoreai.com`, Redis cache, backend orchestrator)
  - `127.0.0.1:18089` — MCore Gemini Router FastMCP (`mcp.mcoreai.com/mcp`, Streamable HTTP / JSON-RPC)
  - `127.0.0.1:18090` — Project Pulse Telemetry UI (`pulse.mcoreai.com`, `/api/overview`)
  - `nativebox-ais001` & `aaa` — Isolated sandbox execution, Qdrant/Postgres, and RADIUS/HTTP AAA services.
- **Caching & Performance:** Redis in-memory caching, Cloudflare Edge caching/TLS 1.3/HTTP/2, sub-second health probes, and semantic accessibility (`ARIA`, keyboard navigation, WCAG AA contrast).

## 2. Orchestration Matrix
| Plane | Component | Runtime / Binding | Auth / Policy |
| :--- | :--- | :--- | :--- |
| Ingress | `mcore-cf-tunnel` / `cloudflared` | QUIC / HTTP2 outbound | Cloudflare Zero Trust |
| Arena | `frontend`, `backend`, `redis` | `127.0.0.1:18088` + bridge | OTP (UI) + Service Token (`/api/*`) |
| MCP | `mcore-gemini-mcp.service` | `127.0.0.1:18089` (`UID 1003`) | Service Token (`CF-Access-Client-*`) |
| Pulse | `mcore-pulse.service` | `127.0.0.1:18090` (`UID 1003`) | Zero Trust Access + Local Ingest |
| Ops | `arena-healthcheck.sh` + `cron` | Every 5 min + `msmtp` alerts | `~/.secrets/cf-access-arena.curl` (`0600`) |

## 3. Compliance & AI Governance (SOC 2, ISO 27001, NIST, Hack23, AIOps / AIGov)
- **SOC 2 & ISO 27001:** Least-privilege non-root user (`mcore-ai-arena`), `0600`/`0700` secret isolation outside Git, audit logging (`syslog` + state-transition alerts), and reproducible infrastructure snapshots.
- **NIST AI RMF & AIGov:** Deterministic service routing, health-gated traffic, model/tool boundary controls on MCP endpoints, and human/service-token accountability.
- **Hack23 Secure Build Principles:** Minimal Alpine Linux runtime, non-root execution (`USER 1003:1003`), pinned dependencies, no embedded credentials, and automated CI security/build validation.

## 4. Audit-Defensible Closing Statement
Authored under Founder ID `MCORE-FDR-AIS-001` for **Meticulous Core Ltd.** (Public Brand: **MCore** — *"Engineering Intelligence for the World."*) by **Aminul Islam Shamim (AIS)** (NID: Md. Aminul Islam; Family Name: Shamim). All architectural claims, network topologies, access controls, and operational controls documented herein are structured for audit defensibility across SOC 2, ISO 27001, NIST, and Hack23 engineering standards.
