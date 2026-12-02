# Arena Architecture

Target topology; security acceptance remains partial.

```mermaid
flowchart TD
    U[Human and AI Clients] --> CF[Cloudflare Edge]
    CF --> T[mcore-ai-plane]
    T --> A[Arena - Port 18088]
    T --> M[MCP - Port 18089]
    T --> P[Pulse - Port 18090]
    A --> B[Backend]
    B --> R[Redis]
    M --> G[Provider Adapters]
    G --> D[Demo Mode]
    G --> PR[Production Providers]
```

## Development Lifecycle

```mermaid
flowchart LR
    S[Source Code] --> V[Version Control]
    V --> GH[GitHub]
    GH --> UI[UI UX Upgrade]
    UI --> SEC[Security Acceptance]
    SEC --> VPS[Authorized VPS Migration]
```
