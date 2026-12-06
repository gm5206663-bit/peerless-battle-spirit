#!/usr/bin/env python3
"""tools/coherence_check.py — Layer 15: COHERENCE (the files work as one system).

Living docs only (root, foundation/, canon/, chapters/), not records: HISTORY.md, LESSONS.md,
OPEN.md, 00_*.md logs, dated audits (*_YYYY-MM-DD.md), Sara/.
  PATHS    every backticked project path exists (placeholders with <…>, NN, * and Sara/ skipped)
  STALE    a line naming a RESOLVED OPEN-NN does not call it awaiting/pending/blocking
  INDEX    foundation/FOUNDATION.md names every foundation file; CANON.md §9 names every
           canon/ file; README.md names every root file (check.py MAP)
  OPENS    every OPEN-NN cited anywhere exists in OPEN.md
  POWER    (rule 78, M-57; his message 88: "How can even this possible that' yan created High
           level technique but don't yet achieve saber intent") every chapter's footer State for
           the OC is checked against the canon power laws in canon/POWER_MODEL.md §6a, not only
           against its own row: POWER_LAWS below (if the State says X, it must also say Y)
  OCCARD   foundation/OC_HISTORY.md §0 completeness card: every row GREEN; and once any
           chapter is past skeleton the file must exist (M-11: never draft an OC who
           "just appears" — sixteen years, butterflies, relationships, reputation first)

Usage: python3 tools/coherence_check.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

# Canon power laws (canon/POWER_MODEL.md §6a, C139). Each: (name, if-regex, then-regex, why).
POWER_LAWS = [
    ("PL1 own skill", r"own saber martial skill, middle grade|of his own making", r"man and saber as one",
     "a middle-grade skill of his own making needs man and saber as one, first formed at least (C139, O099)"),
    ("PL2 high grade", r"Prairie Fire Saber at high grade|saber [^;]*high grade", r"man and saber as one at great success",
     "a saber skill raised to high grade by his own hand needs man and saber as one at great success (C139, O100)"),
    ("PL3 perfection", r"Prairie Fire Saber at perfection", r"man and saber as one at great success",
     "a saber skill at perfection by day 27 came with great success the same morning (O100)"),
    ("PL4 intent", r"man and saber as one at (great success|perfection)", r"saber intent",
     "great success of man and saber as one brings saber intent (novel ch.20, C139)"),
]
OC_STATE_KEYS = ("Qin Yan realm", "Qin Yan soul")

RECORD = re.compile(r"^(HISTORY|LESSONS|OPEN)\.md$|^00_|_\d{4}-\d{2}-\d{2}\.md$")


def living_docs():
    root = C.root()
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root)
        if rel.parts[0] in ("Sara", ".git") or RECORD.search(rel.name):
            continue
        yield rel.as_posix(), p.read_text(encoding="utf-8")


def run():
    rep = C.Report("coherence_check (layer 15 · coherence)")
    root = C.root()
    ops = C.opens()
    resolved = {k for k, v in ops.items() if v.startswith("RESOLVED")}
    for rel, text in living_docs():
        for path in re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|py|json|html|txt|sha256))`", text):
            if re.search(r"<|NN|\*|^Sara/", path):
                continue
            cands = [root / path, root / pathlib.Path(rel).parent / path]
            if not any(c.exists() for c in cands) and "/" in path:
                rep.bad(f"PATHS {rel} points at `{path}`, which does not exist")
        for line in text.splitlines():
            for o in re.findall(r"OPEN-\d{2}", line):
                if o not in ops:
                    rep.bad(f"OPENS {rel} cites {o}, which is not in OPEN.md")
                elif o in resolved and re.search(r"\b(awaiting|pending|blocks|blocking|unresolved)\b", line, re.I):
                    rep.bad(f"STALE {rel}: {o} is RESOLVED but the line calls it open: {line.strip()[:70]}")
    fnd = C.read("foundation/FOUNDATION.md")
    for p in sorted((root / "foundation").glob("*")):
        if p.name != "FOUNDATION.md" and p.name not in fnd:
            rep.bad(f"INDEX foundation/FOUNDATION.md does not name {p.name}")
    canon = C.read("CANON.md")
    for p in sorted((root / "canon").glob("*")):
        if p.name not in canon:
            rep.bad(f"INDEX CANON.md does not name canon/{p.name}")
    card_p = root / "foundation" / "OC_HISTORY.md"
    if card_p.exists():
        card = C.table(card_p.read_text(encoding="utf-8"), "§0 · Completeness card")
        if not card:
            rep.bad("OCCARD foundation/OC_HISTORY.md has no '## §0 · Completeness card' table")
        for r in card or []:
            if len(r) >= 3 and r[2].strip().upper() != "GREEN":
                rep.bad(f"OCCARD item {r[0]} ({r[1][:40]}) is {r[2] or 'blank'}, not GREEN (M-11, B19)")
        if card:
            rep.ok(f"OCCARD {len(card)} items green")
    elif any(ch for ch in C.chapters(include_skeletons=False)):
        rep.bad("OCCARD a chapter is drafted but foundation/OC_HISTORY.md (the OC completeness card) does not exist (M-11)")
    rep.ok(f"{len(ops)} OPEN entries ({len(resolved)} resolved)")
    # POWER: the OC's state against every canon power law (rule 78)
    for ch in C.chapters(include_skeletons=False):
        st = ch.state()
        if not st:
            continue
        line = " ; ".join(st.get(k, "") for k in OC_STATE_KEYS)
        broke = False
        for name, cond, need, why in POWER_LAWS:
            if re.search(cond, line, re.I) and not re.search(need, line, re.I):
                rep.bad(f"POWER {ch.path.name}: State fails {name}: {why}")
                broke = True
        if not broke:
            rep.ok(f"POWER {ch.path.name}: State coherent with the canon power laws")
    return rep


if __name__ == "__main__":
    C.cli(run)
