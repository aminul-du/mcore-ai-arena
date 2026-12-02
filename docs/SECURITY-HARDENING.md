# MCORE AI Arena — Security Hardening Posture
- **Timestamp (UTC):** 20261202T005235Z
- **Host:** MCORE-FDR-AIS-001 | **Runtime Identity:** `mcore-ai-arena` (`1003:1003`)
- **Origin Network Isolation (18088-18090 loopback-only):** `FAIL`
- **Non-Loopback Listener Lines (if any):**
```text
LISTEN 0      2048          0.0.0.0:18090      0.0.0.0:*    users:(("uvicorn",pid=90819,fd=6))       
LISTEN 0      2048          0.0.0.0:18089      0.0.0.0:*    users:(("python",pid=90816,fd=6))        
```
- **TLS/TCP 443 Edge Verification:** `YES`
- **State/Config Permissions:** `0600` on tunnel config/checkpoints; `0640` on sanitized evidence/docs; secret redaction applied to logs and evidence.
