"""Local development server for src/ that mirrors the production 404 rule.

Usage (from the repository root): python3 docs/evidence/scripts/serve.py [PORT]

Python's http.server does not read src/.htaccess, so a missing path returned the server's
own error page instead of 404.html (defect D-03). This server applies the same rule as
`ErrorDocument 404 /404.html`: unknown paths get src/404.html with status 404.
Local development only; production uses Apache on the hosting provider.
"""
import functools
import http.server
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "src"


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        page = ROOT / "404.html"
        if code == 404 and page.is_file():
            body = page.read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)
            return
        super().send_error(code, message, explain)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = functools.partial(Handler, directory=str(ROOT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Serving {ROOT} on 127.0.0.1:{port} (404 -> 404.html)")
        httpd.serve_forever()
