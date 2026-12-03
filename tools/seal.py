#!/usr/bin/env python3
"""tools/seal.py — regenerate MANIFEST.sha256 for the Peerless Battle Spirit project.

Walks the tree (excluding Sara/, .git, __pycache__ and the manifest itself) and writes one
sha256 per file. The seal is evidence of a state, not a verdict on it. With --verify it
checks the tree against the existing manifest instead of rewriting it.

Usage: python3 tools/seal.py [--verify]
"""
import hashlib
import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "Sara", "__pycache__"}
HEADER = "# MANIFEST.sha256 — Peerless Battle Spirit (PBS) project seal. Regenerate: python3 tools/seal.py\n"


def sha256_of(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def collect():
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if p.is_file() and not (set(rel.parts) & SKIP) and rel.name != "MANIFEST.sha256":
            yield rel.as_posix(), sha256_of(p)


def main():
    man = ROOT / "MANIFEST.sha256"
    if "--verify" in sys.argv:
        want = {}
        for line in man.read_text().splitlines():
            if line and not line.startswith("#"):
                h, f = line.split("  ", 1)
                want[f] = h
        have = dict(collect())
        bad = [f for f in set(want) | set(have) if want.get(f) != have.get(f)]
        for f in sorted(bad):
            print("CHANGED" if f in want and f in have else ("NEW" if f in have else "GONE"), f)
        print(f"{len(bad)} difference(s)")
        sys.exit(1 if bad else 0)
    rows = list(collect())
    man.write_text(HEADER + "".join(f"{h}  {f}\n" for f, h in rows))
    print(f"sealed {len(rows)} files")


if __name__ == "__main__":
    main()
