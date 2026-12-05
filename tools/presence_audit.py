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
  SHARE      message 39 (M-31, STORY_LAWS L10): the footer's '### Panels' has one line
             per unit; Qin Yan's panels carry >= oc.share_min_pct of the words; any
             other panel is <= oc.other_panel_max_words                          FAIL
  DRIVE      the card line 'QIN YAN DRIVES: want="..." · against="..." · choice="..."
             · deed="..."' names all four, each quote standing in the prose     FAIL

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
        share(rep, ch, oc)
        drive(rep, ch, oc)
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
                if last - lastseen >= it.get("window", 4) and it.get("silence"):
                    rep.ok(f"NAMED {kind} '{it['name']}' silent for {last - lastseen} chapters by decision: {it['silence']} (E11)")
                elif last - lastseen >= it.get("window", 4):
                    rep.warn(f"NAMED {kind} '{it['name']}' silent for {last - lastseen} chapters (window {it.get('window', 4)}) — use it or decide its silence (E11)")
    return rep


def share(rep, ch, oc):
    """SHARE: whose chapter is it, measured in words (M-31)."""
    if "share_min_pct" not in oc:
        return
    lines = re.findall(r"(?m)^\s*-\s*U(\d+)\s+(.+?)\s+[—-]+\s", ch.footer_section("Panels"))
    units = ch.units()
    if len(lines) != len(units):
        rep.bad(f"SHARE {ch.name}: {len(lines)} panel lines for {len(units)} units (one line per scene or '* * *' unit)")
        return
    names = oc.get("names", [])
    total = mine = 0
    for (num, owner), text in zip(lines, units):
        n = C.words(text) if hasattr(C, "words") else len(text.split())
        n = n if isinstance(n, int) else len(text.split())
        total += n
        if any(nm in owner for nm in names):
            mine += n
        elif n > oc.get("other_panel_max_words", 900):
            rep.bad(f"SHARE {ch.name}: U{num} ({owner}) is {n} words > {oc.get('other_panel_max_words', 900)}: a canon panel is short; carry the rest through Qin Yan or as news (L1)")
    pct = 100.0 * mine / total if total else 0
    if pct < oc["share_min_pct"]:
        rep.bad(f"SHARE {ch.name}: Qin Yan's panels carry {pct:.0f}% of {total} words < {oc['share_min_pct']}% (M-31: the protagonist reads as a side character)")
    else:
        rep.ok(f"SHARE {ch.name}: Qin Yan's panels carry {pct:.0f}% of {total} words")


def drive(rep, ch, oc):
    """DRIVE: want, against, choice, deed, each on the page (M-31, L10)."""
    parts = oc.get("drive_parts")
    if not parts:
        return
    line = ch.card.get("QIN YAN DRIVES", "")
    if not line:
        rep.bad(f"DRIVE {ch.name}: card has no 'QIN YAN DRIVES:' line (L10)")
        return
    got = dict(re.findall(r'(\w+)="([^"]+)"', line))
    for p in parts:
        q = got.get(p)
        if not q:
            rep.bad(f"DRIVE {ch.name}: '{p}' is missing from QIN YAN DRIVES")
        elif q not in ch.prose:
            rep.bad(f"DRIVE {ch.name}: {p}=\"{q[:50]}\" is not in the prose")
    if all(got.get(p) and got[p] in ch.prose for p in parts):
        rep.ok(f"DRIVE {ch.name}: want, against, choice and deed on the page")


if __name__ == "__main__":
    C.cli(run)
