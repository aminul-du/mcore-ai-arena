#!/usr/bin/env bash
set -euo pipefail

# MCore Portable Microservice & MicroVM Bootstrap (UID:1003 Isolated Execution)
APP_USER="${MCORE_USER:-mcore-ai-arena}"
APP_UID="${MCORE_UID:-1003}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "[MCore] Bootstrapping isolated runtime ($APP_USER / UID:$APP_UID) in $ROOT_DIR"

if ! id -u "$APP_USER" >/dev/null 2>&1; then
  useradd -m -u "$APP_UID" -s /bin/bash "$APP_USER"
fi
usermod -aG docker "$APP_USER" 2>/dev/null || true

if [ ! -f "$ROOT_DIR/.env" ] && [ -f "$ROOT_DIR/.env.example" ]; then
  cp "$ROOT_DIR/.env.example" "$ROOT_DIR/.env"
  chmod 600 "$ROOT_DIR/.env"
  echo "[MCore] Created .env from .env.example — fill in secrets before production traffic."
fi

chown -R "$APP_USER:$APP_USER" "$ROOT_DIR"

COMPOSE_ARGS=(-f "$ROOT_DIR/docker-compose.prod.yml")
[ -f "$ROOT_DIR/docker-compose.override.yml" ] && COMPOSE_ARGS+=(-f "$ROOT_DIR/docker-compose.override.yml")

if command -v docker >/dev/null 2>&1 && [ -f "$ROOT_DIR/docker-compose.prod.yml" ]; then
  docker compose "${COMPOSE_ARGS[@]}" up -d --build
  echo "[MCore] Microservice containers started."
fi
