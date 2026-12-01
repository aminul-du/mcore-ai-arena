#!/usr/bin/env bash
set -euo pipefail

ENV_FILE="${HOME}/.config/mcore-cf-access/service-token.env"
if [[ ! -f "${ENV_FILE}" ]]; then
  echo "Missing ${ENV_FILE}" >&2
  exit 1
fi

set -a
# shellcheck disable=SC1090
source "${ENV_FILE}"
set +a

exec npx -y mcp-remote "https://mcp.mcoreai.com/mcp" \
  --header "CF-Access-Client-Id:${CF_ACCESS_CLIENT_ID}" \
  --header "CF-Access-Client-Secret:${CF_ACCESS_CLIENT_SECRET}"
