#!/usr/bin/env python3
"""tools/world_tick.py — Layer 8: WORLD TICK (the world moves between chapters).

Registry: foundation/WORLD_STATE.md, '## World registry':
  | ID | Entity | Kind | Probes | Goal | Implied move |
  Kind near · object · due · far      Probes  name / alias / alias
Each entity's clock is measured from PROSE (footers are not life). An entity past its
kind's threshold (config thresholds.world) prints as WORLD PRESSURE: answer it before the
next chapter with an off-page beat, a line, or a knowing HOLD in ADAPTATION_LOG (D6, D7).
Pressure proposes; it never mandates. FAIL only for a missing or malformed registry.

Usage: python3 tools/world_tick.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

KINDS = {"near", "object", "due", "far"}


def registry():
    return C.table(C.read("foundation/WORLD_STATE.md"), "World registry")


def pressure():
    rows = registry() or []
    th = C.config().get("thresholds", {}).get("world", {})
    drafted = C.chapters(include_skeletons=False)
    last = max((c.num for c in drafted), default=0)
    out = []
    for r in rows:
        if len(r) < 6 or r[2] == "far":
            continue
        probes = [p.strip() for p in r[3].split("/") if p.strip()]
        seen = [c.num for c in drafted if C.mentions(c.prose, probes)]
        gap = last - (max(seen) if seen else 0)
        if drafted and gap >= th.get(r[2], 8):
            out.append((r[0], r[1], gap, r[5]))
    return out


def run():
    rep = C.Report("world_tick (layer 8 · world)")
    rows = registry()
    if rows is None:
        rep.bad("foundation/WORLD_STATE.md has no '## World registry' table")
        return rep
    for r in rows:
        if len(r) < 6 or not re.fullmatch(r"E\d{2}", r[0]) or r[2] not in KINDS or not r[3]:
            rep.bad(f"malformed registry row: {' | '.join(r)}")
        else:
            rep.ok(f"{r[0]} {r[1]} ({r[2]})")
    for eid, name, gap, move in pressure():
        rep.warn(f"WORLD PRESSURE {eid} {name}: silent {gap} chapters — implied move: {move}")
    return rep


if __name__ == "__main__":
    C.cli(run)
