#!/usr/bin/env python3
"""tools/publish_check.py — Layer 16: PUBLIC SAFETY (a mirror may become public).

The house rule: no credentials in story files, repositories, URLs or logs, and Sara's
workshop stays private. Whether this project goes public is OPEN-06; the check runs
anyway, so publishing is never a surprise.
  SECRETS  no tokens, API keys, private keys, or credentials inside URLs
  EMAILS   no e-mail addresses (personal contact details stay out of a public tree)
  PRIVATE  .gitignore exists and excludes Sara/; if a git index exists, nothing under Sara/ is tracked

Usage: python3 tools/publish_check.py [--quiet]
"""
import re
import subprocess
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

SECRET = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"), "GitHub token"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{40,}"), "GitHub fine-grained token"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS key"),
    (re.compile(r"sk-[A-Za-z0-9]{32,}"), "API secret key"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "Google API key"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"https?://[^/\s:@]+:[^/\s@]+@"), "credentials in a URL"),
]
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
SKIP = {".git", "Sara", "__pycache__"}


def public_files():
    root = C.root()
    for p in root.rglob("*"):
        if p.is_file() and not (set(p.relative_to(root).parts) & SKIP) and p.suffix in (".md", ".py", ".json", ".txt", ".html", ".sha256", ""):
            yield p


def run():
    rep = C.Report("publish_check (layer 16 · public safety)")
    root = C.root()
    n = 0
    for p in public_files():
        n += 1
        text = p.read_text(encoding="utf-8", errors="ignore")
        for rx, what in SECRET:
            if rx.search(text):
                rep.bad(f"SECRETS {p.relative_to(root)} contains a {what}")
        for m in EMAIL.finditer(text):
            if not m.group(0).endswith(("@example.com", "@users.noreply.github.com")):
                rep.bad(f"EMAILS {p.relative_to(root)} contains an e-mail address")
                break
    gi = root / ".gitignore"
    if not gi.exists() or not re.search(r"(?m)^/?Sara/?\s*$", gi.read_text()):
        rep.bad("PRIVATE .gitignore missing or does not exclude Sara/")
    if (root / ".git").is_dir():
        r = subprocess.run(["git", "-C", str(root), "ls-files", "Sara"], capture_output=True, text=True)
        if r.stdout.strip():
            rep.bad("PRIVATE files under Sara/ are tracked by git")
    rep.ok(f"{n} public files scanned")
    return rep


if __name__ == "__main__":
    C.cli(run)
