import os, sqlite3, uuid, time, shutil, json
from contextlib import contextmanager
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from secrets import compare_digest
from pathlib import Path
app = FastAPI(title="Arena Workspace Service", version="2.1.0")
dbpath = Path(os.environ["ARENA_DB"])
token = os.environ["ARENA_TOKEN"]
auth = HTTPBearer(auto_error=False)
def authorize(c: HTTPAuthorizationCredentials | None = Depends(auth)):
    if not c or not compare_digest(c.credentials, token):
        raise HTTPException(401, "Unauthorized")
@contextmanager
def db():
    conn = sqlite3.connect(dbpath, timeout=10)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()
with db() as c:
    c.execute("PRAGMA journal_mode=WAL")
    c.execute("CREATE TABLE IF NOT EXISTS workspace(id TEXT PRIMARY KEY, name TEXT, content TEXT, updated REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, kind TEXT, status TEXT, created REAL)")
class Workspace(BaseModel):
    name: str = Field(min_length=1, max_length=128)
    content: str = Field(max_length=1048576)
class Job(BaseModel):
    kind: str = Field(pattern="^(research|coding|monitoring|documentation)$")
@app.get("/health")
def health():
    with db() as c:
        c.execute("SELECT 1").fetchone()
    return {"status":"ok","mode":"isolated-development"}
@app.get("/workspaces", dependencies=[Depends(authorize)])
def workspaces():
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM workspace ORDER BY updated DESC LIMIT 100")]
@app.post("/workspaces", dependencies=[Depends(authorize)])
def save_workspace(w: Workspace):
    i = str(uuid.uuid4())
    with db() as c:
        c.execute("INSERT INTO workspace VALUES(?,?,?,?)", (i,w.name,w.content,time.time()))
    return {"id":i,"status":"saved"}
@app.post("/jobs", dependencies=[Depends(authorize)])
def queue_job(j: Job):
    i = str(uuid.uuid4())
    with db() as c:
        c.execute("INSERT INTO jobs VALUES(?,?,?,?)", (i,j.kind,"queued",time.time()))
    return {"id":i,"status":"queued","execution":"disabled"}
@app.get("/jobs", dependencies=[Depends(authorize)])
def jobs():
    with db() as c:
        return [dict(r) for r in c.execute("SELECT * FROM jobs ORDER BY created DESC LIMIT 100")]
@app.get("/providers", dependencies=[Depends(authorize)])
def providers():
    return [{"name":n,"cli_available":bool(shutil.which(cmd)),"authenticated":None,"execution":"disabled"} for n,cmd in [("Gemini","gemini"),("Claude","claude"),("OpenCode","opencode"),("OpenAI","codex")]]
@app.get("/ssh/status", dependencies=[Depends(authorize)])
def ssh_status():
    return {"client_available":bool(shutil.which("ssh")),"execution":"disabled","reason":"Target allowlist and authorization required"}

# ARENA_OPERATIONS_V21
import operations
@app.get("/operations", dependencies=[Depends(authorize)])
def operations_status():
    return operations.snapshot()
@app.get("/provider-readiness", dependencies=[Depends(authorize)])
def provider_readiness():
    return operations.providers()

# ENTERPRISE_FEATURES_V21
import enterprise
@app.get("/enterprise/providers", dependencies=[Depends(authorize)])
def enterprise_providers():
    return enterprise.inventory()
@app.post("/enterprise/prepare", dependencies=[Depends(authorize)])
def enterprise_prepare(req: enterprise.ProviderRequest):
    return enterprise.prepare(req)
@app.get("/enterprise/ssh", dependencies=[Depends(authorize)])
def enterprise_ssh():
    return enterprise.ssh_policy()
