import threading
import unittest
import urllib.request
import json
from server import run


class TestOpsServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = 18080
        cls.thread = threading.Thread(
            target=run, kwargs={"host": "127.0.0.1", "port": cls.port}, daemon=True
        )
        cls.thread.start()

    def test_health_endpoint(self):
        url = f"http://127.0.0.1:{self.port}/health"
        with urllib.request.urlopen(url, timeout=2) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "ok")

    def test_ready_endpoint(self):
        url = f"http://127.0.0.1:{self.port}/ready"
        with urllib.request.urlopen(url, timeout=2) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "ready")


if __name__ == "__main__":
    unittest.main()