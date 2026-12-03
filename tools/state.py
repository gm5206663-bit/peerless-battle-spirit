#!/usr/bin/env python3
"""tools/state.py — Layer 2: STATE CHAIN (a footer is a claim about the story).

  * every line in config "state_lines" appears in the ### State footer of every
    non-skeleton chapter; a hold is written 'HELD', never dropped (E13)
  * a {"monotone": true} line never falls unless the footer gives a bracketed
    cause, e.g. "4 [crippled: O012]" (E3)
  * --current prints the derived state; it is the one copy STATUS.md must agree with

Usage: python3 tools/state.py [--quiet] [--current]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402


def lines_cfg():
    out = []
    for x in C.config().get("state_lines", []):
        out.append(x if isinstance(x, dict) else {"name": x})
    return out


def lead_number(v):
    m = re.match(r"\s*(-?\d+(?:\.\d+)?)", v)
    return float(m.group(1)) if m else None


def current():
    cur = {}
    for ch in C.chapters(include_skeletons=False):
        for k, v in ch.state().items():
            if v.upper() != "HELD":
                cur[k] = v
    return cur


def run():
    rep = C.Report("state (layer 2 · state chain)")
    cfg = lines_cfg()
    if not cfg:
        rep.warn("no state_lines configured yet (dormant until the OC brief, OPEN-01)")
        return rep
    prev = {}
    for ch in C.chapters(include_skeletons=False):
        st = ch.state()
        for line in cfg:
            n = line["name"]
            if n not in st:
                rep.bad(f"{ch.name} footer drops state line '{n}' (write HELD, never drop — E13)")
                continue
            v = st[n]
            if v.upper() == "HELD":
                continue
            if line.get("monotone") and n in prev:
                a, b = lead_number(prev[n]), lead_number(v)
                if a is not None and b is not None and b < a and not re.search(r"\[[^\]]+\]", v):
                    rep.bad(f"{ch.name} '{n}' fell {prev[n]} -> {v} with no bracketed cause (E3)")
            prev[n] = v
        rep.ok(f"{ch.name} state lines present")
    return rep


if __name__ == "__main__":
    if "--current" in sys.argv:
        for k, v in current().items():
            print(f"- {k}: {v}")
        sys.exit(0)
    C.cli(run)
