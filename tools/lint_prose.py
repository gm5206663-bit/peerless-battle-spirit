#!/usr/bin/env python3
"""tools/lint_prose.py — Layer 4: PROSE LINT (zero-tolerance locks plus rot detectors).

Reads PROSE only; the card and footer are excluded. A FAIL is grep-able and needs no
judgment. A WARN is a smell to read, not a verdict.

FAIL
  LOCKS       config "locks" regexes: banned cliffs, defensive narration, absolutes,
              false realms from other genres, game words, ceilings (F5 F6 F11 E5 L6)
  CONFESSION  a sentence ABOUT the OC's absence (E9)
  SENTIENT    a non-sentient force (config "sentient_subjects_forbidden") speaking or
              deciding: the God of War soul is not a voice in the head (E16)
  LECTURE     a character reciting the instruction sheet (config "lecture_fingerprints") (B9)
  WITHDRAWN   the claim text of a withdrawn/rejected row appearing in prose (G7)
  DUPLICATE   the same long sentence twice in one chapter (the seam of a two-pass build, F1)
  CANON COPY  12 consecutive words shared with canon text in canon/excerpts/ (C14)
  OPENING     the OC is named in the chapter's first style.opening_oc_free_words words:
              a chapter opens the way the canon opens (world, place, time, the canon
              event), and the OC enters inside it (rule 49, M-16)
  POETIC      config "poetic_fingerprints": literary figures the canon never uses (rule 47, F21)
  HOUSE       config "house_words" in config "canon_terms_files": the OC design files speak only the
              canon's words; no Orders, tiers, 0-10 states, "substrate", "Maturity", and no withdrawn
              non-canon gift (rule 54, message 29: "use canon accordingly"). Blockquotes (his words)
              and lines that record a withdrawal or a rejected wording (M-22, M-24) are skipped.
  CHINESE     no Chinese character in any project file (.md, .json, .py, .html): every term, name
              and quote is written in English (rule 55, message 30: "translate them all into English").
  MODERN      config "modern_words": modern words, units, clock time and idioms the canon world
              does not have, in narration and dialogue alike (rule 53, message 28: "don't use
              morden style or anything, use canon style")
  FIGURATIVE  similes and impressions (style.figurative_markers) in narration above
              style.figurative_per_1000_fail: the canon's plain rate (rule 47, M-15)
WARN
  CAMERA      screen words in prose (config style.camera_words) (F8)
  NEGATION    "not / never / no" density above style.negation_per_1000_warn (F9)
  WEIGHT      a rank, realm or feat on the page without the reactions and consequences the canon gives
              its own parallels (config weight_rules; rule 56, message 32: "like joke, like he go back to normal")
  SUMMARY     time-skip summary markers where a scene was owed (F4)
  LONG        a sentence longer than style.sentence_cap words (F3)
  ATTRIB      one dialogue tag repeated above style.attribution_repeat_warn (F10)

Usage: python3 tools/lint_prose.py [--quiet]
"""
import collections
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402


def unquoted(text):
    return re.sub(r"[\"“][^\"”]*[\"”]", " ", text)


def ngrams(text, n=12):
    w = [x.lower() for x in C.words(text)]
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def canon_grams():
    d = C.root() / "canon" / "excerpts"
    out = set()
    if d.is_dir():
        for p in d.glob("*.txt"):
            out |= ngrams(p.read_text(encoding="utf-8"))
    return out


