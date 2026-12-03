#!/usr/bin/env python3
"""tools/claim_gate.py — Layer 17: CLAIMS & SCREEN HYGIENE (learned from Senior Brother's gate).

A donghua-led serial leaks the screen into the prose. This gate keeps the medium out of
the story, the workshop out of the reader's text, and claims honest.
  EPISODE   an episode number inside narrative prose ("Episode 12", "Ep. 3", 第12集)   FAIL
  META      animation labels in prose: chibi, Q-version, BGM, OP/ED, subtitle, frame   FAIL
  CLAIM     every claim in the notes (fact=C### technique=...) names a fact row that
            exists, and a technique that has a TECHNIQUES.md row                      FAIL
  GRADE     a claimed fact graded 'contested' or 'withdrawn' is not spent              FAIL
  CLEAN     the chapter file is the reader's text only (rule 50, M-18): no <!-- -->
            comment, no ```card, no '## Footer', no row ID (C###, O###, D##, W-NN,
            S-NN, DF-NN, PB-NN, V-NNN, OPEN-NN), no SPECTATOR line                      FAIL
  NOTES     a drafted chapter has its notes file chapters/notes/<stem>.notes.md
            holding the card, '## Claims' and '## Footer'                              FAIL
  ANCHOR    every claim line reads '- U<n> · fact=C### · "<words>"' and its quoted
            words stand, word for word, in unit n of the chapter                       FAIL

Usage: python3 tools/claim_gate.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

EPISODE = [re.compile(r"\b(?:Episode|Ep\.)\s*\d+\b", re.I), re.compile(r"第\s*\d+\s*集")]
META = re.compile(r"\b(chibi|Q-version|BGM|opening theme|ending theme|subtitles?|freeze[- ]frame|keyframe|CGI)\b", re.I)
CLEAN = [
    (re.compile(r"<!--"), "an HTML comment"),
    (re.compile(r"```"), "a code fence (the card belongs in the notes)"),
    (re.compile(r"(?m)^##\s*(Footer|Claims)\b"), "a workshop section"),
    (re.compile(r"\b(?:C|O)\d{3}\b|\bD\d{2}\b|\b(?:W|S|DF|PB|V|OPEN|M|P)-\d{2,3}\b"), "a row ID"),
    (re.compile(r"SPECTATOR TEST|^STATUS:", re.M), "a workshop line"),
]


def norm(t):
    return re.sub(r"\s+", " ", t.replace("\u2019", "'")).strip()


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
        for rx, what in CLEAN:
            m = rx.search(ch.reader_text)
            if m:
                rep.bad(f"CLEAN {ch.name}: {what} '{m.group(0)}' in the reader's text (rule 50: workshop notes go to {ch.notes_path.parent.name}/{ch.notes_path.name})")
        if not ch.meta:
            rep.bad(f"NOTES {ch.name}: no chapters/notes/{ch.notes_path.name} (card, claims and footer live there, rule 50)")
        units = [norm(u) for u in ch.units()]
        for cl in ch.claims():
            kv = cl["kv"]
            if cl["unit"] == -1:
                rep.bad(f"ANCHOR {ch.name}: malformed claim line '{cl['line'][:60]}' (want '- U<n> · fact=C### · \"<words>\"')")
                continue
            if cl["unit"] > 0:
                if cl["unit"] > len(units):
                    rep.bad(f"ANCHOR {ch.name}: claim names U{cl['unit']}, the chapter has {len(units)} units")
                elif norm(cl["anchor"]) not in units[cl["unit"] - 1]:
                    rep.bad(f"ANCHOR {ch.name}: U{cl['unit']} does not contain \"{cl['anchor'][:50]}\"")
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
