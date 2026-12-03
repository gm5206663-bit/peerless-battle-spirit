#!/usr/bin/env python3
"""tools/file_inventory.py — measured inventory of every working file, and the diff since last time.

Learned from the Senior Brother studio. Presence is not correctness: a listed file is not a
read file and not an accurate one. Writes foundation/workspace_snapshot.json (path, bytes,
sha256, words) with --write; --diff compares the tree to the last snapshot so a new session
knows exactly which files changed before trusting an earlier review (G13).

Usage: python3 tools/file_inventory.py [--write] [--diff]
"""
import datetime
import hashlib
import json
import re
import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAP = ROOT / "foundation" / "workspace_snapshot.json"
SKIP = {".git", "__pycache__"}


def scan():
    out = {}
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_file() and not (set(rel.parts) & SKIP) and rel != SNAP.relative_to(ROOT) and rel.name != "MANIFEST.sha256":
            b = p.read_bytes()
            words = len(re.findall(r"\S+", b.decode("utf-8", "ignore"))) if p.suffix in (".md", ".txt") else None
            out[rel.as_posix()] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "words": words}
    return out


def main():
    now = scan()
    if "--diff" in sys.argv:
        old = json.loads(SNAP.read_text()).get("files", {}) if SNAP.exists() else {}
        for f in sorted(set(old) | set(now)):
            if f not in old:
                print("NEW    ", f)
            elif f not in now:
                print("GONE   ", f)
            elif old[f]["sha256"] != now[f]["sha256"]:
                print("CHANGED", f)
    if "--write" in sys.argv:
        SNAP.write_text(json.dumps({"owner": "foundation/workspace_snapshot.json — measured file inventory written by tools/file_inventory.py. Not a study-completion ledger.",
                                    "taken": datetime.date.today().isoformat(), "files": now}, indent=1) + "\n")
        print(f"snapshot: {len(now)} files")
    if len(sys.argv) == 1:
        for f, d in now.items():
            print(f"{d['bytes']:>8}  {f}")
        print(f"{len(now)} files")


if __name__ == "__main__":
    main()
