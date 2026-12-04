#!/usr/bin/env python3
"""tools/voice_check.py — Layer 5: VOICE PROFILE (reported), gate 43 VOICE / SOFT / STYLE and gate 44 SOUL (enforced).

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


# ---- gate 43 (rule 64, rule 65, message 49, M-37) --------------------------------------
# VOICE  the notes' '## Voice' section quotes Qin Yan, verbatim from the prose, being each of
#        his own traits (message 6, O010): playful, bold, loyal; and either a ruthless line
#        with its push ('- ruthless · push=<what> · "quote"') or '- ruthless · no push · <why>'.
# SOFT   a Qin Yan sentence that spares, forgives, keeps silent or sends an enemy home fails
#        unless the notes list it as '- soft-ok · "quote" · <why it is not forced peace>'.
# STYLE  the canon narrator (foundation/STYLE_CANON.md): at least one crowd stack (three short
#        quoted lines in a row), narrator exclamations or questions outside quotes at 2.5 or
#        more per 1000 narration words, and long narration paragraphs (over four sentences, no speech in them) at most a tenth of all paragraphs.
# Chapters named in config style.voice_rewrite_owed WARN instead of FAIL until rewritten.
TRAITS = ("playful", "bold", "loyal", "adaptive")
VLINE = re.compile(r'^-\s*(playful|bold|loyal|adaptive|ruthless|soft-ok)\s*·\s*(.*)$')
SOFT = re.compile(r"\b(spared|spare him|spare them|let him go|let them go|go home|went home|sent him home|forgave|forgive him|kept silent|said nothing|held it to himself|kept it to himself|did not answer|didn't answer)\b", re.I)


def _flag(rep, ch, owed, msg):
    (rep.warn if ch.num in owed else rep.bad)(msg + (" (rewrite owed, M-37)" if ch.num in owed else ""))


def voice_gate(rep, ch, owed):
    sec = re.search(r"(?ms)^## Voice\s*\n(.*?)(?=^## |\Z)", ch.meta)
    have, soft_ok = {}, []
    for line in (sec.group(1).splitlines() if sec else []):
        m = VLINE.match(line.strip())
        if not m:
            continue
        kind, rest = m.group(1), m.group(2)
        q = re.search(r'"([^"]+)"', rest)
        if kind == "soft-ok":
            if q:
                soft_ok.append(q.group(1))
            continue
        if kind == "ruthless" and "no push" in rest and not q:
            have[kind] = True
            continue
        if kind == "ruthless" and "push=" not in rest:
            _flag(rep, ch, owed, f"VOICE {ch.name}: a ruthless line must name its push ('push=...')")
        if not q:
            continue
        if q.group(1) not in ch.prose:
            _flag(rep, ch, owed, f"VOICE {ch.name}: {kind} quote not verbatim in the prose: \"{q.group(1)[:50]}\"")
            continue
        have[kind] = True
    for t in ("playful", "bold", "loyal", "ruthless"):
        if t not in have:
            _flag(rep, ch, owed, f"VOICE {ch.name}: no '{t}' line in the notes' ## Voice (his own words, message 6; rule 64)")
    names = C.config().get("oc", {}).get("names", [])
    for s in C.sentences(ch.prose):
        if any(n in s for n in names) and SOFT.search(s) and not any(q in s for q in soft_ok):
            _flag(rep, ch, owed, f"SOFT {ch.name}: \"{s.strip()[:90]}\" (forced peace? message 49; list it as soft-ok with its reason if it is not)")


def style_gate(rep, ch, owed):
    paras = [p.strip() for p in re.split(r"\n\s*\n", ch.prose) if p.strip() and not p.strip().startswith("#")]
    short_q = [bool(re.fullmatch(r'["“][^"”]{1,140}["”][^"”]{0,40}', p)) and len(C.words(p)) <= 24 for p in paras]
    stacks = sum(1 for i in range(len(short_q) - 2) if short_q[i] and short_q[i + 1] and short_q[i + 2] and (i == 0 or not short_q[i - 1]))
    narr = re.sub(r'["“][^"”]*["”]', " ", ch.prose)
    excl = len(re.findall(r"[!?](?=\s|$)", narr))
    excl_rate = 1000.0 * excl / max(1, len(C.words(narr)))
    long_p = sum(1 for p in paras if not re.search(r'["“]', p) and len(C.sentences(p)) > 4)
    rate = long_p / max(1, len(paras))
    msg = f"STYLE {ch.name}: crowd stacks {stacks} · narrator !/? {excl} ({excl_rate:.1f} per 1000) · long paragraphs {long_p}/{len(paras)}"
    problems = []
    if stacks < 1:
        problems.append("no crowd stack")
    if excl_rate < 2.5:
        problems.append("narrator exclamations and questions under 2.5 per 1000 narration words (the canon narrator exclaims and asks)")
    if rate > 0.10:
        problems.append("over a tenth of paragraphs run past four sentences")
    if problems:
        _flag(rep, ch, owed, msg + " — " + "; ".join(problems) + " (canon style, rule 65, foundation/STYLE_CANON.md)")
    else:
        rep.ok(msg)


# ---- gate 44 (rule 66, message 53, M-38) -------------------------------------------------
# SOUL   the notes' '## Soul' section says what True Self Martial Spirit did in the chapter:
#        '- shown · A1..A5 or awakening or draw · "quote"' (verbatim from the prose) or
#        '- held · "quote" · <why it stayed in>'. At least one line; every 'shown' line names
#        an ability from foundation/MARTIAL_SOUL.md §10.2 (or the awakening, or drawing qi).
#        His words, message 53: "What you ever properly design his martial soul or show in fight"
SLINE = re.compile(r'^-\s*(shown|held)\s*·\s*(.*)$')
ABIL = re.compile(r'\b(A[1-5]|awakening|draw)\b')


def soul_gate(rep, ch):
    sec = re.search(r"(?ms)^## Soul\s*\n(.*?)(?=^## |\Z)", ch.meta)
    if not sec:
        rep.bad(f"{ch.name}: SOUL no '## Soul' section in the notes (gate 44, M-38: what did his martial soul do?)")
        return
    n = 0
    for line in sec.group(1).splitlines():
        m = SLINE.match(line.strip())
        if not m:
            continue
        n += 1
        kind, rest = m.groups()
        q = re.search(r'"([^"]+)"', rest)
        if not q or q.group(1) not in ch.prose:
            rep.bad(f"{ch.name}: SOUL {kind} line quote not verbatim in the prose: {rest[:80]}")
        if kind == "shown" and not ABIL.search(rest.split('"')[0]):
            rep.bad(f"{ch.name}: SOUL shown line names no ability (A1-A5, awakening, draw): {rest[:80]}")
        if kind == "held" and len(rest.split('"')[-1].strip(" ·")) < 8:
            rep.bad(f"{ch.name}: SOUL held line gives no reason: {rest[:80]}")
    if not n:
        rep.bad(f"{ch.name}: SOUL section has no shown/held line (gate 44)")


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
        owed = set(cfg.get("style", {}).get("voice_rewrite_owed", []))
        voice_gate(rep, ch, owed)
        style_gate(rep, ch, owed)
        soul_gate(rep, ch)
        if not lo <= w <= hi * 1.4:
            rep.warn(f"{ch.name}: {w} words, outside the natural band {lo}–{hi} (read it: was it cut short or padded?)")
    return rep


if __name__ == "__main__":
    C.cli(run)
