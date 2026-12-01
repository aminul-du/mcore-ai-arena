#!/usr/bin/env bash
set -euo pipefail
export HOME="/home/mcoreai"
PY_BIN="/home/mcoreai/mcore-isolated/venv/bin/python"
[[ -x "${PY_BIN}" ]] || PY_BIN="$(command -v python3)"
SNAP_FILE="${HOME}/logs/pulse-health-ingest.json"
TS="$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
"${PY_BIN}" - "${SNAP_FILE}" "${TS}" <<'PY'
import json, os, socket, sys, urllib.request
snap_path, ts = sys.argv[1], sys.argv[2]
with urllib.request.urlopen("http://127.0.0.1:18090/api/overview", timeout=5) as resp:
    code = resp.status
    data = json.loads(resp.read().decode("utf-8", "replace"))
out = {"timestamp": ts, "node": socket.gethostname(), "endpoint": "/api/overview", "http_status": code, "overview": data}
tmp = f"{snap_path}.tmp"
with open(tmp, "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2)
os.chmod(tmp, 0o600)
os.replace(tmp, snap_path)
print(f"[{ts}] [PASS] GET /api/overview -> HTTP {code}")
PY
