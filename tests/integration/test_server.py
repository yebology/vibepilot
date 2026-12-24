import http.client
import json
import threading

from helpers import Project, case
import common
import serve


class Server(Project):
    def setUp(self):
        super().setUp()
        common.write_json(self.vp / "testcases.json", {"testcases": [case()]})
        common.write_json(self.vp / "latest.json", {"run": "r1"})
        (self.vp / "runs" / "r1").mkdir(parents=True)
        common.write_json(self.vp / "runs" / "r1" / "TC-001.json", {"page": "/cart", "elements": [
            {"selector": "body > main", "text": "all", "x": 0, "y": 0, "w": 500, "h": 500},
            {"selector": "#total", "text": "120,000", "x": 10, "y": 10, "w": 80, "h": 20}]})
        self.server = serve.make_server(self.vp, "tok")
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.host = f"127.0.0.1:{self.server.server_port}"

    def post(self, body=None, **headers):
        conn = http.client.HTTPConnection(self.host, timeout=5)
        send = {"Origin": f"http://{self.host}", "X-Token": "tok", **headers}
        conn.request("POST", "/notes", body or json.dumps(
            {"testcase": "TC-001", "x": 20, "y": 15, "comment": "should be 150,000"}), send)
        status = conn.getresponse().status
        conn.close()
        return status

    def test_click_on_total_saves_its_selector(self):
        self.assertEqual(self.post(), 201)
        note = common.read_json(self.vp / "notes.json")[0]
        self.assertEqual((note["selector"], note["page"], note["status"]), ("#total", "/cart", "new"))

    def test_rejects_outsiders(self):
        self.assertEqual(self.post(Origin="http://evil.example"), 403)
        self.assertEqual(self.post(Host="evil.example"), 403)
        self.assertEqual(self.post(**{"X-Token": "no"}), 403)
        self.assertEqual(self.post("x" * 5000), 413)
        self.assertEqual(self.post("{}"), 400)
        self.assertFalse((self.vp / "notes.json").exists())
