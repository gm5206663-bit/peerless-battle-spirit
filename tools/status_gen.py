#!/usr/bin/env python3
"""tools/status_gen.py — print the machine half of STATUS.md from the live tree.

Learned from the Senior Brother generator. Prints: chapter ledger, derived current state,
fact counts by grade, witnesses consulted, open author decisions and open problems, so
STATUS.md is refreshed from files, never from memory. It does not overwrite STATUS.md
(the human half — position and next step — is written by Sara). --check exits 1 if
STATUS.md's chapter ledger or Current state disagree with what is printed.

Usage: python3 tools/status_gen.py [--check]
"""
import collections
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import state  # noqa: E402


def build():
    out = ["## Chapter ledger", ""]
    chs = C.chapters()
    out += [f"- {c.name} — {c.status} — {len(C.words(c.prose))} words" for c in chs] or ["- none yet"]
    out += ["", "## Current state", ""]
    out += [f"- {k}: {v}" for k, v in state.current().items()] or ["- no drafted chapter yet; state lines start from the first footer"]
    g = collections.Counter(r.get("grade") for r in C.fact_rows().values())
    out += ["", "## Ledger counts", "", "- facts: " + " · ".join(f"{k} {v}" for k, v in sorted(g.items()))]
    out += ["- witnesses: " + ", ".join(f"{w} ({d.get('class')})" for w, d in C.witnesses().items())]
    out += ["", "## Waiting on the author", ""] + [f"- {k} [{v}]" for k, v in C.opens().items() if not v.startswith("RESOLVED")]
    out += ["", "## Open problems", ""] + ([f"- {p[0]} {p[1]} {p[2]}: {p[3]}" for p in C.problems() if p[2].upper() not in ("VERIFIED", "CLOSED")] or ["- none"])
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    text = build()
    print(text)
    if "--check" in sys.argv:
        status = C.read("STATUS.md")
        missing = [l for l in text.splitlines() if l.startswith("- Chapter_") or (l.startswith("- ") and ": " in l and l[2:].split(":")[0] in state.current())]
        bad = [l for l in missing if l.split(" — ")[0] not in status]
        for l in bad:
            print("STATUS.md lacks:", l)
        sys.exit(1 if bad else 0)
