#!/usr/bin/env python3
import json
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock
from urllib.parse import parse_qs, urlsplit

from common import project_root, read_json, vp_dir, write_json

MAX_BODY = 4096
LOCK = Lock()


def element_at(elements, x, y):
    hits = [e for e in elements if e["x"] <= x <= e["x"] + e["w"] and e["y"] <= y <= e["y"] + e["h"]]
    return min(reversed(hits), key=lambda e: e["w"] * e["h"], default=None)


def add_note(vp, body):
    testcase, comment = body["testcase"], str(body["comment"]).strip()[:1000]
    x, y = float(body["x"]), float(body["y"])
    run = read_json(vp / "latest.json", {}).get("run")
    ids = {c["id"] for c in read_json(vp / "testcases.json", {}).get("testcases", [])}
    if testcase not in ids or not comment or not run:
        raise ValueError("incomplete note")
    shot = read_json(vp / "runs" / run / f"{testcase}.json", {})
    element = element_at(shot.get("elements", []), x, y) or {}
    with LOCK:
        notes = read_json(vp / "notes.json", [])
        notes.append({"id": f"N-{len(notes) + 1:03d}", "testcase": testcase, "page": shot.get("page", ""),
                      "selector": element.get("selector", ""), "element_text": element.get("text", ""),
                      "x": round(x), "y": round(y), "comment": comment, "status": "new"})
        write_json(vp / "notes.json", notes)


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body=b"", content_type="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def allowed_source(self):
        host = f"127.0.0.1:{self.server.server_port}"
        origin = self.headers.get("Origin")
        return self.headers.get("Host") == host and origin in (None, f"http://{host}")

    def valid(self, given):
        return secrets.compare_digest((given or "").encode(), self.server.token.encode())

    def do_GET(self):
        url = urlsplit(self.path)
        given = parse_qs(url.query).get("token", [""])[0]
        if not self.allowed_source() or url.path != "/" or not self.valid(given):
            return self.reply(403)
        report = self.server.vp / "report.html"
        if not report.exists():
            return self.reply(404, b"No report yet. Run the tests first.")
        self.reply(200, report.read_bytes(), "text/html; charset=utf-8")

    def trusted_post(self):
        return (self.allowed_source() and self.headers.get("Origin")
                and self.valid(self.headers.get("X-Token")))

    def do_POST(self):
        if not self.trusted_post():
            return self.reply(403)
        if self.path != "/notes":
            return self.reply(404)
        try:
            length = int(self.headers.get("Content-Length", ""))
            if not 0 < length <= MAX_BODY:
                return self.reply(413)
            add_note(self.server.vp, json.loads(self.rfile.read(length)))
        except (ValueError, KeyError, TypeError):
            return self.reply(400)
        self.reply(201)

    def log_message(self, *args):
        pass


def make_server(vp, token, port=0):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.vp, server.token = vp, token
    return server


if __name__ == "__main__":
    token = secrets.token_urlsafe(24)
    server = make_server(vp_dir(project_root()), token)
    print(f"Open: http://127.0.0.1:{server.server_port}/?token={token}", flush=True)
    server.serve_forever()
