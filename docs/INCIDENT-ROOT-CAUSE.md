# Incident Root Cause & Closure Record — Legacy Tunnel Credential
- **Recorded (UTC):** 20261202T005741Z
- **Affected Legacy Tunnel UUID:** `ee70463d-b74c-4f11-b2ef-3280f04068b0`
- **Local Reference Check:** `LOCAL_REFS_FOUND`
- **Dedicated Replacement Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`)
- **Cloudflare Control-Plane Remediation:** `BLOCKED`
- **Required Closure Action:** Rotate/revoke exposed credential on `ee70463d-b74c-4f11-b2ef-3280f04068b0` and purge active connections after confirming zero dependencies; never restore DNS to the legacy tunnel or delete unrelated tunnels.
