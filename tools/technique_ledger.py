#!/usr/bin/env python3
"""tools/technique_ledger.py — Layer 13: TECHNIQUES (no ability is just a name).

Ledger: foundation/TECHNIQUES.md, '## Ledger':
  | Technique | Type | Origin | Label | Grade | Mastery | Current execution |
  | Requirements & cost | Growth path | Row |
  ROWS    every cell filled ('—' only in Row); Grade contains 'no canon grade stated', a
          canon grade word (Heaven/Earth/Mystic/Yellow with a rank, or
          low/middle/high-grade martial skill), or 'AU-defined:' with an O-row; Mastery uses
          a defined word; Row ids exist (K7, K9)
  SKILLS  every config skill has a ledger row (a named skill on the page is accounted for)
  CEILING no row's Growth path writes a ceiling for the OC ('cannot exceed', 'maximum is')
          unless labelled USER (E6: no ceiling he has not locked)

Usage: python3 tools/technique_ledger.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

MASTERY = ("not learned", "not yet entered", "entry", "small success", "great success", "perfection", "subtle mastery", "n/a")  # the canon's mastery stages in English (ch.158; rules 54, 55)
GRADE_RX = re.compile(r"no canon grade stated|AU-defined:\s*O\d{3}|\b(Heaven|Earth|Mystic|Yellow)[- ](grade|rank|tier)|\b(Heaven|Earth|Mystic|Yellow) (first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth) rank|\b(low|lower|middle|mid|upper|high|peak)[- ]grade\b", re.I)


def ledger():
    return C.table(C.read("foundation/TECHNIQUES.md"), "Ledger")


def run():
    rep = C.Report("technique_ledger (layer 13 · techniques)")
    rows = ledger()
    if rows is None:
        rep.bad("foundation/TECHNIQUES.md has no '## Ledger' table")
        return rep
    facts = C.fact_rows()
    names = set()
    for r in rows:
        if len(r) < 10:
            rep.bad(f"malformed row: {' | '.join(r)[:80]}")
            continue
        names.add(r[0].lower())
        for i, cell in enumerate(r[:9]):
            if not cell or cell in ("—", "-"):
                rep.bad(f"{r[0]}: empty cell {i + 1} (K7: classify every ability)")
        if not GRADE_RX.search(r[4]):
            rep.bad(f"{r[0]}: grade '{r[4]}' is not a canon grade, 'no canon grade stated' or 'AU-defined: O###' (K9)")
        if not r[5] or not any(r[5].lower().startswith(m) for m in MASTERY):
            rep.bad(f"{r[0]}: mastery '{r[5]}' is not one of {sorted(MASTERY)}")
        for rid in C.FACT_ID.findall(r[9]):
            if rid not in facts:
                rep.bad(f"{r[0]}: Row cites {rid}, which has no fact row")
        if re.search(r"cannot exceed|maximum is|can never surpass|hard cap", r[8], re.I) and "USER" not in r[3]:
            rep.bad(f"{r[0]}: growth path writes a ceiling no USER ruling locked (E6)")
        rep.ok(f"{r[0]}")
    for s in C.config().get("skills", []):
        if s["name"].lower() not in names:
            rep.bad(f"SKILLS config skill '{s['name']}' has no ledger row")
    return rep


if __name__ == "__main__":
    C.cli(run)
