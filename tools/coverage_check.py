#!/usr/bin/env python3
"""tools/coverage_check.py — Layer 9: SOURCE COVERAGE (every beat is considered).

For each drafted chapter NN: canon/SCENE_COVERAGE_NNN.md with
'## Source inventory'   | Beat | Type | Source | Status | Notes |
   Type   retained · altered · deferred · shown-earlier
   Status read · pending read
'## Adaptation inventory' | Medium | Source | Status | Used for |
   needs a donghua row AND a novel row (PBS has two primary media; C18)
   Status viewed · read · not available

FAIL  drafted chapter with no coverage file
FAIL  a non-skeleton chapter whose coverage still has 'pending read' rows (C10)
FAIL  an 'altered' beat whose Notes cite no O### or D## (unpaid change, D3)
FAIL  a coverage row citing a C###/O### that does not exist
FAIL  a missing adaptation inventory, or one without both a donghua and a novel row
FAIL  SOURCES (rule 63, M-36): every chapter's inventory carries a donghua row AND a
      manhua row, each 'viewed' or 'read'; 'not available' is refused while
      canon/CANON_ACCESS.md lists a working route for that medium (message 46)
FAIL  ONPAGE: a 'retained' canon beat that the chapter does not put on the page: none of
      its C### rows is CLAIMed in the chapter, or its Notes say 'off the page'
      (M-17: the canon's own beats are lived in the chapter, not skipped)
WARN  deferred beats (brief.py lists them as owed)

Usage: python3 tools/coverage_check.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

TYPES = {"retained", "altered", "deferred", "shown-earlier"}


def inventory(n):
    return C.table(C.read(f"canon/SCENE_COVERAGE_{n:03d}.md"), "Source inventory")


def adaptations(n):
    return C.table(C.read(f"canon/SCENE_COVERAGE_{n:03d}.md"), "Adaptation inventory")


def run():
    rep = C.Report("coverage_check (layer 9 · coverage)")
    rows = C.fact_rows()
    for ch in C.chapters(include_skeletons=False):
        f = f"canon/SCENE_COVERAGE_{ch.num:03d}.md"
        inv = inventory(ch.num)
        if not C.read(f):
            rep.bad(f"{ch.name} has no {f}")
            continue
        if inv is None:
            rep.bad(f"{f} has no '## Source inventory' table")
            continue
        claimed = {cl["kv"].get("fact") for cl in ch.claims()}
        for r in inv:
            if len(r) < 5:
                rep.bad(f"{f} malformed row: {' | '.join(r)}")
                continue
            beat, typ, src, st, notes = r[:5]
            if typ not in TYPES:
                rep.bad(f"{f} beat '{beat}' has unknown type '{typ}'")
            if st == "pending read":
                rep.bad(f"{f} beat '{beat}' still 'pending read' (C10: read the source before drafting)")
            if typ == "altered" and not re.search(r"\b(O\d{3}|D\d{2})\b", notes):
                rep.bad(f"{f} altered beat '{beat}' cites no O###/D## (D3)")
            if typ == "retained":
                cids = set(re.findall(r"\bC\d{3}\b", notes))
                if "off the page" in notes.lower() or not (cids & claimed):
                    rep.bad(f"ONPAGE {f} retained beat '{beat}' is not on the page of {ch.name} (no CLAIM for {', '.join(sorted(cids)) or 'any C###'}; M-17)")
            if typ == "deferred":
                rep.warn(f"{f} beat '{beat}' deferred (owed)")
            for cid in C.FACT_ID.findall(" ".join(r)):
                if cid not in rows:
                    rep.bad(f"{f} cites {cid}, which has no row")
        ad = adaptations(ch.num)
        if not ad:
            rep.bad(f"{f} has no '## Adaptation inventory'")
        else:
            media = " ".join(r[0].lower() for r in ad)
            for need in ("donghua", "novel"):
                if need not in media:
                    rep.bad(f"{f} adaptation inventory has no {need} row (C18)")
            for need in ("donghua", "manhua"):
                mrows = [r for r in ad if need in r[0].lower()]
                if not mrows:
                    rep.bad(f"SOURCES {f} adaptation inventory has no {need} row (rule 63)")
                elif not any(len(r) >= 3 and r[2] in ("viewed", "read") for r in mrows):
                    rep.bad(f"SOURCES {f} {need} row is not viewed/read: a route exists (rule 63, M-36)")
            for r in ad:
                if len(r) >= 3 and r[2] not in ("viewed", "read", "not available"):
                    rep.bad(f"{f} adaptation row '{r[0]}' status '{r[2]}' is not viewed/read/not available")
        rep.ok(f"{ch.name} coverage read")
    return rep


if __name__ == "__main__":
    C.cli(run)
