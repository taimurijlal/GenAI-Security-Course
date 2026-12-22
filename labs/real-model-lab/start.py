"""Start the real model for part B of labs 1 to 3.

Run this in the main folder of the repo (on Windows, write python instead of python3):

      python3 labs/real-model-lab/start.py
      python3 labs/real-model-lab/start.py 8001     (if port 8000 is already in use)

The page is only available on this computer. Press Ctrl+C to stop.
"""
import json
import os
import sys
import urllib.request
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MODEL = "llama3.2"


def check_ollama():
    """Say what is missing, but start the page anyway: it can reconnect later."""
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3) as reply:
            names = [m["name"] for m in json.load(reply)["models"]]
    except (OSError, ValueError, KeyError):
        print("Ollama is not running. Open the Ollama app, then choose 'Try again' on the page.")
        return
    if any(n.startswith(MODEL) for n in names):
        print(f"Ollama is running and {MODEL} is installed.")
    else:
        print(f"The model is missing. Run this command, then reload the page:  ollama pull {MODEL}")


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass  # keep the terminal quiet


class Server(ThreadingHTTPServer):
    # On Windows, this setting would let two programs share one port by mistake.
    allow_reuse_address = os.name != "nt"


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = partial(Handler, directory=str(Path(__file__).resolve().parent))
    try:
        server = Server(("127.0.0.1", port), handler)
    except OSError:
        sys.exit(f"Port {port} is already in use. Start the lab again and add another number at the end, for example {port + 1}.")
    check_ollama()
    url = f"http://127.0.0.1:{port}/nora-live.html"
    print(f"Open {url}   (Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
