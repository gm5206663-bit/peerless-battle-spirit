#!/usr/bin/env python3
"""tools/voice_check.py — Layer 5: VOICE PROFILE (reported), gate 43 VOICE / SOFT / STYLE, gate 44 SOUL, gate 45 BUTTERFLY, gate 46 ENGINE and gate 48 INTEGRATE (enforced).

For each drafted chapter: words, median sentence length, dialogue share, and, once the
OC is configured, the spectator proxy: OC sentences with active verbs vs watcher verbs.
Numbers are for the cold read, never a verdict (F3). presence_audit.py uses spectator()
to test the footer's SPECTATOR TEST claim (E8).

WARN only when the chapter word count leaves the house band (config style.words_band),
because length is natural, not a quota.

Usage: python3 tools/voice_check.py [--quiet]
"""
import json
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
#        '- shown · A1..A8 or awakening or draw · "quote"' (verbatim from the prose) or
#        '- held · "quote" · <why it stayed in>'. At least one line; every 'shown' line names
#        an ability from foundation/MARTIAL_SOUL.md §10.2 (or the awakening, or drawing qi).
#        His words, message 53: "What you ever properly design his martial soul or show in fight"
SLINE = re.compile(r'^-\s*(shown|held)\s*·\s*(.*)$')
ABIL = re.compile(r'\b(A[1-8]|awakening|draw)\b')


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
            rep.bad(f"{ch.name}: SOUL shown line names no ability (A1-A8, awakening, draw): {rest[:80]}")
        if kind == "held" and len(rest.split('"')[-1].strip(" ·")) < 8:
            rep.bad(f"{ch.name}: SOUL held line gives no reason: {rest[:80]}")
    if not n:
        rep.bad(f"{ch.name}: SOUL section has no shown/held line (gate 44)")


# ---- gate 45 (rule 70, message 59, M-42) -------------------------------------------------
# BUTTERFLY  from config 'butterfly_pass_from' on, the notes carry '## Butterfly pass': for every
#        titled scene of the chapter at least one line
#        '- <Scene title> · canon: <the canon premise the scene inherits> · now: "quote"'
#        (the quote verbatim inside that scene, showing what the butterflies made of the premise)
#        or '- <Scene title> · kept · <why the premise still stands, after the butterflies>'.
#        His words, message 59: "This entire scene copy of canon and it's forced canon,
#        completely putting aside butterfly effects"
BLINE = re.compile(r'^-\s*(.+?)\s*·\s*(canon:|kept)\s*(.*)$')


def scenes(prose):
    parts = re.split(r"(?m)^## (.+)$", prose)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def butterfly_gate(rep, ch, start):
    if not start or ch.num < start:
        return
    sec = re.search(r"(?ms)^## Butterfly pass\s*\n(.*?)(?=^## |\Z)", ch.meta)
    if not sec:
        rep.bad(f"{ch.name}: BUTTERFLY no '## Butterfly pass' section in the notes (gate 45, M-42: forced canon?)")
        return
    sc = scenes(ch.prose)
    done = set()
    for line in sec.group(1).splitlines():
        m = BLINE.match(line.strip())
        if not m:
            continue
        title, kind, rest = m.groups()
        if title not in sc:
            rep.bad(f"{ch.name}: BUTTERFLY line names no scene of the chapter: {title[:60]}")
            continue
        if kind == "canon:":
            if " · now:" not in " " + rest and "· now:" not in rest:
                rep.bad(f"{ch.name}: BUTTERFLY '{title}' line has no 'now:' part")
                continue
            premise = rest.split("· now:")[0].strip()
            q = re.search(r'"([^"]+)"', rest.split("· now:")[-1])
            if len(premise) < 8:
                rep.bad(f"{ch.name}: BUTTERFLY '{title}' names no canon premise")
            if not q or q.group(1) not in sc[title]:
                rep.bad(f"{ch.name}: BUTTERFLY '{title}' quote not verbatim in that scene: {rest[-60:]}")
                continue
        elif len(rest.strip(" ·")) < 8:
            rep.bad(f"{ch.name}: BUTTERFLY '{title}' kept with no reason")
            continue
        done.add(title)
    for title in sc:
        if title not in done:
            rep.bad(f"{ch.name}: BUTTERFLY scene '{title}' has no butterfly line (gate 45: what did the butterflies change here?)")


# ENGINE  gate 46 (rule 71, M-46, foundation/CANON_ENGINE.md). From config 'engine_from' on, the
#        notes carry '## Engine': for every titled scene one line
#        '- <Scene> · cause: "q" · stakes: "q" · answer: "q" · inference: "q" · account: "q"'
#        with every quote verbatim inside that scene: the stated cause (L1), the stakes through
#        the ladder or in numbers (L2/L8), a party's answer with its reason (L3), the expectation
#        broken or the conclusion drawn (L4), the hero's accounting or declaration (L5/L6).
#        His words, message 66: "it's completely not canon style of writing, it's not how things work"
ENGINE_KEYS = ("cause", "stakes", "answer", "inference", "account")


