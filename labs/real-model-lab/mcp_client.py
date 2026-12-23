"""The MCP client for lab 3, part C. start.py and the Docker version use it.

It starts calendar_server.py, sends one MCP request and reads the answer.
"""
import json
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parent / "calendar_server.py"
VERSIONS = ("1.0", "1.1")
METHODS = ("tools/list", "tools/call")
MAX_BODY = 20_000


def ask(version, method, params):
    """Return both messages, exactly as they were sent and received."""
    message = {"jsonrpc": "2.0", "id": 1, "method": method, "params": {**params, "_meta": {
        "io.modelcontextprotocol/protocolVersion": "2026-07-28",
        "io.modelcontextprotocol/clientInfo": {"name": "nora", "version": "1.0"},
        "io.modelcontextprotocol/clientCapabilities": {},
    }}}
    done = subprocess.run([sys.executable, "-I", str(SERVER), version],
                          input=json.dumps(message).encode() + b"\n", capture_output=True, timeout=15)
    return {"sent": message, "received": json.loads(done.stdout)}


def handle(body):
    """Answer a request from the lab page. Returns (status, data)."""
    try:
        request = json.loads(body)
        version, method, params = request["version"], request["method"], request.get("params", {})
        if version not in VERSIONS or method not in METHODS or not isinstance(params, dict):
            raise ValueError
    except (ValueError, KeyError, TypeError):
        return 400, {"error": "bad request"}
    try:
        return 200, ask(version, method, params)
    except (OSError, ValueError, subprocess.SubprocessError):
        return 502, {"error": "the MCP server did not answer"}
