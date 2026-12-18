"""Test harness for a browser-only PWA (lw-aiup).

Serves the app folder over a local HTTP server and points pytest-playwright at it, so tests can call
page.goto("/"). pytest-playwright gives every test a fresh browser context: empty localStorage, IndexedDB and
service worker registrations.

Setup (once per machine):
    python -m pip install -r tests/requirements-dev.txt
    python -m playwright install chromium

Run:
    python -m pytest                          # headless
    python -m pytest --headed --slowmo 300    # watch it

Every test carries its criterion ID, in the name or the docstring:

    def test_f02_3_restore_rejects_unknown_version(page):
        \"\"\"F02.3\"\"\"
        page.goto("/")
        ...
"""

import functools
import http.server
import os
import pathlib
import threading

import pytest

# Folder that contains index.html. Default: the project root (parent of tests/). Override with APP_DIR.
APP_DIR = pathlib.Path(os.environ.get("APP_DIR", pathlib.Path(__file__).resolve().parent.parent))


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def end_headers(self):
        # Never let the browser cache app files between test runs.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


@pytest.fixture(scope="session")
def base_url():
    """URL of the app, served from APP_DIR on a free local port."""
    handler = functools.partial(_QuietHandler, directory=str(APP_DIR))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()
