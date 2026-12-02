# MCore AI Arena v2.0.1 Flowcharts

## Seven-Theme Corporate UI Engine
```mermaid
flowchart LR
  T{"Theme Engine"} -->|Dark| T1["Dark"]
  T -->|Light| T2["Light"]
  T -->|Cyber| T3["Cyber"]
  T -->|Solar| T4["Solar"]
  T -->|High Contrast| T5["High Contrast"]
  T -->|System Auto| T6["System Auto"]
  T -->|Custom| T7["Custom Corporate"]

flowchart TD
  REQ["Incoming Request"] --> B{"Resource Profile"}
  B -->|Low Latency| EDGE["Edge Runtime (WASM)"]
  B -->|High Privacy| LOCAL["Sovereign Local"]
  B -->|Heavy Compute| REMOTE["Remote Provider"]
  B -->|Hybrid| HYB["Browser + Edge Hybrid"]