def engine_gate(rep, ch, start, done=()):
    # 'engine_done' lists earlier chapters already rebuilt on the engine (rule 72, M-47: Chapter 01 forward)
    if ch.num not in done and (not start or ch.num < start):
        return
    sec = re.search(r"(?ms)^## Engine\s*\n(.*?)(?=^## |\Z)", ch.meta)
    if not sec:
        rep.bad(f"{ch.name}: ENGINE no '## Engine' section in the notes (gate 46, M-46: how does it work?)")
        return
    sc = scenes(ch.prose)
    done = set()
    for line in sec.group(1).splitlines():
        line = line.strip()
        if not line.startswith("- ") or " · cause:" not in line:
            continue
        title = line[2:].split(" · cause:")[0].strip()
        if title not in sc:
            rep.bad(f"{ch.name}: ENGINE line names no scene of the chapter: {title[:60]}")
            continue
        ok = True
        for k in ENGINE_KEYS:
            m = re.search(r"·\s*" + k + r':\s*"([^"]+)"', line)
            if not m:
                rep.bad(f"{ch.name}: ENGINE '{title}' has no {k} quote (L-law missing on the page?)")
                ok = False
            elif m.group(1) not in sc[title]:
                rep.bad(f"{ch.name}: ENGINE '{title}' {k} quote not verbatim in that scene: {m.group(1)[:60]}")
                ok = False
        if ok:
            done.add(title)
    for title in sc:
        if title not in done:
            rep.bad(f"{ch.name}: ENGINE scene '{title}' has no complete engine line (gate 46)")


# INTEGRATE gate 48 (rule 75, M-52). His words, message 75: "Adding and true' integration have big
#        difference ... what you doing is adding what you lacking is true' integration". From config
#        'integration_from' on (and for chapters in 'integration_done'), the notes carry '## Integration':
#        for every titled scene one line
#        '- <Scene> · premise: "q" · logic: "q" · interplay: "q" · ripple: "q"'
#        each quote verbatim in that scene: the premise as a world with Qin Yan in it makes it, a canon
#        character acting by his own logic on that changed premise, Qin Yan and another person playing off
#        each other (not side by side), and what carries on out of the scene.
#        ECHO: no two spoken lines in one scene share a run of six words (a move copied, not lived),
#        unless the notes list it: '- echo kept · "six words" · why: <the canon's own repetition>'.
INTEGRATION_KEYS = ("premise", "logic", "interplay", "ripple")
_RANKW = "first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|one|two|three|four|five|six|seven|eight|nine|ten"
CANON_TERM = re.compile(r"(?:(?:a|the)\s+)?(?:yellow|mystic|earth|heaven)\s+(?:" + _RANKW + r")\s+rank(?:\s+(?:beast|weapon|human))?(?:\s+martial\s+soul)?"
                        r"|(?:the\s+)?(?:" + _RANKW + r")\s+levels?\s+of\s+body\s+tempering"
                        r"|body\s+tempering\s+level\s+(?:" + _RANKW + r")")

# TURN (rule 81, M-60, message 92): a canon character finishes his line to Qin Nan and turns with
#        "And you." to give Qin Yan a copy of it; or Qin Yan is named as "the other"/"a second" of
#        something Qin Nan has. Every reaction to Qin Yan comes from that character's own logic about
#        what Qin Yan is to him, never as an appendix to Qin Nan's canon beat.
TURN_RX = [
    (re.compile(r'"And you[.,!]'), 'a speaker turns with "And you." to hand Qin Yan a copy of a line'),
    (re.compile(r"(?:eyes|gaze)\s+(?:moved|went|turned)\s+(?:to|on)\s+Qin Yan\.\s*\"", re.I), "a turn to Qin Yan straight into a matching line"),
    (re.compile(r"\b(?:the other|a second|the second) (?:purple|name|level eight)\b", re.I), "Qin Yan named as the second of something Qin Nan has"),
]


def turn_gate(rep, ch):
    for rx, why in TURN_RX:
        for m in rx.finditer(ch.prose):
            rep.bad(f"{ch.name}: TURN '{m.group(0)}' — {why} (rule 81, M-60)")


