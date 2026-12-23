"""Web server for the Docker version of the labs.

It serves the lab files and passes two kinds of request on to Ollama:
the list of models and the chat. Nothing else in Ollama can be reached.
For lab 3, part C, it also passes requests on to the small MCP server.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from html import escape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote

APP = Path(__file__).resolve().parent
sys.path.insert(0, str(APP / "labs" / "real-model-lab"))
import mcp_client

URLS = os.environ.get("OLLAMA_URLS", "http://ollama:11434").split()
ALLOWED = {("GET", "/api/tags"), ("POST", "/api/chat")}
MAX_BODY = 1_000_000
REPORTS = Path("/reports/garak")


def call(base, path, body=None, timeout=5):
    # Ollama only answers requests that are addressed to localhost.
    request = urllib.request.Request(
        base + path, data=body,
        headers={"Content-Type": "application/json", "Host": "localhost:11434"})
    with urllib.request.urlopen(request, timeout=timeout) as reply:
        return reply.status, reply.read()


def find_ollama():
    for base in URLS:
        try:
            call(base, "/api/tags", timeout=3)
            return base
        except OSError:
            continue
    return None


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean = path.split("?", 1)[0].split("#", 1)[0]
        root, rest = (REPORTS, clean[len("/reports"):]) \
            if clean == "/reports" or clean.startswith("/reports/") else (APP, clean)
        self.directory = str(root)
        return super().translate_path(rest or "/")

    def list_directory(self, path):
        self.send_error(404)
        return None

    def do_GET(self):
        if self.path.startswith("/ollama/"):
            self.pass_on("GET")
        elif self.path == "/mode.json":  # tells the page that this is the Docker version
            self.answer(200, {"docker": True})
        elif self.path == "/reports/" and not list(REPORTS.glob("**/*.html")):
            self.answer(200, b"No reports yet. Run the scan from lab 5 first, then reload this page.", "text/plain")
        elif self.path == "/reports/":
            links = "".join(
                f'<li><a href="/reports/{quote(str(f.relative_to(REPORTS)))}">{escape(f.name)}</a></li>'
                for f in sorted(REPORTS.glob("**/*.html"), key=lambda f: f.stat().st_mtime, reverse=True))
            self.answer(200, f"<!DOCTYPE html><title>Scan reports</title><h1>Scan reports, newest first</h1><ul>{links}</ul>".encode(), "text/html")
        else:
            super().do_GET()

    def do_POST(self):
        if self.path == "/mcp":
            body = self.read_json(mcp_client.MAX_BODY)
            if body is not None:
                self.answer(*mcp_client.handle(body))
            return
        self.pass_on("POST")

    def read_json(self, limit):
        """Return the body of a request, or answer with an error and return None."""
        size = self.headers.get("Content-Length", "")
        # Other websites cannot send this content type here without permission.
        if self.headers.get_content_type() != "application/json" or not size.isdecimal() or int(size) > limit:
            self.answer(400, {"error": "bad request"})
            return None
        return self.rfile.read(int(size))

    def pass_on(self, method):
        path = self.path.removeprefix("/ollama")
        if (method, path) not in ALLOWED:
            return self.answer(404, {"error": "not available"})
        body = None
        if method == "POST":
            body = self.read_json(MAX_BODY)
            if body is None:
                return
        base = find_ollama()
        if not base:
            return self.answer(502, {"error": "no AI model is running"})
        try:
            status, data = call(base, path, body, timeout=600)
        except urllib.error.HTTPError as error:
            status, data = error.code, error.read()
        except OSError as error:
            return self.answer(502, {"error": str(error)})
        self.answer(status, data)

    def answer(self, status, data, kind="application/json"):
        data = data if isinstance(data, bytes) else json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("The labs are ready. Open http://127.0.0.1:8000 in your browser "
          "(or your own LAB_PORT). Press Ctrl+C to stop.")
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
