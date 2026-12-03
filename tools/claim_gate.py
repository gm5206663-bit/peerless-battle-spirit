#!/usr/bin/env python3
"""tools/claim_gate.py — Layer 17: CLAIMS & SCREEN HYGIENE (learned from Senior Brother's gate).

A donghua-led serial leaks the screen into the prose. This gate keeps the medium out of
the story and keeps inline claims honest.
  EPISODE   an episode number inside narrative prose ("Episode 12", "Ep. 3", 第12集)   FAIL
  META      animation labels in prose: chibi, Q-version, BGM, OP/ED, subtitle, frame   FAIL
  CLAIM     every inline <!-- CLAIM: fact=C### technique=... --> names a fact row that
            exists, and a technique that has a TECHNIQUES.md row                      FAIL
  GRADE     a claimed fact graded 'contested' or 'withdrawn' is not spent              FAIL

Usage: python3 tools/claim_gate.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

EPISODE = [re.compile(r"\b(?:Episode|Ep\.)\s*\d+\b", re.I), re.compile(r"第\s*\d+\s*集")]
META = re.compile(r"\b(chibi|Q-version|BGM|opening theme|ending theme|subtitles?|freeze[- ]frame|keyframe|CGI)\b", re.I)
CLAIM = re.compile(r"<!--\s*CLAIM:\s*([^>]+?)\s*-->")


def run():
    rep = C.Report("claim_gate (layer 17 · claims & screen hygiene)")
    facts = C.fact_rows()
    techs = {r[0].lower() for r in (C.table(C.read("foundation/TECHNIQUES.md"), "Ledger") or []) if r}
    for ch in C.chapters(include_skeletons=False):
        for rx in EPISODE:
            m = rx.search(ch.prose)
            if m:
                rep.bad(f"EPISODE {ch.name}: '{m.group(0)}' inside the story")
        m = META.search(ch.prose)
        if m:
            rep.bad(f"META {ch.name}: '{m.group(0)}' is a screen word, not a story word")
        for raw in CLAIM.findall(ch.text):
            kv = dict(re.findall(r"(\w+)=([^\s;]+)", raw))
            f = kv.get("fact")
            if f:
                if f not in facts:
                    rep.bad(f"CLAIM {ch.name}: fact {f} has no row")
                elif facts[f].get("grade") in ("contested", "withdrawn", "rejected"):
                    rep.bad(f"GRADE {ch.name}: spends {f}, graded {facts[f].get('grade')}")
            t = kv.get("technique")
            if t and t.replace("_", " ").lower() not in techs:
                rep.bad(f"CLAIM {ch.name}: technique '{t}' has no TECHNIQUES.md row")
        rep.ok(f"{ch.name} screen-clean")
    return rep


if __name__ == "__main__":
    C.cli(run)
