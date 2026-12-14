# /// script
# requires-python = ">=3.10"
# dependencies = ["python-cowsay"]
# ///
"""Serve the mycowsay output: uv run cowsay_server.py --port 9000"""

import argparse
import os
import sys
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import StringIO
from pathlib import Path

sys.path.insert(0, os.environ.get("$RENKU_WORKING_DIR/work/tam-cowsay", str(Path(__file__).resolve().parent)))
from mycowsay import say_python  # noqa: E402 - needs the path above

_buf = StringIO()
with redirect_stdout(_buf):
    say_python()
BODY = _buf.getvalue().encode()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(BODY)))
        self.end_headers()
        self.wfile.write(BODY)

    def log_message(self, *args):
        pass

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-p", "--port", type=int, default=int(os.environ.get("PORT", "8080")))
    args = parser.parse_args()
    print(f"http://localhost:{args.port}", flush=True)
    HTTPServer(("0.0.0.0", args.port), Handler).serve_forever()