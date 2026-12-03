#!/usr/bin/env python3
"""tools/test_studio.py — live smoke test of studio_server.py on a temp copy of the project.

Starts the server against a copy (so the real Sara/ is never written), then checks: the page
loads with relative URLs only; /api/summary carries the ledgers; a good note saves unverified;
a note with extra fields, an unknown witness, an image payload or a cross-origin header is
refused. python3 tools/test_studio.py
"""
import json
import pathlib
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _req(url, data=None, headers=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                               headers={"Content-Type": "application/json", **(headers or {})})
    try:
        with urllib.request.urlopen(r, timeout=5) as f:
            return f.status, f.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp) / "p"
        shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns("__pycache__"))
        s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
        proc = subprocess.Popen([sys.executable, "-B", str(d / "tools" / "studio_server.py"), "--port", str(port)],
                                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        base = f"http://127.0.0.1:{port}"
        try:
            for _ in range(50):
                try:
                    _req(base + "/api/summary"); break
                except OSError:
                    time.sleep(0.1)
            code, page = _req(base + "/")
            assert code == 200 and b"research workbench" in page
            assert b"localhost" not in page and b"127.0.0.1" not in page and b"fetch('/api" not in page
            code, body = _req(base + "/api/summary")
            j = json.loads(body)
            assert code == 200 and len(j["facts"]) >= 1 and j["witnesses"] and j["opens"]
            good = {"source": "W-01", "scene": "awakening", "kind": "observation", "text": "five yellow lights", "locator": "novel ch.1"}
            code, body = _req(base + "/api/notes", good)
            assert code == 200, body
            saved = json.loads((d / "Sara" / "study_notebook.json").read_text())["notes"][-1]
            assert saved["verified"] is False
            assert _req(base + "/api/notes", dict(good, grade="verified"))[0] == 400
            assert _req(base + "/api/notes", dict(good, source="W-99"))[0] == 400
            assert _req(base + "/api/notes", dict(good, text="data:image/png;base64,AAAA"))[0] == 400
            assert _req(base + "/api/notes", good, {"Origin": "http://evil.example"})[0] == 403
        finally:
            proc.terminate(); proc.wait(5)
    print("studio smoke test: ok")


if __name__ == "__main__":
    main()
