#!/usr/bin/env python3
"""tools/voice_check.py — Layer 5: VOICE PROFILE (reported, not enforced).

For each drafted chapter: words, median sentence length, dialogue share, and, once the
OC is configured, the spectator proxy: OC sentences with active verbs vs watcher verbs.
Numbers are for the cold read, never a verdict (F3). presence_audit.py uses spectator()
to test the footer's SPECTATOR TEST claim (E8).

WARN only when the chapter word count leaves the house band (config style.words_band),
because length is natural, not a quota.

Usage: python3 tools/voice_check.py [--quiet]
"""
import re
import statistics
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

WATCH = r"\b(watched|looked on|observed|saw|stared|noticed|listened|waited|stood by|gazed)\b"
ACT = r"\b(struck|cut|drew|moved|stepped|caught|grabbed|answered|asked|demanded|chose|refused|stopped|pushed|turned|lunged|blocked|took|threw|shouted|laughed|decided|bowed|seized)\b"


def dialogue_share(text):
    q = re.findall(r"[\"“]([^\"”]*)[\"”]", text)
    return 100.0 * sum(len(C.words(x)) for x in q) / max(1, len(C.words(text)))


def spectator(text, names):
    act = watch = 0
    for s in C.sentences(text):
        if any(n in s for n in names):
            if re.search(ACT, s, re.I):
                act += 1
            elif re.search(WATCH, s, re.I):
                watch += 1
    return act, watch


def run():
    rep = C.Report("voice_check (layer 5 · voice, reported)")
    cfg = C.config()
    lo, hi = cfg.get("style", {}).get("words_band", [1800, 2500])
    markers = cfg.get("oc", {}).get("presence_markers", []) or cfg.get("oc", {}).get("names", [])
    for ch in C.chapters(include_skeletons=False):
        w = len(C.words(ch.prose))
        ss = [len(C.words(s)) for s in C.sentences(ch.prose)] or [0]
        msg = f"{ch.name}: {w} words · median sentence {statistics.median(ss):.0f} · dialogue {dialogue_share(ch.prose):.0f}%"
        if markers:
            a, b = spectator(ch.prose, markers)
            msg += f" · OC active {a} / watcher {b}"
        rep.ok(msg)
        if not lo <= w <= hi * 1.4:
            rep.warn(f"{ch.name}: {w} words, outside the natural band {lo}–{hi} (read it: was it cut short or padded?)")
    return rep


if __name__ == "__main__":
    C.cli(run)
