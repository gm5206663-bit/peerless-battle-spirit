#!/usr/bin/env python3
"""tools/completeness_check.py — Layer 23: COMPLETENESS (nothing authored is left undesigned).

Learned from message 11 (rule 41): "That's the problem there others places this mistake can be
for example his parents coultivation level and others many things. Acutely most of things not
degine fully yet." Green gates are not completeness (M-12); this layer makes the gaps visible.

Registry: foundation/completeness.json
  {"required_fields": [regex, ...], "placeholders": regex,
   "cards": [{"person": "...", "file": "...", "section": "### 9.1"}],
   "must_mention": [{"what": "...", "file": "...", "section": "...", "terms": [...]}],
   "gap_scan": {"files": [...], "pattern": regex}}
  CP1  a card's section is missing
  CP2  a card lacks a required field (no row whose first cell matches the field regex)
  CP3  a required field holds a placeholder (empty, TBD, read owed, unknown, ?) in any column
  CP4  a shared design section is missing or does not mention a required term
  CP5  (WARN) open gaps still counted in the scanned files: canon read debts made visible

Usage: python3 tools/completeness_check.py [--quiet]
"""
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402
from ripple_check import section  # noqa: E402

REG = "foundation/completeness.json"


def rows(sec):
    out = []
    for ln in sec.split("\n"):
        if ln.startswith("|") and not re.match(r"^\|\s*-", ln):
            out.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return out[1:]


def run():
    rep = C.Report("completeness_check (layer 23 · completeness)")
    raw = C.read(REG)
    if not raw:
        rep.bad(f"CP1 {REG} missing: no completeness registry")
        return rep
    reg = json.loads(raw)
    ph = re.compile(reg.get("placeholders", r"^$"), re.I)
    fields = reg.get("required_fields", [])
    for card in reg.get("cards", []):
        who = card.get("person", "?")
        text = C.read(card.get("file", ""))
        sec = section(text, card.get("section", "")) if text else None
        if sec is None:
            rep.bad(f"CP1 card for {who}: {card.get('file')} {card.get('section')} not found")
            continue
        rs = rows(sec)
        for fld in fields:
            rx = re.compile(fld)
            hit = [r for r in rs if r and rx.search(r[0])]
            if not hit:
                rep.bad(f"CP2 {who}: no '{fld}' field on the card")
                continue
            empty = [r for r in hit if len(r) < 2 or any(ph.match(c.strip()) for c in r[1:])]
            if empty:
                rep.bad(f"CP3 {who}: '{fld}' holds a placeholder: {empty[0]}")
                continue
            rep.ok(f"{who} {fld}")
    for m in reg.get("must_mention", []):
        text = C.read(m.get("file", ""))
        sec = section(text, m.get("section", "")) if text else None
        if sec is None:
            rep.bad(f"CP4 {m.get('what')}: {m.get('file')} {m.get('section')} not found")
            continue
        for term in m.get("terms", []):
            if term not in sec:
                rep.bad(f"CP4 {m.get('what')}: {m['file']} {m['section']} does not mention {term!r}")
            else:
                rep.ok(f"{m.get('what')} mentions {term}")
    gs = reg.get("gap_scan") or {}
    pat = re.compile(gs.get("pattern", r"(?!x)x"), re.I)
    for f in gs.get("files", []):
        text = C.strip_comments(C.read(f) or "")
        n = len(pat.findall(text))
        if n:
            rep.bad(f"CP5 {f}: {n} open gap(s) still marked ({gs.get('pattern')}); a character file with an open gap is not delivered (rule 42, M-14)")
        else:
            rep.ok(f"{f} no open gaps")
    return rep


if __name__ == "__main__":
    r = run()
    r.print(quiet="--quiet" in sys.argv)
    sys.exit(1 if r.fails else 0)
