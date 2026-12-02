<div align="center">

<img src="docs/assets/arena-banner.svg" alt="MCore AI Arena — Enterprise Engineering Workspace" width="100%">

![Release: v2.1 development](https://img.shields.io/badge/Release-v2.1%20development-2563eb?style=flat-square) ![MCORE D8: PARTIAL](https://img.shields.io/badge/MCORE%20D8-PARTIAL-d97706?style=flat-square) ![Public UI: deployed](https://img.shields.io/badge/Public%20UI-deployed-16a34a?style=flat-square) ![Native CLIs: 4 of 4 installed](https://img.shields.io/badge/Native%20CLIs-4%20of%204%20installed-16a34a?style=flat-square)

[![Enterprise Integration](https://github.com/aminul-du/mcore-ai-arena/actions/workflows/arena-enterprise-integration.yml/badge.svg?branch=feature%2Fenterprise-uiux-v21-migration)](https://github.com/aminul-du/mcore-ai-arena/actions/workflows/arena-enterprise-integration.yml)
[![Isolated CI](https://github.com/aminul-du/mcore-ai-arena/actions/workflows/arena-v2-ci.yml/badge.svg?branch=feature%2Fenterprise-uiux-v21-migration)](https://github.com/aminul-du/mcore-ai-arena/actions/workflows/arena-v2-ci.yml)

**[Live Arena](https://arena.mcoreai.com/) · [Architecture](docs/MASTER-ARCHITECTURE.md) · [Roadmap](docs/roadmap/NEXT-IMPLEMENTATION-SEQUENCE.md) · [Evidence](docs/TECHNOLOGY-EVIDENCE-REGISTER.md) · [GitHub Actions](https://github.com/aminul-du/mcore-ai-arena/actions)**

</div>

> [!IMPORTANT]
> Public React UI deployment is verified in operator logs; privileged public APIs are intentionally blocked. The authenticated hybrid workspace is local staging. Full enterprise production acceptance remains **PARTIAL**. CLI installation is not proof of model execution.

## Platform overview

MCore AI Arena is a provider-neutral engineering workspace combining browser compute, Rust/Axum routing, Python/FastAPI services, persistent workspaces, local monitoring jobs and operational visibility.

| Experience | Verified scope |
|---|---|
| Enterprise console | React browser integration and authenticated local workspace |
| Browser runtime | Seven original preview themes, WASM, file import, OPFS and SHA-256 worker |
| Hybrid backend | Rust gateway → Python workspace API; persistent SQLite state |
| Operations | Local health jobs, TCP availability dashboard, service restart persistence |
| Security | Shared bearer-token tests, local dependency audits, secret scan and recovery tests; multi-user IAM pending |

## Architecture

```mermaid
flowchart TD
  U["Public browser"] --> C["Cloudflare · unchanged"] --> P["Public React UI · 18088"]
  P -. "Privileged API blocked" .-> X["Access gate"]
  L["Local engineering browser"] --> G["Rust / Axum · 18192"]
  G --> W["Python / FastAPI · 18191"]
  W --> D[("SQLite workspace + jobs")]
  D --> S["Monitoring scheduler"]
  W --> O["Operations · TCP probes"]
  W -. "Preparation only" .-> A["Gemini / Claude / OpenCode / Codex"]
  W -. "Pending" .-> I["Multi-user IAM + SSH/SFTP"]
  R["Legacy Docker UI · 18288"]
  classDef live fill:#14532d,stroke:#4ade80,color:#fff
  classDef local fill:#164e63,stroke:#22d3ee,color:#fff
  classDef pending fill:#78350f,stroke:#fbbf24,color:#fff
  classDef legacy fill:#334155,stroke:#94a3b8,color:#fff
  class P,C live
  class L,G,W,D,S,O local
  class X,A,I pending
  class R legacy
```

| Surface | Endpoint | Boundary |
|---|---|---|
| Public Arena | [arena.mcoreai.com](https://arena.mcoreai.com/) | Static demonstration, port 18088 |
| Hybrid staging | `http://127.0.0.1:18192/enterprise/enterprise.html` | Local authenticated application |
| Workspace API | `http://127.0.0.1:18191` | Loopback |
| Legacy UI | `http://127.0.0.1:18288/` | Preserved for recovery |

MCP and Pulse exposure/authentication review is tracked in the master plan. Cloudflare changes and Dhaka VPS cutover are outside this documentation update.

## Native provider readiness

| Provider | Verified installed version | Application execution |
|---|---|---|
| Gemini CLI | 0.70.0 | NOT TESTED |
| Claude Code | 2.1.334 | NOT TESTED |
| OpenCode | 2.4.3 | NOT TESTED |
| Codex | 0.173.0 | NOT TESTED |

Versions are operator-reported checkpoints, not claims of latest releases. Credentials and usage approval are separate gates.

## Technology stack

![React: UI](https://img.shields.io/badge/React-UI-087ea4?style=flat-square) ![Rust: Axum](https://img.shields.io/badge/Rust-Axum-b45309?style=flat-square) ![Python: 3.14](https://img.shields.io/badge/Python-3.14-3776ab?style=flat-square) ![FastAPI: API](https://img.shields.io/badge/FastAPI-API-059669?style=flat-square) ![WebAssembly: browser](https://img.shields.io/badge/WebAssembly-browser-654ff0?style=flat-square) ![SQLite: persistence](https://img.shields.io/badge/SQLite-persistence-0f80a0?style=flat-square) ![Debian: 13](https://img.shields.io/badge/Debian-13-a80030?style=flat-square) ![GitHub Actions: CI](https://img.shields.io/badge/GitHub%20Actions-CI-2088ff?style=flat-square)

## Engineering continuity

| Stage | Next deliverable |
|---|---|
| 01 · Identity & security | Multi-user IAM, RBAC and per-user isolation |
| 02 · AI execution | Native adapters, sandboxing and usage accounting |
| 03 · Secure terminal | Authorized SSH/SFTP broker |
| 04 · Public full stack | Reviewed authenticated public backend |
| 05 · DevSecOps | Reproducibility, security, recovery and release acceptance |

Read the [Next Implementation Sequence](docs/roadmap/NEXT-IMPLEMENTATION-SEQUENCE.md) and [Remaining Master Execution Plan](docs/roadmap/REMAINING-MASTER-EXECUTION-PLAN.md) before coding.

## Verification checkpoint

Both remote workflows passed on the CI repair commit [`a750f47`](https://github.com/aminul-du/mcore-ai-arena/commit/a750f477cdc97446b5565bc6c644edc43ab7ec7a): [Enterprise Integration](https://github.com/aminul-du/mcore-ai-arena/actions/runs/46811082317) and [Isolated CI](https://github.com/aminul-du/mcore-ai-arena/actions/runs/46811082507). Recheck workflow badges and results for newer commits. CI success does not establish production CD acceptance.

## Documentation hub

| Architecture & engineering | Operations & governance |
|---|---|
| [Master architecture](docs/MASTER-ARCHITECTURE.md) | [Technology evidence](docs/TECHNOLOGY-EVIDENCE-REGISTER.md) |
| [Architecture baseline](ARCHITECTURE.md) | [Deployment](DEPLOYMENT.md) |
| [API reference](API-REFERENCE.md) | [Security](SECURITY.md) |
| [UI/UX baseline](UI-UX-BASELINE.md) · [UI/UX roadmap](UI-UX-ROADMAP.md) | [Verification status](VERIFICATION-STATUS.md) |
| [Dependencies](DEPENDENCY-MATRIX.md) · [System packages](SYSTEM-PACKAGES.md) | [Gap register](GAP-REGISTER.md) |
| [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) | [Handover](PROJECT-HANDOVER.md) · [Contributing](CONTRIBUTING.md) |

**Governance:** MCORE-UCIAA v3.4 · MCORE-D8 · AIS human authority. SOC 2 readiness and HACK13 remain provisional, not certifications. No paid provisioning, secret disclosure, protected-branch changes or production promotion without authorization.

<div align="center">

**MCore — Engineering Intelligence for the World**

</div>
