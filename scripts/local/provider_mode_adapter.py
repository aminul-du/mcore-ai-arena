import os
from typing import Dict, Any

SUPPORTED_MODES = {"DEMO", "DEVELOPMENT", "PRODUCTION"}
PROVIDERS = ("GEMINI_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GROQ_API_KEY")

def resolve_mode() -> str:
    mode = os.environ.get("ARENA_MODE", "DEMO").strip().upper()
    return mode if mode in SUPPORTED_MODES else "DEMO"

def provider_key_status() -> Dict[str, str]:
    return {k: ("CONFIGURED" if os.environ.get(k, "").strip() else "PENDING") for k in PROVIDERS}

def invoke_provider(provider: str, prompt: str) -> Dict[str, Any]:
    mode = resolve_mode()
    key_present = bool(os.environ.get(provider, "").strip())
    if mode == "DEMO" or not key_present:
        return {
            "simulated": True,
            "mode": mode,
            "provider": provider,
            "prompt_echo": prompt[:120],
            "output": f"[SIMULATED-{provider}-DEMO] Deterministic non-production response for: {prompt[:80]}",
        }
    return {
        "simulated": False,
        "mode": mode,
        "provider": provider,
        "status": "READY_WITH_AUTHORIZED_CREDENTIAL",
    }

if __name__ == "__main__":
    import json
    res = invoke_provider("GEMINI_API_KEY", "MCORE-D8 deterministic demo check")
    assert res["simulated"] is True
    assert "[SIMULATED-" in res["output"]
    print(json.dumps({"demo_check": "VERIFIED", "simulated": res["simulated"], "keys": provider_key_status()}))
