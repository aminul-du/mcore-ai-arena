#!/usr/bin/env python3
"""Explicit DEMO / DEVELOPMENT / PRODUCTION provider mode adapter (MCORE-D8)."""
import json
import os
import sys

VALID_MODES = {"DEMO", "DEVELOPMENT", "PRODUCTION"}


def get_mode() -> str:
    mode = os.environ.get("MCORE_PROVIDER_MODE", "DEMO").strip().upper()
    if mode not in VALID_MODES:
        raise ValueError(f"Unsupported MCORE_PROVIDER_MODE: {mode}")
    return mode


def format_response(payload: dict, mode: str | None = None) -> dict:
    active_mode = mode or get_mode()
    if active_mode == "DEMO":
        return {
            "mode": "DEMO",
            "simulated": True,
            "tag": "[SIMULATED-DEMO]",
            "payload": payload,
        }
    return {
        "mode": active_mode,
        "simulated": False,
        "tag": f"[{active_mode}]",
        "payload": payload,
    }


def main() -> int:
    demo_out = format_response({"status": "ok"}, mode="DEMO")
    prod_out = format_response({"status": "ok"}, mode="PRODUCTION")
    assert demo_out["simulated"] is True and demo_out["tag"].startswith("[SIMULATED-")
    assert prod_out["simulated"] is False and prod_out["tag"] == "[PRODUCTION]"
    print(json.dumps({"self_check": "PASS", "demo_tag": demo_out["tag"], "prod_tag": prod_out["tag"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
