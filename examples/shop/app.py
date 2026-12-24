from http.server import BaseHTTPRequestHandler, HTTPServer

ITEMS = [("Coffee", 30000, 3), ("Tea", 60000, 1)]


def page(path):
    if path == "/cart":
        rows = "".join(f"<li>{name} x{qty} @ {price:,}</li>" for name, price, qty in ITEMS)
        total = sum(price for _, price, _ in ITEMS)
        return f"<h1>Cart</h1><ul>{rows}</ul><p>Total: <b id='total'>{total:,}</b></p>"
    return "<h1>Sample Shop</h1><a href='/cart'>Cart</a>"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page(self.path).encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
