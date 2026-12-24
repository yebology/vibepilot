from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer

NOTES = {1: ("ani", "Ani's secret: birthday gift"), 2: ("budi", "Budi's shopping list")}


class Handler(BaseHTTPRequestHandler):
    def send(self, code, body, cookie=None):
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(body.encode())

    def do_GET(self):
        morsel = SimpleCookie(self.headers.get("Cookie", "")).get("user")
        user = morsel.value if morsel else None
        if self.path.startswith("/login/") and self.path[7:] in ("ani", "budi"):
            return self.send(200, "<p>Signed in</p>", f"user={self.path[7:]}; HttpOnly; SameSite=Lax")
        if not user:
            return self.send(401, "<p>Please sign in</p>")
        number = self.path.rsplit("/", 1)[-1]
        note = NOTES.get(int(number)) if number.isdigit() else None
        if not note:
            return self.send(404, "<p>Not found</p>")
        return self.send(200, f"<p id='content'>{note[1]}</p>")


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8002), Handler).serve_forever()
