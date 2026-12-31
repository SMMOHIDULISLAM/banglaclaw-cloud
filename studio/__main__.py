"""Single-user loopback app. Launch with python -m studio."""
import argparse
import io
import json
import secrets
import webbrowser
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from executors.agent_factory import catalog, examples, execute, factory, validate

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = examples()
CATALOG = {key: dict(item, example=EXAMPLES.get(key, {})) for key, item in catalog().items()}


def bundle(agent=None):
    """Package from an explicit allowlist, never from the operator's working files."""
    if agent is not None:
        agent = validate(agent)
    files = ["studio/__init__.py", "studio/__main__.py", "studio/index.html",
             "studio/app.js", "studio/style.css", "studio/examples.json",
             "adapters/external_catalog.py", "adapters/defensive_security.py",
             "adapters/photocraft.py", "executors/agent_factory.py", "executors/local.py", "executors/pilot.py",
             "docs/agent-studio.md", "third-party/photocraft/LICENSE-MIT",
             "third-party/mineru/LICENSE.md", "third-party/mineru/LICENSE-APACHE-2.0"]
    if agent is None or any(s.startswith("external-catalog-") for s in agent["skills"]):
        for provider in ("firecrawl", "hermes"):
            files.extend(f"third-party/{provider}-catalog/{f}" for f in ("manifest.json", "LICENSE"))
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as z:
        for path in files:
            z.write(ROOT / path, path)
        for folder in ("adapters", "executors"):
            z.writestr(folder + "/__init__.py", "")
        if agent is not None:
            z.writestr("agent.json", json.dumps(agent, ensure_ascii=False, indent=2))
        z.writestr("Start.cmd", '@echo off\r\ncd /d "%~dp0"\r\nwhere py >nul 2>&1 && (py -3 -m studio) || (python -m studio)\r\npause\r\n')
        z.writestr("START HERE.txt", "Extract the entire ZIP first. Python 3.10+ required.\nWindows: double-click Start.cmd. Other systems: python3 -m studio\nSee docs/agent-studio.md. Stop the server with Ctrl+C.\n")
    return data.getvalue()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, value, mime="application/json", status=200):
        data = value if isinstance(value, bytes) else json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'none'")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def local(self):
        return self.headers.get("Host") == self.server.address

    def do_GET(self):
        if not self.local():
            return self.reply({}, status=403)
        if self.path == "/catalog":
            profile = self.server.profile
            names = profile["skills"] if profile else list(CATALOG)
            return self.reply({"profile": profile, "skills": [CATALOG[n] for n in names],
                               "token": self.server.token})
        assets = {"/": ("index.html", "text/html; charset=utf-8"),
                  "/app.js": ("app.js", "text/javascript; charset=utf-8"),
                  "/style.css": ("style.css", "text/css")}
        if self.path not in assets:
            return self.reply({}, status=404)
        filename, mime = assets[self.path]
        self.reply((ROOT / "studio" / filename).read_bytes(), mime)

    def do_POST(self):
        if (not self.local() or self.headers.get("Origin") != "http://" + self.server.address
                or self.headers.get("X-Studio") != self.server.token):
            return self.reply({}, status=403)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 256000:
                raise ValueError()
            data = json.loads(self.rfile.read(length))
            profile = self.server.profile
            if self.path == "/create" and profile is None:
                return self.reply(factory("agent-create", data))
            agent = profile or validate(data["agent"])
            if self.path == "/test":
                return self.reply(factory("agent-test", {"agent": agent}))
            if self.path == "/run":
                return self.reply(execute(agent, data["skill"], data["payload"]))
            if self.path == "/export" and profile is None:
                return self.reply(bundle(agent), "application/zip")
            return self.reply({}, status=404)
        except (TypeError, KeyError, ValueError, ArithmeticError, RecursionError, OverflowError):
            self.reply({"error": "Check your selected skills, input fields or the agent profile."}, status=400)


def server(port=0):
    path = ROOT / "agent.json"
    profile = validate(json.loads(path.read_text(encoding="utf8"))) if path.exists() else None
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    httpd.address = "127.0.0.1:" + str(httpd.server_port)
    httpd.profile = profile
    httpd.token = secrets.token_urlsafe(32)
    return httpd


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    with server(args.port) as app:
        url = "http://" + app.address
        print(url, flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            app.serve_forever()
        except KeyboardInterrupt:
            pass