def run():
    rep = C.Report("lint_prose (layer 4 · prose)")
    cfg = C.config()
    style = cfg.get("style", {})
    locks = [(re.compile(l["pattern"], re.I), l["reason"]) for l in cfg.get("locks", [])]
    conf = [re.compile(p, re.I) for p in cfg.get("confession_patterns", [])]
    lect = [re.compile(p, re.I) for p in cfg.get("lecture_fingerprints", [])]
    subs = cfg.get("sentient_subjects_forbidden", [])
    sent_rx = [re.compile(r"\b(the )?" + re.escape(s) + r"\b[^.?!\n]{0,20}\b(said|says|whispered|told|decided|chose|warned|spoke|urged|commanded|wanted)\b", re.I) for s in subs]
    withdrawn = [r.get("claim", "") for r in C.fact_rows().values() if r.get("grade") in ("withdrawn", "rejected") and len(r.get("claim", "")) > 25]
    cg = canon_grams()
    poetic = [(re.compile(l["pattern"], re.I), l["reason"]) for l in cfg.get("poetic_fingerprints", [])]
    fig_rx = re.compile(style["figurative_markers"], re.I) if style.get("figurative_markers") else None
    for ch in C.chapters(include_skeletons=False):
        prose = ch.prose
        narr = unquoted(prose)
        for rx, why in locks:
            m = rx.search(prose)
            if m:
                rep.bad(f"LOCKS {ch.name}: '{m.group(0)}' — {why}")
        for rx in conf:
            m = rx.search(prose)
            if m:
                rep.bad(f"CONFESSION {ch.name}: '{m.group(0)}' (E9: show presence, never confess absence)")
        for rx in sent_rx:
            m = rx.search(narr)
            if m:
                rep.bad(f"SENTIENT {ch.name}: '{m.group(0)}' (E16)")
        for rx in lect:
            m = rx.search(prose)
            if m:
                rep.bad(f"LECTURE {ch.name}: '{m.group(0)}' (B9)")
        for claim in withdrawn:
            if claim.lower() in prose.lower():
                rep.bad(f"WITHDRAWN {ch.name}: prose repeats a withdrawn claim: {claim[:60]}…")
        seen = collections.Counter(re.sub(r"[\"“”'’\s]+", " ", s).strip(" .") for s in C.sentences(prose) if len(C.words(s)) >= 12)
        for s, n in seen.items():
            if n > 1:
                rep.bad(f"DUPLICATE {ch.name}: sentence appears {n}× — '{s[:60]}…' (F1)")
        if cg:
            hit = ngrams(prose) & cg
            if hit:
                rep.bad(f"CANON COPY {ch.name}: {len(hit)} 12-word run(s) shared with canon text, e.g. '{sorted(hit)[0]}' (C14)")
        head_words = C.words(re.sub(r"(?m)^## [^\n]*$", "", ch.prose))[:style.get("opening_oc_free_words", 60)]
        opening = " ".join(head_words)
        for nm in cfg.get("oc", {}).get("opening_probes", cfg.get("oc", {}).get("names", [])):
            if re.search(r"\b" + re.escape(nm) + r"\b", opening):
                rep.bad(f"OPENING {ch.name}: the OC '{nm}' appears in the first {len(head_words)} words; open the way the canon opens and let him enter inside the scene (rule 49)")
                break
        for rx, why in poetic:
            m = rx.search(prose)
            if m:
                rep.bad(f"POETIC {ch.name}: '{m.group(0)}' — {why}")
        for l in cfg.get("modern_words", []):
            for m in re.finditer(l["pattern"], prose, re.I):
                rep.bad(f"MODERN {ch.name}: '{m.group(0)}' — {l['reason']} (rule 53)")
        for w in cfg.get("weight_rules", []):
            if w.get("chapter") and w["chapter"] not in ch.name:
                continue
            if re.search(w["trigger"], prose, re.I):
                missing = [r for r in w.get("requires_all", []) if not re.search(r, prose, re.I)]
                if missing:
                    rep.bad(f"WEIGHT {ch.name}: '{w['trigger']}' is on the page without its canon weight: missing {missing} — {w['reason']} (rule 56)")
        nwn = max(1, len(C.words(narr)))
        figs = fig_rx.findall(narr) if fig_rx else []
        rate = len(figs) * 1000 / nwn
        if fig_rx and rate > style.get("figurative_per_1000_fail", 3.0):
            rep.bad(f"FIGURATIVE {ch.name}: {len(figs)} similes/impressions, {rate:.1f} per 1000 narration words (cap {style.get('figurative_per_1000_fail', 3.0)}; canon style, rule 47)")
        low = narr.lower()
        for w in style.get("camera_words", []):
            if w.lower() in low:
                rep.warn(f"CAMERA {ch.name}: '{w}' (F8)")
        nw = max(1, len(C.words(narr)))
        neg = len(re.findall(r"\b(not|never|no|n't)\b", narr, re.I)) * 1000 / nw
        if neg > style.get("negation_per_1000_warn", 14):
            rep.warn(f"NEGATION {ch.name}: {neg:.1f} per 1000 words (F9)")
        for w in style.get("summary_markers", []):
            if w.lower() in low:
                rep.warn(f"SUMMARY {ch.name}: '{w}' — was a scene owed? (F4)")
        cap = style.get("sentence_cap", 70)
        for s in C.sentences(prose):
            if len(C.words(s)) > cap:
                rep.warn(f"LONG {ch.name}: {len(C.words(s))}-word sentence '{s[:50]}…' (F3)")
        tags = collections.Counter(re.findall(r"\b(\w+) (said|asked|replied)\b", prose))
        for (who, verb), n in tags.items():
            if n > style.get("attribution_repeat_warn", 8):
                rep.warn(f"ATTRIB {ch.name}: '{who} {verb}' ×{n} (F10)")
        rep.ok(f"{ch.name} linted")
    han = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+")
    root = C.root() if hasattr(C, "root") else C.ROOT
    for f in sorted(root.rglob("*")):
        if not f.is_file() or f.suffix not in (".md", ".json", ".py", ".html", ".txt") or "__pycache__" in f.parts:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except Exception:
            continue
        verbatim = f.name == "00_USER_INSTRUCTIONS_LOG.md"
        for n, line in enumerate(text.split("\n"), 1):
            if verbatim and line.startswith('"'):
                continue  # his own words, kept exactly (rule: note every user word verbatim)
            m = han.search(line)
            if m:
                rep.bad(f"CHINESE {f.relative_to(root)}:{n}: '{m.group(0)}' — write it in English (rule 55)")
                break
    house = [(re.compile(l["pattern"], re.I), l["reason"]) for l in cfg.get("house_words", [])]
    for f in cfg.get("canon_terms_files", []):
        try:
            text = C.read(f)
        except Exception:
            continue
        for n, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith(">") or re.search(r"withdrawn|M-22|M-24|removed", line, re.I):
                continue
            for rx, why in house:
                m = rx.search(line)
                if m:
                    rep.bad(f"HOUSE {f}:{n}: '{m.group(0)}' — {why} (rule 54)")
    return rep


if __name__ == "__main__":
    C.cli(run)
