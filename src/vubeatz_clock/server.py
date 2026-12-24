"""Small standard-library HTTP server."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from .engine import ClockEngine

STATIC_DIR = Path(__file__).parent / "static"

def make_handler(engine: ClockEngine):
    class Handler(BaseHTTPRequestHandler):
        def _json(self, payload, status=200):
            body = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path = urlparse(self.path).path
            if path == "/api/status":
                engine.refresh_outputs()
                self._json(engine.status())
            elif path in ("/", "/index.html"):
                file_path = STATIC_DIR / "index.html"
                if not file_path.is_file():
                    self.send_error(404); return
                body = file_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else: self.send_error(404)

        def do_POST(self):
            path = urlparse(self.path).path
            try:
                length = int(self.headers.get("Content-Length", "0"))
                data = json.loads(self.rfile.read(length) or b"{}")
                if path == "/api/bpm": engine.set_bpm(data.get("bpm"))
                elif path == "/api/start": engine.start()
                elif path == "/api/stop": engine.stop()
                elif path == "/api/panic": engine.panic()
                elif path == "/api/refresh": engine.refresh_outputs()
                else: self.send_error(404); return
                self._json(engine.status())
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                self._json({"error": str(exc)}, 400)
            except Exception as exc:
                self._json({"error": str(exc)}, 500)

        def log_message(self, fmt, *args):
            print("[http] " + (fmt % args))
    return Handler

def serve(engine, host="0.0.0.0", port=8080):
    server = ThreadingHTTPServer((host, port), make_handler(engine))
    print(f"VUBEATZ CLOCK listening on http://{host}:{port}")
    try: server.serve_forever()
    finally:
        server.server_close()
        engine.close()
