#!/usr/bin/env python3
"""tools/pov_check.py — Layer 14: POINT OF VIEW (one mind per unit, every panel sourced).

House doctrine (WRITING §6): one focal character per unit — a unit is a scene ('## ' or
'---') or a focal break inside a scene written as a line '* * *'. Since rule 48 every
scene carries a '## ' title, so a unit is a titled scene. The OC is the home
viewpoint once placed; a canon beat that belongs to someone else may be staged from that
person's panel, read out of canon with the butterflies applied. A panel with no canon
behind it is an AU invention and says so. No quotas.

Footer '### Panels', one line per unit, in order:
  - U1 <focal> — canon: <C###/episode/chapter>   |   — AU: <O### or D##>   |   — home
  UNITS    the Panels count equals the unit count                         FAIL
  SOURCE   every non-home panel cites canon (C### or ep/ch) or AU (O###/D##) FAIL
  PRESENT  the focal name appears in its unit                              FAIL
  ROWS     cited ids exist                                                 FAIL
  TITLE    every scene opens with a '## ' title; no untitled scene, no '---' or
           '* * *' break (rule 48, message 22)                             FAIL

Usage: python3 tools/pov_check.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402


def panels(ch):
    return re.findall(r"(?m)^\s*-\s*U(\d+)\s+(.+?)\s+[—-]+\s+(.+)$", ch.footer_section("Panels"))


def run():
    rep = C.Report("pov_check (layer 14 · point of view)")
    facts = C.fact_rows()
    divs = {r[0] for r in (C.table(C.read("foundation/ADAPTATION_LOG.md"), "Ledger") or []) if r}
    for ch in C.chapters(include_skeletons=False):
        for i, (head, _) in enumerate(ch.scenes(), 1):
            if not head:
                rep.bad(f"TITLE {ch.name}: scene {i} has no '## ' title (rule 48: every scene gets a title)")
        if re.search(r"(?m)^\s*\*\s\*\s\*\s*$", ch.prose):
            rep.bad(f"TITLE {ch.name}: a '* * *' break starts an untitled scene; give it a '## ' title (rule 48)")
        units = ch.units()
        ps = panels(ch)
        if len(ps) != len(units):
            rep.bad(f"UNITS {ch.name}: {len(units)} units but {len(ps)} Panels lines")
        for (n, focal, src), unit in zip(ps, units):
            first = focal.split()[-1]
            if first not in unit and focal not in unit:
                rep.bad(f"PRESENT {ch.name} U{n}: focal '{focal}' does not appear in the unit")
            s = src.strip().lower()
            if s.startswith("home"):
                continue
            if s.startswith("canon"):
                if not re.search(r"C\d{3}|\b(ep|episode|ch|chapter)\.?\s*\d+", src, re.I):
                    rep.bad(f"SOURCE {ch.name} U{n}: canon panel cites nothing")
            elif s.startswith("au"):
                if not re.search(r"O\d{3}|D\d{2}", src):
                    rep.bad(f"SOURCE {ch.name} U{n}: AU panel cites no O###/D##")
            else:
                rep.bad(f"SOURCE {ch.name} U{n}: source must start 'canon:', 'AU:' or 'home'")
            for rid in C.FACT_ID.findall(src):
                if rid not in facts:
                    rep.bad(f"ROWS {ch.name} U{n}: {rid} has no row")
            for d in re.findall(r"\bD\d{2}\b", src):
                if d not in divs:
                    rep.bad(f"ROWS {ch.name} U{n}: {d} not in the divergence ledger")
        rep.ok(f"{ch.name}: {len(units)} units")
    return rep


if __name__ == "__main__":
    C.cli(run)
