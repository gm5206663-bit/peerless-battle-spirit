#!/usr/bin/env python3
"""tools/sync_audit.py — Layer 3: SYNC (an appended row is not an update).

  * every doc in config "sync_docs" carries <!-- SYNC: Chapter NN --> and its highest
    marker is >= the newest drafted chapter (a stale core under fresh tails fails — G2)
  * STATUS.md's chapter ledger names every chapter file
  * STATUS.md '## Current state' carries every derived state value exactly (two copies agree — G1)
  * HISTORY.md mentions the newest drafted chapter (G3)

Usage: python3 tools/sync_audit.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import state  # noqa: E402


def run():
    rep = C.Report("sync_audit (layer 3 · sync)")
    drafted = C.chapters(include_skeletons=False)
    newest = max((c.num for c in drafted), default=0)
    for doc in C.config().get("sync_docs", []):
        text = C.read(doc)
        if not text:
            rep.bad(f"sync doc {doc} missing")
            continue
        marks = [int(x) for x in re.findall(r"<!--\s*SYNC:\s*Chapter\s+(\d+)\s*-->", text)]
        if not marks:
            rep.bad(f"{doc} has no <!-- SYNC: Chapter NN --> marker")
        elif max(marks) < newest:
            rep.bad(f"{doc} synced to Chapter {max(marks):02d}; newest drafted is {newest:02d} (G2)")
        else:
            rep.ok(f"{doc} synced (Chapter {max(marks):02d})")
    status = C.read("STATUS.md")
    for ch in C.chapters():
        if ch.name not in status:
            rep.bad(f"STATUS.md chapter ledger does not list {ch.name}")
    m = re.search(r"(?ms)^## Current state\s*$(.*?)(?=^## |\Z)", status)
    block = m.group(1) if m else ""
    if not m:
        rep.bad("STATUS.md has no '## Current state' section")
    for k, v in state.current().items():
        if f"{k}: {v}" not in block:
            rep.bad(f"STATUS.md Current state disagrees with the footers on '{k}' (derived: {v})")
    if newest and f"Chapter {newest:02d}" not in C.read("HISTORY.md"):
        rep.bad(f"HISTORY.md does not mention Chapter {newest:02d}")
    return rep


if __name__ == "__main__":
    C.cli(run)
