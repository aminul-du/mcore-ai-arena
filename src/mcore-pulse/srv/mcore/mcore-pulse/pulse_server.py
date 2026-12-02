#!/usr/bin/env python3
from __future__ import annotations
import asyncio, os, platform, socket, sys, time
from datetime import datetime, timezone
from pathlib import Path
import httpx
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

sys.path.insert(0, "/srv/mcore/shared")
from mcore_identity import ensure_identity

app = FastAPI(title="MCore Project Pulse", version="1.0.0")

PROJECTS = [
    {"name": "MCore AI Arena", "role": "Multi-Model Gateway & UI", "port": 18088, "domain": "arena.mcoreai.com", "stack": "Python 3.13 + React", "health": "http://127.0.0.1:18088/api/health"},
    {"name": "MCore FastMCP", "role": "Gemini 4 / Groq / CF Tools", "port": 18089, "domain": "mcp.mcoreai.com", "stack": "Python 3.13 FastMCP", "health": None},
    {"name": "MCore Project Pulse", "role": "Live Side-Panel Monitor", "port": 18090, "domain": "pulse.mcoreai.com", "stack": "Python 3.13 FastAPI", "health": None},
    {"name": "MCore Axum Bus", "role": "Core MCP Control Plane", "port": 8080, "domain": "bus.mcoremesh.com", "stack": "Rust Axum", "health": None},
    {"name": "MCore Quickview", "role": "Host Telemetry Engine", "port": 8787, "domain": "127.0.0.1 (Local)", "stack": "Rust Binary", "health": None},
    {"name": "MCore Academy / Web", "role": "EdTech & Portal Plane", "port": 3000, "domain": "mcoreacademy.com", "stack": "Next.js / Edge", "health": None},
]

def check_tcp(port: int) -> tuple[bool, int]:
    t0 = time.perf_counter()
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.35):
            return True, max(1, int((time.perf_counter() - t0) * 1000))
    except OSError:
        return False, 0

async def probe_project(client: httpx.AsyncClient, item: dict) -> dict:
    up, lat = check_tcp(item["port"])
    detail = "TCP Socket Ready" if up else "Standby / Stopped"
    if up and item.get("health"):
        try:
            r = await client.get(item["health"], timeout=0.8)
            if r.status_code == 200:
                j = r.json()
                detail = f"Sandbox: {j.get('gemini_sandbox', 'ok')} | Redis: {j.get('redis_cache', 'ok')}"
        except Exception:
            pass
    return {**item, "online": up, "latency_ms": lat, "detail": detail}

@app.get("/api/watchdog")
def _mcore_get_watchdog_status():
    import json as _json, pathlib as _pl
    _p = _pl.Path("/home/mcoreai/logs/ais-pro-watchdog.json")
    if not _p.exists():
        return {"overall_status": "PENDING", "detail": "watchdog report not yet generated"}
    return _json.loads(_p.read_text(encoding="utf-8"))

@app.get("/api/overview")
async def overview():
    ident = ensure_identity()
    cf_ready = bool(os.getenv("CLOUDFLARE_API_TOKEN") and not os.getenv("CLOUDFLARE_API_TOKEN", "").startswith("replace_"))
    tunnel_active = Path.home().joinpath(".cloudflared/mcore-ai-plane.yml").exists()
    async with httpx.AsyncClient() as client:
        rows = await asyncio.gather(*[probe_project(client, p) for p in PROJECTS])
    return {
        "utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "python_version": platform.python_version(),
        "identity": ident,
        "cloudflare_api": cf_ready,
        "cloudflare_tunnel": tunnel_active,
        "projects": rows,
    }

HTML_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>MCore Pulse // MCORE-FDR-AIS-001</title>
<style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{background:#0A1D3B;color:#F8FAFC;font-family:ui-sans-serif,system-ui,-apple-system,sans-serif;padding:12px;font-size:12.5px}
  .box{background:#07152B;border:1px solid #1E3A5F;border-radius:12px;padding:12px;box-shadow:0 10px 30px rgba(0,0,0,.45)}
  .hdr{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #1E3A5F;padding-bottom:8px;margin-bottom:10px;gap:8px;flex-wrap:wrap}
  .title{font-weight:800;font-size:14px;color:#D4AF37;letter-spacing:.6px}
  .sub{font-size:11px;color:#94A3B8;margin-top:2px}
  .badges{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px}
  .badge{padding:3px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#0F2952;border:1px solid #1E3A5F;color:#15D1FF}
  .badge.ok{border-color:#10B981;color:#34D399}
  .badge.warn{border-color:#F59E0B;color:#FBBF24}
  table{width:100%;border-collapse:collapse}
  th{text-align:left;font-size:10.5px;text-transform:uppercase;letter-spacing:.6px;color:#94A3B8;padding:6px;border-bottom:1px solid #1E3A5F}
  td{padding:7px 6px;border-bottom:1px solid rgba(30,58,95,.55);vertical-align:top}
  tr:last-child td{border-bottom:none}
  .pname{font-weight:700;color:#F8FAFC}
  .prole{font-size:11px;color:#94A3B8}
  .dom{color:#15D1FF;font-family:ui-monospace,monospace;font-size:11px}
  .pill{display:inline-block;padding:2px 7px;border-radius:999px;font-size:10.5px;font-weight:800}
  .on{background:rgba(16,185,129,.18);color:#34D399;border:1px solid #10B981}
  .off{background:rgba(233,30,99,.16);color:#FDA4AF;border:1px solid #E91E63}
  .btn{background:#0F2952;color:#D4AF37;border:1px solid #D4AF37;border-radius:6px;padding:4px 9px;font-size:11px;font-weight:700;cursor:pointer}
</style>
</head>
<body>
<div class="box">
  <div class="hdr">
    <div>
      <div class="title">MCORE PROJECT PULSE // SIDE MONITOR</div>
      <div class="sub" id="meta">Loading node attestation...</div>
    </div>
    <button class="btn" onclick="refresh()">Refresh</button>
  </div>
  <div class="badges" id="badges"></div>
  <table>
    <thead><tr><th>Project &amp; Stack</th><th>Port / Domain</th><th>Status</th></tr></thead>
    <tbody id="rows"></tbody>
  </table>
</div>
<script>
async function refresh(){
  const r = await fetch('/api/overview');
  const d = await r.json();
  document.getElementById('meta').textContent = `${d.identity.node_id} | ${d.identity.fingerprint} | ${d.utc}`;
  document.getElementById('badges').innerHTML = `
    <span class="badge ok">Python ${d.python_version}</span>
    <span class="badge ${d.cloudflare_api?'ok':'warn'}">CF API: ${d.cloudflare_api?'ACTIVE':'KEY NEEDED'}</span>
    <span class="badge ${d.cloudflare_tunnel?'ok':'warn'}">CF Tunnel: ${d.cloudflare_tunnel?'CONFIGURED':'PENDING'}</span>
    <span class="badge">TLS 1.3 + Ed25519</span>
  `;
  document.getElementById('rows').innerHTML = d.projects.map(p => `
    <tr>
      <td><div class="pname">${p.name}</div><div class="prole">${p.stack} · ${p.detail}</div></td>
      <td><div class="dom">:${p.port}</div><div class="dom">${p.domain}</div></td>
      <td><span class="pill ${p.online?'on':'off'}">${p.online ? 'LIVE '+p.latency_ms+'ms' : 'STANDBY'}</span></td>
    </tr>
  `).join('');
}
refresh();
setInterval(refresh, 4000);
</script>
</body>
</html>"""

@app.get("/", response_class=HTMLResponse)
async def index():
    return HTML_PAGE
