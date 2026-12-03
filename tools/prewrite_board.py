#!/usr/bin/env python3
"""tools/prewrite_board.py — Layer 21: WIRES AND DEBTS (what the story still owes).

Learned from the Soul Land prewrite manifest and butterfly registry: a planted thread that
nobody tracks is dropped without anyone deciding to drop it, and a divergence recorded only
in a ledger is never paid forward. Reads:
  foundation/PREWRITE_BOARD.md      '## 3 · LIVE WIRES'  | Wire | Status | Planted | Last used | Note |
  foundation/BUTTERFLY_REGISTRY.md  '## §A · Owed debts' | ID | Owed | Born | By when | Status |
                                    '## §B · Lines'      | Line | Born | Magnitude | State | Last echo | OPEN OBLIGATION |
  foundation/ADAPTATION_LOG.md      '## Ledger' (the divergence ledger, layer 7)

FAIL  board or registry missing, or a table missing
FAIL  a wire with an unknown status (ALIVE · SPENT · RESTED · DROPPED)
FAIL  a DROPPED wire whose note names no ruling (OPEN-NN / USER / STORY)
FAIL  a SPENT wire with no chapter in 'Last used'
FAIL  a drafted chapter whose footer has no 'SPENT: … | ALIVE: … | RESTED: …' line
FAIL  a footer naming a wire ID (W-XXX) that is not on the board
FAIL  an ACTIVE or HELD ledger row with no registry line (a fact kept in two places)
FAIL  a registry line citing a D-row the ledger doesn't have
FAIL  an open registry line with no OPEN OBLIGATION
FAIL  an OWED debt whose 'By when' chapter is already drafted past (OVERDUE)
WARN  an ALIVE or RESTED wire unused for more than thresholds.wire_rest_limit chapters

Usage: python3 tools/prewrite_board.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

WIRE_STATUS = {"ALIVE", "SPENT", "RESTED", "DROPPED"}
CLOSED_LINES = {"ABSORBED", "CLOSED", "PAID"}
RULING = re.compile(r"OPEN-\d{2}|USER|STORY")
EMPTY = ("", "—", "-")


def chnum(s):
    m = re.search(r"(?:Ch(?:apter)?[ _]?)(\d+)", s or "", re.I)
    return int(m.group(1)) if m else 0


def run():
    rep = C.Report("prewrite_board (layer 21 · wires and debts)")
    root = C.root()
    board_p = root / "foundation" / "PREWRITE_BOARD.md"
    reg_p = root / "foundation" / "BUTTERFLY_REGISTRY.md"
    if not board_p.exists():
        rep.bad("foundation/PREWRITE_BOARD.md missing")
        return rep
    if not reg_p.exists():
        rep.bad("foundation/BUTTERFLY_REGISTRY.md missing")
        return rep
    wires = C.table(C.read("foundation/PREWRITE_BOARD.md"), "3 · LIVE WIRES")
    reg = C.read("foundation/BUTTERFLY_REGISTRY.md")
    debts, lines = C.table(reg, "§A · Owed debts"), C.table(reg, "§B · Lines")
    for name, t in (("board '## 3 · LIVE WIRES'", wires), ("registry '## §A · Owed debts'", debts),
                    ("registry '## §B · Lines'", lines)):
        if t is None:
            rep.bad(f"no {name} table")
    if wires is None or debts is None or lines is None:
        return rep

    drafted = C.chapters(include_skeletons=False)
    last = max((c.num for c in drafted), default=0)
    limit = C.config().get("thresholds", {}).get("wire_rest_limit", 6)

    ids = set()
    for r in wires:
        if len(r) < 5:
            rep.bad(f"malformed wire row: {' | '.join(r)}")
            continue
        wire, st, planted, used, note = r[:5]
        m = re.match(r"(W-[A-Z0-9-]+)", wire)
        wid = m.group(1) if m else wire
        ids.add(wid)
        st_u = st.upper()
        if st_u not in WIRE_STATUS:
            rep.bad(f"wire {wid} has unknown status '{st}'")
            continue
        if st_u == "DROPPED" and not RULING.search(note):
            rep.bad(f"wire {wid} is DROPPED without a ruling (OPEN-NN / USER / STORY)")
        if st_u == "SPENT" and not chnum(used):
            rep.bad(f"wire {wid} is SPENT but 'Last used' names no chapter")
        if st_u in ("ALIVE", "RESTED") and last - chnum(used) > limit:
            rep.warn(f"RESTED TOO LONG wire {wid}: last used {used or '—'}, {last - chnum(used)} chapters ago (limit {limit})")
    rep.ok(f"{len(wires)} wires on the board")

    for ch in drafted:
        wl = ch.footer_section("Wires")
        if not re.search(r"SPENT:.*ALIVE:.*RESTED:", wl):
            rep.bad(f"{ch.name} footer has no Wires line (SPENT: … | ALIVE: … | RESTED: …)")
        for w in re.findall(r"W-[A-Z0-9][A-Z0-9-]*", wl):
            if w not in ids:
                rep.bad(f"{ch.name} footer names wire {w}, which is not on the board")

    ledger = C.table(C.read("foundation/ADAPTATION_LOG.md"), "Ledger") or []
    led_ids = {r[0]: (r[2].upper() if len(r) > 2 else "") for r in ledger if r}
    cited = set()
    for r in lines:
        if len(r) < 6:
            rep.bad(f"malformed registry line: {' | '.join(r)}")
            continue
        line, born, mag, state, echo, oblig = r[:6]
        for d in re.findall(r"\bD\d{2,}\b", line + " " + born):
            cited.add(d)
            if d not in led_ids:
                rep.bad(f"registry line '{line}' cites {d}, which the ADAPTATION_LOG ledger doesn't have")
        if state.upper() not in CLOSED_LINES and oblig in EMPTY:
            rep.bad(f"registry line '{line}' is open but has no open obligation")
    for d, st in led_ids.items():
        if st in ("ACTIVE", "HELD") and d not in cited:
            rep.bad(f"ledger {d} is {st} but has no line in foundation/BUTTERFLY_REGISTRY.md §B")
    for r in debts:
        if len(r) < 5:
            rep.bad(f"malformed debt row: {' | '.join(r)}")
            continue
        did, owed, born, by, st = r[:5]
        if st.upper() == "OWED" and chnum(by) and chnum(by) < last:
            rep.bad(f"OVERDUE debt {did}: owed by {by}, but Chapter {last:02d} is drafted")
    rep.ok(f"registry: {len(debts)} debts, {len(lines)} lines; ledger: {len(led_ids)} rows")
    return rep


if __name__ == "__main__":
    C.cli(run)
