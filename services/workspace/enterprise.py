import os, shutil, json
from pathlib import Path
from fastapi import HTTPException
from pydantic import BaseModel, Field
CLI_DIR = Path.home()/".local/state/arena-v21/native-cli/node_modules/.bin"
COMMANDS = {
    "gemini": ["gemini","--approval-mode","plan","--output-format","json","-p"],
    "claude": ["claude","--print","--output-format","json"],
    "opencode": ["opencode","run","--format","json"],
    "codex": ["codex","exec","--sandbox","read-only","--json"],
}
def executable(name):
    return shutil.which(name,path=str(CLI_DIR)+os.pathsep+os.environ.get("PATH",""))
def inventory():
    return [{"provider":name,"installed":bool(executable(name)),"authentication":"unverified","execution":"approval_required"} for name in COMMANDS]
class ProviderRequest(BaseModel):
    provider: str
    prompt: str = Field(min_length=1,max_length=16000)
def prepare(req):
    if req.provider not in COMMANDS:
        raise HTTPException(422,"Unknown provider")
    exe = executable(req.provider)
    if not exe:
        raise HTTPException(503,"Provider CLI unavailable")
    return {"provider":req.provider,"status":"prepared","execution":"approval_required","prompt_length":len(req.prompt),"argv_template":COMMANDS[req.provider],"usage":None}
def ssh_policy():
    return {"installed":bool(shutil.which("ssh")),"sftp_available":bool(shutil.which("sftp")),"host_key_verification":"required","target_allowlist":[],"execution":"blocked_until_target_authorized"}
