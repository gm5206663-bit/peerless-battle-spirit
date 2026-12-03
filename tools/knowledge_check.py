#!/usr/bin/env python3
"""tools/knowledge_check.py — Layer 12: KNOWLEDGE (no one knows what they have not learned).

Ledger: foundation/KNOWLEDGE.md, '## Ledger':
  | ID | Secret | Label | Knows | Suspects | Does not know | Probes | Discovery path |
  names comma-separated; probes separated by ' / '
  LEDGER   each S-NN has a secret, probes, a discovery path, and someone under Knows or
           Does not know (K4)
  LEAKS    in a drafted chapter, a dialogue paragraph naming a Does-not-know person with
           one of the secret's probes FAILS unless a footer '### Discoveries' line
           '- S-NN <who> -> <how>' in this or an earlier chapter moved them (K5)
Firewall states used in the Knows/Suspects cells may add a tag: (KNOWN PARTLY),
(FALSE BELIEF), (DISBELIEF), (HIDDEN) — the Naagin firewall vocabulary.

Usage: python3 tools/knowledge_check.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402


def ledger():
    return C.table(C.read("foundation/KNOWLEDGE.md"), "Ledger")


def names(cell):
    return [re.sub(r"\(.*?\)", "", x).strip() for x in cell.split(",") if x.strip() and x.strip() not in ("—", "-")]


def discoveries(upto):
    out = set()
    for ch in C.chapters(include_skeletons=False):
        if ch.num <= upto:
            for sid, who in re.findall(r"(?m)^\s*-\s*(S-\d{2})\s+(.+?)\s*->", ch.footer_section("Discoveries")):
                out.add((sid, who.strip()))
    return out


def run():
    rep = C.Report("knowledge_check (layer 12 · knowledge)")
    rows = ledger()
    if rows is None:
        rep.bad("foundation/KNOWLEDGE.md has no '## Ledger' table")
        return rep
    for r in rows:
        if len(r) < 8 or not re.fullmatch(r"S-\d{2}", r[0]):
            rep.bad(f"malformed ledger row: {' | '.join(r)}")
            continue
        if not r[1] or not r[6] or not r[7]:
            rep.bad(f"{r[0]} lacks secret, probes or discovery path (K4)")
        if not names(r[3]) and not names(r[5]):
            rep.bad(f"{r[0]} names no one who knows or does not know")
        rep.ok(f"{r[0]} ledger row")
    for ch in C.chapters(include_skeletons=False):
        disc = discoveries(ch.num)
        for r in rows:
            if len(r) < 8:
                continue
            probes = [p.strip() for p in r[6].split("/") if p.strip()]
            for who in names(r[5]):
                if (r[0], who) in disc:
                    continue
                for para in re.split(r"\n\s*\n", ch.prose):
                    if who in para and re.search(r"[\"“]", para) and C.mentions(para, probes):
                        rep.bad(f"LEAK {ch.name}: {who} meets secret {r[0]} in dialogue with no Discoveries line (K5)")
                        break
    return rep


if __name__ == "__main__":
    C.cli(run)
