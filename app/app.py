import os, socket
from http.server import BaseHTTPRequestHandler, HTTPServer

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/db":
            try:
                socket.create_connection((os.environ.get("DB_HOST", "database"), 5432), timeout=3).close()
                body, code = b"db reachable\n", 200
            except OSError:
                body, code = b"db unreachable\n", 503
        else:
            body, code = b"hello tp5\n", 200
        self.send_response(code)
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 8080), H).serve_forever()

