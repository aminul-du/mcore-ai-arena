import json, sys, urllib.request
from pathlib import Path
themes = json.loads((Path(__file__).resolve().parents[1] / "ui-themes/themes.json").read_text())["themes"]
assert len(themes) == 7
if "--check-axum" in sys.argv:
    assert urllib.request.urlopen("http://127.0.0.1:18091/health", timeout=2).getcode() == 200
print(json.dumps({"themes": len(themes), "bridge": "ok"}))
