from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


class OpsHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        env_name = os.getenv("APP_ENV", "local")
        if self.path == "/health":
            self._send_json(200, {"status": "ok", "probe": "health", "env": env_name})
        elif self.path == "/ready":
            self._send_json(200, {"status": "ready", "probe": "ready", "env": env_name})
        else:
            self._send_json(404, {"error": "not_found", "path": self.path})

    def log_message(self, format, *args):
        print(f"[app] {self.address_string()} - {format % args}")


def run(host: str = "0.0.0.0", port: int = 8080):
    server = HTTPServer((host, port), OpsHandler)
    print(f"Starting server on {host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    run()