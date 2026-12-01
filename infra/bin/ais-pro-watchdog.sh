#!/usr/bin/env bash
set -u

export HOME="/home/mcoreai"
export XDG_RUNTIME_DIR="/run/user/$(id -u)"
export DBUS_SESSION_BUS_ADDRESS="unix:path=${XDG_RUNTIME_DIR}/bus"
PY_BIN="/home/mcoreai/mcore-isolated/venv/bin/python"
[[ -x "${PY_BIN}" ]] || PY_BIN="$(command -v python3)"

TOKEN_DIR="${HOME}/.config/mcore-cf-access"
TOKEN_ENV="${TOKEN_DIR}/service-token.env"
CF_API_ENV="${TOKEN_DIR}/cf-api.env"
OUT_JSON="${HOME}/logs/ais-pro-watchdog.json"
REPO_EVIDENCE="${HOME}/AIS-PRO/docs/evidence/watchdog-status.json"

for f in "${TOKEN_ENV}" "${CF_API_ENV}"; do
  if [[ -f "$f" ]]; then
    chmod 0600 "$f" 2>/dev/null || true
    set -a && source "$f" 2>/dev/null && set +a
  fi
done

# Auto-heal systemd services if stopped
for unit in mcore-cf-tunnel.service mcore-pulse-health-ingest.timer; do
  if systemctl --user cat "${unit}" >/dev/null 2>&1; then
    systemctl --user is-active --quiet "${unit}" || systemctl --user start "${unit}" || true
  fi
done
systemctl --user start mcore-pulse-health-ingest.service >/dev/null 2>&1 || true

TUNNEL_ACT="$(systemctl --user is-active mcore-cf-tunnel.service 2>/dev/null || echo inactive)"
PULSE_RES="$(systemctl --user show -p Result --value mcore-pulse-health-ingest.service 2>/dev/null || echo unknown)"
PULSE_DNS="$(dig +short pulse.mcoreai.com @1.1.1.1 2>/dev/null | head -n1)"
MCP_DNS="$(dig +short mcp.mcoreai.com @1.1.1.1 2>/dev/null | head -n1)"
GEMINI_OUT="$(gemini mcp list 2>&1 || true)"
GIT_BRANCH="$(git -C "${HOME}/AIS-PRO" rev-parse --abbrev-ref HEAD 2>/dev/null || echo unknown)"
GIT_HEAD="$(git -C "${HOME}/AIS-PRO" rev-parse --short HEAD 2>/dev/null || echo unknown)"

"${PY_BIN}" - "${OUT_JSON}" "${REPO_EVIDENCE}" "${TUNNEL_ACT}" "${PULSE_RES}" \
  "${PULSE_DNS:-NONE}" "${MCP_DNS:-NONE}" "${GEMINI_OUT}" "${GIT_BRANCH}" "${GIT_HEAD}" <<'PY'
import datetime, json, os, socket, sys, urllib.error, urllib.request

(out_path, repo_ev_path, tunnel_act, pulse_res,
 pulse_dns, mcp_dns, gem_out, git_branch, git_head) = sys.argv[1:10]

ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def check_local_pulse():
    try:
        with urllib.request.urlopen("http://127.0.0.1:18090/api/overview", timeout=5) as r:
            return f"HTTP {r.status}", r.status == 200
    except Exception as e:
        return f"ERR:{e}", False

def check_unauth(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "mcore-watchdog/1.0"}, method="GET")
        with urllib.request.urlopen(req, timeout=8) as r:
            return f"HTTP {r.status}", False
    except urllib.error.HTTPError as e:
        return f"HTTP {e.code}", e.code in (302, 401, 403)
    except Exception as e:
        return f"ERR:{e}", False

