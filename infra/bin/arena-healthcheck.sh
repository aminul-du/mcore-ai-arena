#!/usr/bin/env bash
set -u

QUIET=0
[[ "${1:-}" == "--quiet" ]] && QUIET=1

PY_BIN="/home/mcoreai/mcore-isolated/venv/bin/python"
TOKEN_ENV="${HOME}/.config/mcore-cf-access/service-token.env"
TS="$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
PASS=0
FAIL=0

log_pass() {
  ((PASS++))
  [[ "${QUIET}" -eq 0 ]] && echo "[${TS}] [PASS] $1"
}

log_fail() {
  ((FAIL++))
  echo "[${TS}] [FAIL] $1" >&2
}

# 1. Local origin ports (127.0.0.1)
for spec in "18088:Arena" "18089:MCP" "18090:Pulse"; do
  PORT="${spec%%:*}"
  NAME="${spec##*:}"
  if "${PY_BIN}" -c "import socket; s=socket.create_connection(('127.0.0.1',${PORT}),1.5); s.close()" 2>/dev/null; then
    log_pass "Local port 127.0.0.1:${PORT} (${NAME}) OPEN"
  else
    log_fail "Local port 127.0.0.1:${PORT} (${NAME}) CLOSED"
  fi
done

# 2. Cloudflare QUIC Tunnel user service
if systemctl --user is-active --quiet mcore-cf-tunnel.service 2>/dev/null; then
  log_pass "mcore-cf-tunnel.service active"
else
  log_fail "mcore-cf-tunnel.service inactive"
fi

# 3. Browser OTP apps: expect HTTP 302 redirect to *.cloudflareaccess.com
for host in arena.mcoreai.com pulse.mcoreai.com; do
  HEADERS=$(curl -sS -o /dev/null -D - --max-time 10 "https://${host}/" 2>/dev/null || true)
  CODE=$(awk '/^HTTP\// { c=$2 } END { print c+0 }' <<< "${HEADERS}")
  LOC=$(awk 'tolower($0) ~ /^location:/ { sub(/\r$/,"",$2); print $2; exit }' <<< "${HEADERS}")
  if [[ "${CODE}" == "302" && "${LOC}" == *cloudflareaccess.com* ]]; then
    log_pass "${host} OTP redirect HTTP=302 (${LOC})"
  else
    log_fail "${host} expected OTP HTTP=302 to cloudflareaccess.com, got HTTP=${CODE} loc=${LOC:-NONE}"
  fi
done

# 4. MCP Strict Service Auth: unauthenticated must be 401 or 403
UNAUTH_CODE=$(curl -sS -o /dev/null -w "%{http_code}" --max-time 10 "https://mcp.mcoreai.com/mcp" 2>/dev/null || echo "000")
if [[ "${UNAUTH_CODE}" == "401" || "${UNAUTH_CODE}" == "403" ]]; then
  log_pass "mcp.mcoreai.com/mcp unauthenticated blocked HTTP=${UNAUTH_CODE}"
else
  log_fail "mcp.mcoreai.com/mcp unauthenticated expected 401/403, got HTTP=${UNAUTH_CODE}"
fi

# 5. MCP Strict Service Auth: authenticated JSON-RPC initialize must return HTTP 200
if [[ -f "${TOKEN_ENV}" ]]; then
  set -a
  # shellcheck disable=SC1090
  source "${TOKEN_ENV}" 2>/dev/null || true
  set +a
fi

if [[ -n "${CF_ACCESS_CLIENT_ID:-}" && -n "${CF_ACCESS_CLIENT_SECRET:-}" ]]; then
  AUTH_CODE=$(curl -sS -o /dev/null -w "%{http_code}" --max-time 15 "https://mcp.mcoreai.com/mcp" \
    -H "Content-Type: application/json" \
    -H "Accept: application/json, text/event-stream" \
    -H "CF-Access-Client-Id: ${CF_ACCESS_CLIENT_ID}" \
    -H "CF-Access-Client-Secret: ${CF_ACCESS_CLIENT_SECRET}" \
    -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"mcore-healthcheck","version":"2.0.0"}}}' \
    2>/dev/null || echo "000")
  if [[ "${AUTH_CODE}" == "200" ]]; then
    log_pass "mcp.mcoreai.com/mcp Service Auth JSON-RPC HTTP=200"
  else
    log_fail "mcp.mcoreai.com/mcp Service Auth expected HTTP=200, got HTTP=${AUTH_CODE}"
  fi
else
  log_fail "Missing or empty CF_ACCESS_CLIENT_ID / CF_ACCESS_CLIENT_SECRET in ${TOKEN_ENV}"
fi

[[ "${QUIET}" -eq 0 ]] && echo "[${TS}] SUMMARY: PASS=${PASS} FAIL=${FAIL}"
[[ "${FAIL}" -eq 0 ]]
