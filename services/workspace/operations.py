import socket, time, shutil, subprocess
from datetime import datetime, timezone
def probe(port):
    start = time.monotonic()
    try:
        with socket.create_connection(("127.0.0.1",port),timeout=1):
            return {"port":port,"tcp_reachable":True,"tcp_connect_ms":round((time.monotonic()-start)*1000,2)}
    except OSError:
        return {"port":port,"tcp_reachable":False,"tcp_connect_ms":None}
def snapshot():
    ports = {"arena":18088,"mcp":18089,"pulse":18090,"preview":18188,"workspace":18191,"hybrid":18192}
    return {"timestamp":datetime.now(timezone.utc).isoformat(),"services":{name:probe(port) for name,port in ports.items()},"measurement":"TCP availability only"}
def providers():
    result = []
    for name,cmd in [("Gemini","gemini"),("Claude","claude"),("OpenCode","opencode"),("OpenAI","codex")]:
        path = shutil.which(cmd)
        result.append({"provider":name,"installed":bool(path),"authentication":"unverified","execution":"disabled","tokens":None})
    return result
