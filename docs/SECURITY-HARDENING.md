# MCORE AI Arena — Security Hardening Posture
- **Timestamp (UTC):** 20261202T005741Z
- **Host:** MCORE-FDR-AIS-001 | **Runtime Identity:** `mcore-ai-arena` (`1003:1003`)
- **Origin Network Isolation (18088-18090 loopback-only):** `FAIL`
- **Non-Loopback Listeners Observed:**
```text
LISTEN 0      2048          0.0.0.0:18090      0.0.0.0:*    users:(("uvicorn",pid=90819,fd=6))       
LISTEN 0      2048          0.0.0.0:18089      0.0.0.0:*    users:(("python",pid=90816,fd=6))        
```
- **MCP Unauth / Invalid / Auth Probes:** unauth=`200`, invalid=`200`, auth=`NOT_TESTED_NO_CREDS`, tools_list=`NOT_TESTED`, tool_call=`NOT_TESTED`
- **Pulse Unauth / Auth Probes:** unauth=`200`, auth=`NOT_TESTED_NO_CREDS`
