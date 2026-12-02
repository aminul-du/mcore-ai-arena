import os, sqlite3, time, json, sys
from urllib.request import urlopen, ProxyHandler, build_opener
DB = os.environ["ARENA_DB"]
def run_once():
    with sqlite3.connect(DB, timeout=15) as c:
        c.execute("CREATE TABLE IF NOT EXISTS job_results(id TEXT PRIMARY KEY, result TEXT, finished REAL)")
        c.execute("BEGIN IMMEDIATE")
        row = c.execute("SELECT id FROM jobs WHERE kind=? AND status=? ORDER BY created LIMIT 1", ("monitoring","queued")).fetchone()
        if not row:
            return False
        jid = row[0]
        try:
            opener = build_opener(ProxyHandler({}))
            with opener.open("http://127.0.0.1:18191/health", timeout=3) as r:
                result = json.loads(r.read(65536))
            status = "completed" if result.get("status") == "ok" else "failed"
        except Exception as e:
            result = {"error": type(e).__name__}
            status = "failed"
        c.execute("INSERT OR REPLACE INTO job_results VALUES(?,?,?)", (jid,json.dumps(result),time.time()))
        c.execute("UPDATE jobs SET status=? WHERE id=?", (status,jid))
        return True
if __name__ == "__main__":
    if "--once" in sys.argv:
        run_once()
    else:
        while True:
            run_once()
            time.sleep(2)
