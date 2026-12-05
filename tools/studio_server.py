#!/usr/bin/env python3
"""tools/studio_server.py — Sara's study studio: a text-only local API plus the research workbench.

Learned from the Senior Brother studio. Read-only views of the ledgers (witnesses, facts,
OPEN, PROBLEMS, chapters, episodes, visual registry) and ONE write endpoint: a small
annotation notebook saved privately to Sara/study_notebook.json. It cannot edit prose,
mark evidence verified, close problems or accept chapters. No media upload or download.

  python3 tools/studio_server.py [--port 8765]
Binds 0.0.0.0 so the Arena live preview can reach it; the page uses relative URLs only.
"""
import datetime
import json
from urllib.parse import urlsplit
import sys
import pathlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _common as C  # noqa: E402

NOTES = C.root() / "Sara" / "study_notebook.json"
FIELDS = {"source", "scene", "kind", "text", "locator"}
KINDS = {"observation", "inference", "question", "design"}


def summary():
    eps = json.loads(C.read("canon/episodes.json") or "{}")
    vis = json.loads(C.read("canon/visual_registry.json") or "{}")
    return {
        "witnesses": list(C.witnesses().values()),
        "facts": list(C.fact_rows().values()),
        "opens": [{"id": k, "state": v} for k, v in C.opens().items()],
        "problems": [{"id": p[0], "kind": p[1], "state": p[2], "problem": p[3]} for p in C.problems()],
        "chapters": [{"name": c.name, "status": c.status, "base": c.card.get("CANON BASE", ""), "words": len(C.words(c.prose))} for c in C.chapters()],
        "episodes": {"numbering": eps.get("numbering"), "count": len(eps.get("episodes", [])), "viewed": sum(1 for e in eps.get("episodes", []) if e.get("status") == "viewed")},
        "visual": vis.get("references", []),
    }


def load_notes():
    return json.loads(NOTES.read_text()) if NOTES.exists() else {"owner": "Sara/study_notebook.json — unverified study annotations from the studio. Never evidence by themselves.", "notes": []}


class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_HEAD(self):
        p = self.path.split("?")[0]
        known = p in ("/", "/index.html", "/api/summary", "/api/notes")
        self.send_response(200 if known else 404)
        self.send_header("Content-Type", ("text/html" if p in ("/", "/index.html") else "application/json") + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def _same_origin(self):
        """Writes only from the page itself. Behind the Arena preview proxy the Host header can be
        the internal address while Origin is https://{port}-{sandbox}.e2b.app, so accept the
        forwarded host and the preview host for this port as well."""
        origin = self.headers.get("Origin")
        if not origin:
            return True
        o = urlsplit(origin).netloc
        hosts = {self.headers.get("Host", ""), self.headers.get("X-Forwarded-Host", "")} - {""}
        port = str(self.server.server_address[1])
        return o in hosts or o.startswith(port + "-")

    def do_GET(self):
        p = self.path.split("?")[0]
        if p in ("/", "/index.html"):
            return self._send(200, (HERE / "research_workbench.html").read_bytes(), "text/html")
        if p == "/api/summary":
            return self._send(200, summary())
        if p == "/api/notes":
            return self._send(200, load_notes())
        self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path.split("?")[0] != "/api/notes":
            return self._send(404, {"error": "not found"})
        if not self._same_origin():
            return self._send(403, {"error": "cross-origin write refused"})
        n = int(self.headers.get("Content-Length", 0))
        if n > 4000:
            return self._send(413, {"error": "note too large; text only"})
        try:
            note = json.loads(self.rfile.read(n))
        except ValueError:
            return self._send(400, {"error": "not JSON"})
        if set(note) != FIELDS:
            return self._send(400, {"error": f"exactly these fields: {sorted(FIELDS)}"})
        if note["source"] not in C.witnesses():
            return self._send(400, {"error": "source must be a registered witness id"})
        if note["kind"] not in KINDS:
            return self._send(400, {"error": f"kind must be one of {sorted(KINDS)}"})
        if "base64," in note["text"] or len(note["text"]) > 2000:
            return self._send(400, {"error": "text only, under 2000 characters"})
        data = load_notes()
        note["saved"] = datetime.datetime.now().isoformat(timespec="seconds")
        note["verified"] = False
        data["notes"].append(note)
        NOTES.parent.mkdir(exist_ok=True)
        tmp = NOTES.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False))
        tmp.replace(NOTES)
        self._send(200, {"ok": True, "count": len(data["notes"])})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 8765
    print(f"studio on 0.0.0.0:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), H).serve_forever()