def integration_gate(rep, ch, start, done=()):
    if ch.num not in done and (not start or ch.num < start):
        return
    sc = scenes(ch.prose)
    secx = re.search(r"(?ms)^## Integration\s*\n(.*?)(?=^## |\Z)", ch.meta)
    kept = set(m.lower() for m in re.findall(r'^- echo kept · "([^"]+)" · why: \S', secx.group(1), re.M)) if secx else set()
    for title, body in sc.items():
        quotes = [q for q in re.findall(r'"([^"]+)"', body)]
        seen = {}
        for i, q in enumerate(quotes):
            # canon's own names for ranks and realms repeat in every crowd (message 77): they break a run, never make one
            segs = CANON_TERM.split(q.lower())
            hit = False
            for seg in segs:
                w = re.findall(r"[a-z']+", seg or "")
                for j in range(len(w) - 5):
                    sh = " ".join(w[j:j + 6])
                    if sh in seen and seen[sh] != i and sh not in kept:
                        rep.bad(f"{ch.name}: ECHO '{title}': two spoken lines share \"{sh}\" (a move copied, not lived; rule 75)")
                        hit = True
                        break
                    seen.setdefault(sh, i)
                if hit:
                    break
    sec = re.search(r"(?ms)^## Integration\s*\n(.*?)(?=^## |\Z)", ch.meta)
    if not sec:
        rep.bad(f"{ch.name}: INTEGRATE no '## Integration' section in the notes (gate 48, M-52: added or integrated?)")
        return
    ok_titles = set()
    for line in sec.group(1).splitlines():
        line = line.strip()
        if not line.startswith("- ") or " · premise:" not in line:
            continue
        title = line[2:].split(" · premise:")[0].strip()
        if title not in sc:
            rep.bad(f"{ch.name}: INTEGRATE line names no scene of the chapter: {title[:60]}")
            continue
        ok = True
        for k in INTEGRATION_KEYS:
            m = re.search(r"·\s*" + k + r':\s*"([^"]+)"', line)
            if not m:
                rep.bad(f"{ch.name}: INTEGRATE '{title}' has no {k} quote")
                ok = False
            elif m.group(1) not in sc[title]:
                rep.bad(f"{ch.name}: INTEGRATE '{title}' {k} quote not verbatim in that scene: {m.group(1)[:60]}")
                ok = False
        if ok:
            ok_titles.add(title)
    for title in sc:
        if title not in ok_titles:
            rep.bad(f"{ch.name}: INTEGRATE scene '{title}' has no complete integration line (gate 48)")


KEEP_FILE = "canon/kept_lines.json"


def keep_gate(rep, ch):
    """Gate 47 (rule 73, M-48): a rebuild never drops a corrected line silently.
    Every spoken line recorded in canon/kept_lines.json for this chapter must still stand in
    the prose, or be listed under '## Retired lines' in the notes as `- "quote" · why: <reason>`."""
    path = C.root() / KEEP_FILE
    if not path.exists():
        return
    kept = json.loads(path.read_text(encoding="utf-8")).get("Chapter_%02d" % ch.num, [])
    if not kept:
        return
    notes = ch.meta
    retired = {}
    m = re.search(r"(?ms)^## Retired lines\n(.*?)(?=^## |\Z)", notes)
    if m:
        for q, why in re.findall(r'^- "(.+?)" · why: (.+)$', m.group(1), re.M):
            retired[q] = why.strip()
    for q in kept:
        if q in ch.prose:
            continue
        if retired.get(q):
            continue
        rep.bad(f"{ch.name}: KEEP corrected line dropped with no recorded reason (gate 47, M-48): \"{q[:70]}\"")



# HAND gate 50 (rule 77, M-55). His words, message 77: "Well needed canon style not your nonsense, your
#        original is tooo bad seriously tooo bad, you should learn from canon". The novel uses plain "like"
#        similes; it never writes "the way a ... / , the way he ..." (canon/CANON_HAND.md). A "the way" simile
#        in prose FAILS. Quips, withheld lines and literary images are measured by the sheet, not a pattern.
HAND_SIMILE = re.compile(r"(?:,\s+the way (?!of\b|to\b|back\b|home\b|out\b|down\b|up\b|in\b|there\b|here\b)\w+"
                         r"|\bthe way (?:a|an|any|one|men|people|someone)\s)", re.I)


def hand_gate(rep, ch):
    for para in ch.prose.split("\n"):
        m = HAND_SIMILE.search(para)
        if m:
            i = m.start()
            rep.bad(f"{ch.name}: HAND a \"the way\" simile, not the novel's hand (gate 50, M-55): ...{para[max(0, i - 50):i + 50]}...")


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
        butterfly_gate(rep, ch, cfg.get("butterfly_pass_from"))
        engine_gate(rep, ch, cfg.get("engine_from"), set(cfg.get("engine_done", [])))
        integration_gate(rep, ch, cfg.get("integration_from"), set(cfg.get("integration_done", [])))
        turn_gate(rep, ch)
        keep_gate(rep, ch)
        hand_gate(rep, ch)
        if not lo <= w <= hi * 1.4:
            rep.warn(f"{ch.name}: {w} words, outside the natural band {lo}–{hi} (read it: was it cut short or padded?)")
    return rep


if __name__ == "__main__":
    C.cli(run)