def check_mcp():
    cid = os.getenv("CF_ACCESS_CLIENT_ID", "").strip()
    csec = os.getenv("CF_ACCESS_CLIENT_SECRET", "").strip()
    if not cid or not csec or cid.startswith("<PASTE_") or csec.startswith("<PASTE_"):
        return "MISSING_SERVICE_TOKEN", False
    hdrs = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "CF-Access-Client-Id": cid,
        "CF-Access-Client-Secret": csec,
    }
    def rpc(method, params, rid, sid=None):
        h = dict(hdrs)
        if sid:
            h["mcp-session-id"] = sid
        req = urllib.request.Request(
            "https://mcp.mcoreai.com/mcp",
            data=json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}).encode(),
            headers=h,
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            nsid = r.headers.get("mcp-session-id") or sid
            raw = r.read().decode("utf-8", "replace")
            for line in raw.splitlines():
                if line.startswith("data: ") and line[6:].strip() != "[DONE]":
                    return json.loads(line[6:]), nsid
            return json.loads(raw), nsid
    try:
        _, sid = rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "watchdog", "version": "1.0"}}, 1)
        t_res, sid = rpc("tools/list", {}, 2, sid)
        tools = t_res.get("result", {}).get("tools", [])
        chosen = next((t for t in tools if any(k in t.get("name","").lower() for k in ("status","health","list","get","info","ping"))), tools[0])
        c_res, _ = rpc("tools/call", {"name": chosen["name"], "arguments": {}}, 3, sid)
        if "error" not in c_res and not c_res.get("result", {}).get("isError"):
            return f"HTTP 200 ({len(tools)} tools, called '{chosen['name']}')", True
        return f"RPC_ERR:{c_res}", False
    except Exception as e:
        return f"ERR:{e}", False

local_pulse_obs, local_pulse_ok = check_local_pulse()
unauth_pulse, _ = check_unauth("https://pulse.mcoreai.com/")
unauth_mcp, zt_ok = check_unauth("https://mcp.mcoreai.com/mcp")
mcp_obs, mcp_ok = check_mcp()
bus_ok = ("✓ mcore-bus" in gem_out)

layers = {
    "systemd": {
        "observed": f"tunnel={tunnel_act}, pulse_ingest={pulse_res}",
        "status": "GREEN" if (tunnel_act == "active" and pulse_res == "success") else "ALERT",
    },
    "pulse_api": {
        "observed": local_pulse_obs,
        "status": "GREEN" if local_pulse_ok else "ALERT",
    },
    "dns_tunnel": {
        "observed": f"pulse={pulse_dns}, mcp={mcp_dns}",
        "status": "GREEN" if (pulse_dns != "NONE" and mcp_dns != "NONE") else "ALERT",
    },
    "zero_trust_access": {
        "observed": f"pulse={unauth_pulse}, mcp={unauth_mcp}",
        "status": "GREEN" if zt_ok else "ALERT",
    },
    "live_mcp_call": {
        "observed": mcp_obs,
        "status": "GREEN" if mcp_ok else "ALERT",
    },
    "gemini_registry": {
        "observed": "mcore-bus Connected" if bus_ok else "mcore-bus Disconnected",
        "status": "GREEN" if bus_ok else "ALERT",
    },
    "git_sync": {
        "observed": f"branch={git_branch}, head={git_head}",
        "status": "GREEN" if git_head != "unknown" else "ALERT",
    },
}

all_green = all(v["status"] == "GREEN" for v in layers.values())
report = {
    "timestamp": ts,
    "node": socket.gethostname(),
    "overall_status": "GREEN" if all_green else "DEGRADED",
    "layers": layers,
}

for dest in (out_path, repo_ev_path):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = f"{dest}.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    os.chmod(tmp, 0o600)
    os.replace(tmp, dest)

if all_green:
    print(f"[{ts}] [PASS] All 7 AIS-PRO layers GREEN")
else:
    degraded = [k for k, v in layers.items() if v["status"] != "GREEN"]
    print(f"[{ts}] [WARN] Degraded layers: {', '.join(degraded)}")
PY
