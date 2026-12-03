#!/usr/bin/env python3
"""tools/presence_audit.py — Layer 6: PRESENCE (the OC is never furniture).

Dormant until tools/config.json "oc.names" is filled from the author's brief (OPEN-01).
Per drafted chapter (card 'OC PRESENT: yes' or 'OC PRESENT: no — <cause>'):
  ABSENCE    'no' must give a cause (F19)                                      FAIL
  MARKERS    OC marker hits >= oc.presence_min_markers (E9, E10)                FAIL
  VOICE      quoted lines near the OC >= oc.voice_min_turns                     WARN
  SPECTATOR  footer carries 'SPECTATOR TEST: PASS|FAIL'; a PASS that the watcher
             proxy contradicts (watcher > active) is FAIL (E8)
  NAMED      every config skill / ensemble member / appearance probe returns inside
             its window, measured from prose (E11, E12, E14)                     WARN

Usage: python3 tools/presence_audit.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import voice_check  # noqa: E402


def run():
    rep = C.Report("presence_audit (layer 6 · presence)")
    cfg = C.config()
    oc = cfg.get("oc", {})
    if not oc.get("names"):
        rep.warn("dormant: no OC configured (OPEN-01 — the OC is discussed with the author first)")
        return rep
    markers = oc.get("presence_markers") or oc["names"]
    drafted = C.chapters(include_skeletons=False)
    for ch in drafted:
        flag = ch.card.get("OC PRESENT", "").lower()
        if flag.startswith("no"):
            if not re.search(r"no\s*[—-]+\s*\S+", flag):
                rep.bad(f"ABSENCE {ch.name}: OC PRESENT: no gives no cause (F19)")
            continue
        hits = sum(ch.prose.count(m) for m in markers)
        if hits < oc.get("presence_min_markers", 5):
            rep.bad(f"MARKERS {ch.name}: {hits} OC markers < {oc.get('presence_min_markers', 5)} (E9)")
        turns = 0
        for para in re.split(r"\n\s*\n", ch.prose):
            if any(m in para for m in markers) and re.search(r"[\"“]", para):
                turns += 1
        if turns < oc.get("voice_min_turns", 4):
            rep.warn(f"VOICE {ch.name}: {turns} OC dialogue paragraphs < {oc.get('voice_min_turns', 4)}")
        m = re.search(r"SPECTATOR TEST:\s*(PASS|FAIL)", ch.footer)
        if not m:
            rep.bad(f"SPECTATOR {ch.name}: footer has no 'SPECTATOR TEST: PASS|FAIL' (E8)")
        else:
            a, w = voice_check.spectator(ch.prose, markers)
            if m.group(1) == "PASS" and w > a:
                rep.bad(f"SPECTATOR {ch.name}: footer says PASS but the OC watches ({w}) more than acts ({a})")
        rep.ok(f"{ch.name}: {hits} markers · {turns} voice paragraphs")
    if drafted:
        last = drafted[-1].num
        groups = [("skill", cfg.get("skills", [])), ("ensemble", cfg.get("ensemble", []))]
        app = cfg.get("appearance")
        if app and app.get("probes"):
            groups.append(("appearance", [dict(app, name="OC appearance")]))
        for kind, items in groups:
            for it in items:
                seen = [c.num for c in drafted if C.mentions(c.prose, it.get("probes", []))]
                lastseen = max(seen) if seen else 0
                if last - lastseen >= it.get("window", 4):
                    rep.warn(f"NAMED {kind} '{it['name']}' silent for {last - lastseen} chapters (window {it.get('window', 4)}) — use it or decide its silence (E11)")
    return rep


if __name__ == "__main__":
    C.cli(run)
