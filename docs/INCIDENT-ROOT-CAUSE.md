# Incident Root Cause & Closure Record — Legacy Tunnel Credential
- **Recorded (UTC):** 20261202T005235Z
- **Affected Legacy Tunnel UUID:** `ee70463d-b74c-4f11-b2ef-3280f04068b0`
- **Dedicated Replacement Tunnel:** `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`)
- **Local Containment:** Legacy container `mcore-ai-arena-cloudflared-1` stopped if running; dedicated user service `mcore-cf-tunnel.service` (`1003:1003`) used instead.
- **Cloudflare Control-Plane Remediation:** `BLOCKED`
- **Required Closure Action:** Rotate/revoke legacy token and purge stale connections for `ee70463d-b74c-4f11-b2ef-3280f04068b0` in Cloudflare Zero Trust after confirming zero dependencies; never delete required active tunnels without authorization.
