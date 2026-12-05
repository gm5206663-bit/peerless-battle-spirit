#!/usr/bin/env python3
"""tools/divergence_engine.py — Layer 7: DIVERGENCE (canon is the spine, not the script).

Ledger: foundation/ADAPTATION_LOG.md, '## Ledger':
  | ID | Type | Status | Thread | Opened | Cause | Ruling | Last paid |
  Type   dust · break · bend · current · storm · object · held
  Status ACTIVE · HELD · PAID · DEAD
FAIL  unknown type/status, empty cause, or a ruling that is not OPEN-NN / STORY / USER
FAIL  a chapter with the OC present and no '### Butterflies shown' line (D2)
FAIL  a butterfly without 'cause -> effect', or citing a D-row that does not exist
FAIL  a DEAD row's canon probe ("probe: ...") reappearing later as if it happened (D8)
WARN  a storm older than thresholds.storm_clock_warn chapters with no payment (D4)

Usage: python3 tools/divergence_engine.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

TYPES = {"dust", "break", "bend", "current", "storm", "object", "held"}
STATUS = {"ACTIVE", "HELD", "PAID", "DEAD"}


def ledger():
    return C.table(C.read("foundation/ADAPTATION_LOG.md"), "Ledger")


def num_max(s):
    """The latest chapter a row names (a storm's 'last' column may list several: 'Ch09, Ch14')."""
    return max([int(x) for x in re.findall(r"(\d+)", s or "")] or [0])


def num(s):
    m = re.search(r"(\d+)", s or "")
    return int(m.group(1)) if m else 0


def run():
    rep = C.Report("divergence_engine (layer 7 · divergence)")
    rows = ledger()
    if rows is None:
        rep.bad("foundation/ADAPTATION_LOG.md has no '## Ledger' table")
        return rep
    ids = set()
    for r in rows:
        if len(r) < 8:
            rep.bad(f"malformed ledger row: {' | '.join(r)}")
            continue
        did, typ, st, thread, opened, cause, ruling, paid = r[:8]
        ids.add(did)
        if typ.lower() not in TYPES:
            rep.bad(f"{did} unknown type '{typ}'")
        if st.upper() not in STATUS:
            rep.bad(f"{did} unknown status '{st}'")
        if not cause or cause in ("—", "-"):
            rep.bad(f"{did} has no cause (D3: every divergence is paid for)")
        if not re.search(r"OPEN-\d{2}|STORY|USER", ruling):
            rep.bad(f"{did} names no ruling (B1)")
        rep.ok(f"{did} {typ}/{st}")
    drafted = C.chapters(include_skeletons=False)
    last = max((c.num for c in drafted), default=0)
    for ch in drafted:
        present = not ch.card.get("OC PRESENT", "yes").lower().startswith("no")
        bfs = ch.butterflies()
        if present and C.oc_configured() and not bfs:
            rep.bad(f"{ch.name} carries the OC but shows no butterflies (D2)")
        for b in bfs:
            if "->" not in b:
                rep.bad(f"{ch.name} butterfly lacks 'cause -> effect': {b.strip()}")
            for d in re.findall(r"\bD\d{2}\b", b):
                if d not in ids:
                    rep.bad(f"{ch.name} butterfly cites {d}, which is not in the ledger")
    for r in rows:
        if len(r) >= 8 and r[2].upper() == "DEAD":
            for probe in re.findall(r"probe:\s*([^;|]+)", r[3]):
                for ch in drafted:
                    if ch.num > num(r[4]) and probe.strip().lower() in ch.prose.lower():
                        rep.bad(f"{r[0]} is DEAD but '{probe.strip()}' happens in {ch.name} (D8)")
        if len(r) >= 8 and r[1].lower() == "storm" and r[2].upper() == "ACTIVE":
            if last - max(num(r[4]), num_max(r[7])) > C.config().get("thresholds", {}).get("storm_clock_warn", 4):
                rep.warn(f"{r[0]} storm unpaid for too long (D4)")
    return rep


if __name__ == "__main__":
    C.cli(run)
