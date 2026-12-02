import os, sys, tempfile, secrets, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT / "services/workspace"))
TMP = tempfile.TemporaryDirectory()
os.environ["ARENA_DB"] = str(Path(TMP.name) / "test.sqlite")
os.environ["ARENA_TOKEN"] = secrets.token_urlsafe(32)
from main import app
from fastapi.testclient import TestClient
class Integration(unittest.TestCase):
    def setUp(self):
        self.c = TestClient(app)
        self.h = {"Authorization":"Bearer "+os.environ["ARENA_TOKEN"]}
    def tearDown(self):
        self.c.close()
    def test_health(self):
        self.assertEqual(self.c.get("/health").status_code,200)
    def test_missing_auth(self):
        self.assertEqual(self.c.get("/workspaces").status_code,401)
    def test_invalid_auth(self):
        self.assertEqual(self.c.get("/workspaces",headers={"Authorization":"Bearer invalid"}).status_code,401)
    def test_workspace(self):
        r = self.c.post("/workspaces",headers=self.h,json={"name":"test","content":"Arena integration"})
        self.assertEqual(r.status_code,200)
        data = self.c.get("/workspaces",headers=self.h).json()
        self.assertTrue(any(x["id"]==r.json()["id"] for x in data))
    def test_job_storage(self):
        r = self.c.post("/jobs",headers=self.h,json={"kind":"monitoring"})
        self.assertEqual(r.status_code,200)
        self.assertTrue(any(x["id"]==r.json()["id"] for x in self.c.get("/jobs",headers=self.h).json()))
    def test_invalid_job(self):
        self.assertEqual(self.c.post("/jobs",headers=self.h,json={"kind":"unauthorized"}).status_code,422)
    def test_provider_readiness(self):
        self.assertEqual(self.c.get("/provider-readiness",headers=self.h).status_code,200)
    def test_operations_auth(self):
        self.assertEqual(self.c.get("/operations").status_code,401)
if __name__ == "__main__":
    unittest.main(verbosity=2)
