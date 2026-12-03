#!/usr/bin/env python3
"""tools/label_gate.py — Layer 11: LABELS (author's word · canon · working design never blur).

  ROWS     every O### has authority USER | WORKING | INFERENCE; USER rows cite USER-CONFIRMED
           or an OPEN-NN ruling; WORKING rows cite OPEN-NN and are never graded 'verified';
           canon rows (C###) carry no authority (K1, K2)
  TABLES   every table with a 'Label' column in foundation/OC.md, CAST.md, TECHNIQUES.md,
           KNOWLEDGE.md, RELATIONSHIPS.md uses only USER · CANON · WORKING · INFERENCE · OPEN
           (joined with '+'; '(approved)' allowed after USER)
  STAGING  a chapter citing a WORKING row names it on the card's STAGING line (K3)

Usage: python3 tools/label_gate.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

FILES = ["foundation/OC.md", "foundation/CAST.md", "foundation/TECHNIQUES.md",
         "foundation/KNOWLEDGE.md", "foundation/RELATIONSHIPS.md"]


def label_ok(cell):
    parts = [re.sub(r"\(.*?\)", "", p).strip().upper() for p in re.split(r"\+", cell)]
    return bool(parts) and all(p in C.LABELS for p in parts if p) and any(parts)


def tables(text):
    out, header = [], None
    for line in C.strip_comments(text).splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if "Label" in header and len(cells) == len(header):
            out.append(cells[header.index("Label")])
    return out


def run():
    rep = C.Report("label_gate (layer 11 · labels)")
    rows = C.fact_rows()
    working = set()
    for rid, r in rows.items():
        a = r.get("authority")
        if rid.startswith("O"):
            if a not in ("USER", "WORKING", "INFERENCE"):
                rep.bad(f"ROWS {rid} authority {a!r} is not USER/WORKING/INFERENCE (K1)")
            if a == "USER" and not re.search(r"USER-CONFIRMED|OPEN-\d{2}", str(r.get("ruling", ""))):
                rep.bad(f"ROWS {rid} is USER but cites no USER-CONFIRMED/OPEN-NN")
            if a == "WORKING":
                working.add(rid)
                if r.get("grade") == "verified":
                    rep.bad(f"ROWS {rid} is a WORKING design graded 'verified' (K2)")
                if not re.search(r"OPEN-\d{2}", str(r.get("ruling", ""))):
                    rep.bad(f"ROWS {rid} WORKING row cites no OPEN-NN")
        elif rid.startswith("C") and a:
            rep.bad(f"ROWS {rid} is canon but carries authority {a!r}")
    for f in FILES:
        for cell in tables(C.read(f)):
            if not label_ok(cell):
                rep.bad(f"TABLES {f}: label '{cell}' is not USER/CANON/WORKING/INFERENCE/OPEN")
        rep.ok(f"{f} labels read")
    for ch in C.chapters(include_skeletons=False):
        staging = ch.card.get("STAGING", "")
        for rid in sorted(ch.cited() & working):
            if rid not in staging:
                rep.bad(f"STAGING {ch.name} spends WORKING row {rid} without naming it on STAGING (K3)")
    return rep


if __name__ == "__main__":
    C.cli(run)
