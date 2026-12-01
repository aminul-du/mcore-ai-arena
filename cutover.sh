#!/usr/bin/env bash
set -Eeuo pipefail
ACCT=41903f4febb2c66dffd4ffcae558e692
TUN=ee70463d-b74c-4f11-b2ef-3280f04068b0
ZONE=mcoreai.com
HOST=arena.mcoreai.com
SVC=http://frontend:80
ENVF=/srv/mcore/mcore-ai-arena/.env

TOK=$(grep -m1 -E '^(CF_API_TOKEN|CLOUDFLARE_API_TOKEN)=' "$ENVF" 2>/dev/null | cut -d= -f2- | tr -d '\r')
TOK="${TOK%\"}"; TOK="${TOK#\"}"; TOK="${TOK%\'}"; TOK="${TOK#\'}"

TOK="$TOK" ACCT="$ACCT" TUN="$TUN" ZONE="$ZONE" HOST="$HOST" SVC="$SVC" python3 - <<'PY'
import json, os, sys, urllib.error, urllib.request
tok, acct, tun = os.environ["TOK"], os.environ["ACCT"], os.environ["TUN"]
zone_name, host, svc = os.environ["ZONE"], os.environ["HOST"], os.environ["SVC"]
target = f"{tun}.cfargotunnel.com"

def cf(m, p, b=None):
    req = urllib.request.Request(f"https://api.cloudflare.com/client/v4{p}",
        json.dumps(b).encode() if b else None,
        {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}, method=m)
    try:
        with urllib.request.urlopen(req, timeout=25) as r: d = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"[CF ERROR] {m} {p} -> HTTP {e.code}: {e.read().decode(errors='replace')[:300]}")
    if not d.get("success"): sys.exit(f"[CF ERROR] {m} {p} -> {json.dumps(d.get('errors'))}")
    return d["result"]

zs = cf("GET", f"/zones?name={zone_name}")
if not zs: sys.exit(f"[FAIL] zone {zone_name} not in this account")
z = zs[0]; zid = z["id"]
print(f"[ZONE] {z['name']} status={z['status']} ns={','.join(z.get('name_servers') or [])}")

recs = [r for r in cf("GET", f"/zones/{zid}/dns_records?per_page=200") if r["name"] == host]
for r in recs:
    if r["type"] != "CNAME" or r["content"] != target:
        cf("DELETE", f"/zones/{zid}/dns_records/{r['id']}")
        print(f"[DELETED] conflicting {r['type']} {r['name']} -> {r['content']}")

body = {"type": "CNAME", "name": host, "content": target, "ttl": 1, "proxied": True}
cname = [r for r in recs if r["type"] == "CNAME" and r["content"] == target]
if cname:
    cf("PUT", f"/zones/{zid}/dns_records/{cname[0]['id']}", body); print(f"[DNS UPDATED] {host} -> {target}")
else:
    cf("POST", f"/zones/{zid}/dns_records", body); print(f"[DNS CREATED] {host} -> {target}")

cf("PUT", f"/accounts/{acct}/cfd_tunnel/{tun}/configurations",
   {"config": {"ingress": [{"hostname": host, "service": svc, "originRequest": {}},
                           {"service": "http_status:404"}]}})
print(f"[INGRESS] {host} -> {svc}")

t = cf("GET", f"/accounts/{acct}/cfd_tunnel/{tun}")
print(f"[TUNNEL] {t['name']} status={t['status']} connectors={len(t.get('connections') or [])}")
PY

docker rm -f mcore-quick-tunnel >/dev/null 2>&1 || true
echo "[CLEANUP] quick tunnel removed"

for i in $(seq 1 12); do
  code=$(curl -sS -o /dev/null -w '%{http_code}' -m 10 "https://$HOST/api/health" 2>/dev/null || echo 000)
  echo "  attempt $i -> HTTP $code"
  [[ "$code" == "200" ]] && { echo "[LIVE] https://$HOST"; exit 0; }
  sleep 5
done
echo "[FAIL] not 200 after 60s - check: docker logs mcore-ai-arena-cloudflared-1 --tail=50"
exit 1
