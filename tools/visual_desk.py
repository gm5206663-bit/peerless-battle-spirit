#!/usr/bin/env python3
"""tools/visual_desk.py — Layer 18: VISUAL DESK (donghua looks, observed, never invented).

Learned from the Senior Brother studio: gather visual evidence, design originals
separately, judge the prose against both. No media is ever stored in the project.
Registry: canon/visual_registry.json
  {"references": [{"id": "V-001", "subject": "...", "kind": "donghua_still|donghua_sequence|
     manhua_panel|original_au", "url": "...", "locator": "...", "observed": "...",
     "not_established": "...", "identity_corroborated": bool, "era_corroborated": bool}],
   "reviews": [{"chapter": "Chapter_01.md", "quote": "...", "ref": "V-001", "verdict": "pending|met|missed"}]}
  REFS    every reference has id/subject/kind/observed; source kinds carry a url and
          'not_established'; original_au carries NO url (an original is never passed off as a frame)
  SEQ     a donghua_sequence names a locator (episode + time); no invented timestamps
  REVIEW  a review quote occurs verbatim in that chapter; its ref exists
  SEEN    every subject in config 'visual_subjects' that a chapter shows (a probe in its
          prose) has at least one 'met' review for that chapter citing one of the subject's
          V-rows: the place, person or soul is described from its source look, not named
          bare (rule 51, M-19: "Suddenly a tiger's roar came out of him?")
  TRACE   "describe what is" (rule 52, M-20): every prose sentence holding a look word
          (config style.look_words: colours and sizes) contains a phrase listed in the
          chapter notes' '## Looks', each listed phrase stands verbatim in the prose, and
          each names a real source: 'novel ch.N <the novel's words>', 'manhua chN pM' (a
          page recorded in canon/MANHUA_COVERAGE_*.md), a V-### row that exists, a
          foundation/<FILE>.md that exists, or 'reaction' (a face, eyes, neck or a whole crowd
          side changing colour with feeling: the canon narrator writes these everywhere,
          message 49, rule 65). A look nobody can source is invention, and fails.
  MEDIA   no image/video files anywhere in the project tree (references are text only;
          pictures live on Drive, never in the workshop: USER rule 36, M-13)
Also writes canon/VISUAL_REVIEW.md with --write.

Usage: python3 tools/visual_desk.py [--quiet] [--write]
"""
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

KINDS = {"donghua_still", "donghua_sequence", "manhua_panel", "original_au"}
MEDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".mkv", ".webm", ".mov", ".avi"}


def registry():
    p = C.root() / "canon" / "visual_registry.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def run():
    rep = C.Report("visual_desk (layer 18 · visual)")
    reg = registry()
    if reg is None:
        rep.bad("canon/visual_registry.json missing")
        return rep
    ids = set()
    for r in reg.get("references", []):
        rid = r.get("id", "?")
        ids.add(rid)
        for k in ("id", "subject", "kind", "observed"):
            if not r.get(k):
                rep.bad(f"REFS {rid} missing {k}")
        if r.get("kind") not in KINDS:
            rep.bad(f"REFS {rid} unknown kind {r.get('kind')!r}")
        elif r["kind"] == "original_au":
            if r.get("url"):
                rep.bad(f"REFS {rid} is an original design but carries a source url")
            if r.get("file"):
                rep.bad(f"REFS {rid} names a picture file; pictures never live in the workshop (USER rule 36, M-13)")
        else:
            if not r.get("url") or not r.get("not_established"):
                rep.bad(f"REFS {rid} source reference needs url and not_established")
            if r["kind"] == "donghua_sequence" and not r.get("locator"):
                rep.bad(f"SEQ {rid} sequence has no locator")
        rep.ok(f"{rid} {r.get('kind')}")
    chs = {c.name: c for c in C.chapters()}
    for v in reg.get("reviews", []):
        ch = chs.get(v.get("chapter"))
        if not ch or v.get("quote", "") not in ch.prose:
            rep.bad(f"REVIEW quote not found verbatim in {v.get('chapter')}: {v.get('quote', '')[:40]}")
        if v.get("ref") not in ids:
            rep.bad(f"REVIEW cites unknown reference {v.get('ref')}")
    subjects = C.config().get("visual_subjects", [])
    for ch in C.chapters(include_skeletons=False):
        met = {v.get("ref") for v in reg.get("reviews", []) if v.get("chapter") == ch.name and v.get("verdict") == "met"}
        for sj in subjects:
            if any(pr in ch.prose for pr in sj.get("probes", [])):
                if not met & set(sj.get("refs", [])):
                    rep.bad(f"SEEN {ch.name} shows {sj.get('name')} but no 'met' review ties its description to {', '.join(sj.get('refs', []))} (rule 51)")
                else:
                    rep.ok(f"SEEN {ch.name}: {sj.get('name')}")
    trace(rep, ids)
    for p in C.root().rglob("*"):
        if p.suffix.lower() in MEDIA and ".git" not in p.parts:
            rep.bad(f"MEDIA {p.relative_to(C.root())} — references are text; delete media after inspection")
    return rep


LOOK_LINE = re.compile(r'^- "(.+?)" · (.+)$')


def manhua_pages():
    pages, ch = set(), None
    lines = []
    for p in sorted((C.root() / "canon").glob("MANHUA_COVERAGE_*.md")):
        lines += p.read_text(encoding="utf-8").splitlines()
    for line in lines:
        m = re.match(r"## Ch(\d+)", line)
        if m:
            ch = int(m.group(1))
            continue
        m = re.match(r"- p(\d+)(?:[–-](\d+))?", line)
        if m and ch:
            a = int(m.group(1)); b = int(m.group(2) or a)
            for n in range(a, b + 1):
                pages.add((ch, n))
    return pages


def source_ok(src, ids, pages):
    """Every cited part of a source line must be real; at least one part must be given."""
    found = False
    for m in re.finditer(r"manhua ch(\d+) p(\d+)(?:[–-](\d+))?((?:[,;] ?(?:ch\d+ )?p\d+(?:[–-]\d+)?)*)", src):
        found = True
        ch = int(m.group(1))
        spans = [(int(m.group(2)), int(m.group(3) or m.group(2)))]
        for extra in re.finditer(r"(?:ch(\d+) )?p(\d+)(?:[–-](\d+))?", m.group(4) or ""):
            if extra.group(1):
                ch = int(extra.group(1))
            spans.append((int(extra.group(2)), int(extra.group(3) or extra.group(2))))
            spans[-1] = spans[-1] + (ch,)
        for sp in spans:
            c = sp[2] if len(sp) == 3 else int(m.group(1))
            for n in range(sp[0], sp[1] + 1):
                if (c, n) not in pages:
                    return False, f"manhua ch{c} p{n} is not a recorded page"
    for m in re.finditer(r"\bV-\d{3}\b", src):
        found = True
        if m.group(0) not in ids:
            return False, f"{m.group(0)} is not a visual row"
    for m in re.finditer(r"foundation/([A-Za-z_]+\.md)", src):
        found = True
        if not (C.root() / "foundation" / m.group(1)).exists():
            return False, f"foundation/{m.group(1)} does not exist"
    if re.search(r"novel ch\.\d+ \S", src):
        found = True
    if src.strip() == "reaction":
        found = True
    return found, "" if found else "no recognised source"


def trace(rep, ids):
    words = C.config().get("style", {}).get("look_words", [])
    if not words:
        return
    rx = re.compile(r"\b(" + "|".join(re.escape(w) for w in words) + r")\b")
    pages = manhua_pages()
    for ch in C.chapters(include_skeletons=False):
        sec = re.search(r"^## Looks\s*\n(.*?)(?=^## |\Z)", ch.meta, re.S | re.M)
        lines = []
        for line in (sec.group(1).splitlines() if sec else []):
            m = LOOK_LINE.match(line.strip())
            if m:
                lines.append((m.group(1), m.group(2)))
        bad = 0
        for phrase, src in lines:
            if phrase not in ch.prose:
                rep.bad(f"TRACE {ch.name}: Looks phrase not in the prose: \"{phrase[:50]}\"")
                bad += 1
            ok, why = source_ok(src, ids, pages)
            if not ok:
                rep.bad(f"TRACE {ch.name}: \"{phrase[:40]}\" has a bad source ({why})")
                bad += 1
            if src.strip() == "reaction" and not re.search(r"\b(face|faces|eyes|ears|cheeks|neck|side|lips)\b", phrase):
                rep.bad(f"TRACE {ch.name}: 'reaction' is only for people's faces, eyes, necks or a crowd side changing with feeling: \"{phrase[:40]}\"")
                bad += 1
        phrases = [p for p, _ in lines]
        for sent in C.sentences(ch.prose):
            if rx.search(sent) and not any(p in sent for p in phrases):
                rep.bad(f"TRACE {ch.name}: unsourced look (rule 52, \"describe what is\"): \"{sent.strip()[:90]}\"")
                bad += 1
        if not bad:
            rep.ok(f"TRACE {ch.name}: {len(lines)} looks, every one sourced")


def write_review():
    reg = registry() or {}
    out = ["# VISUAL REVIEW — generated by tools/visual_desk.py --write", "",
           "**Owns: the generated list of visual references and prose reviews. Do not edit by hand; edit `canon/visual_registry.json` and regenerate.**", "",
           "## References", "", "| ID | Subject | Kind | Observed | Not established |", "|---|---|---|---|---|"]
    for r in reg.get("references", []):
        out.append(f"| {r.get('id')} | {r.get('subject')} | {r.get('kind')} | {r.get('observed')} | {r.get('not_established', '—')} |")
    out += ["", "## Prose reviews", "", "| Chapter | Quote | Ref | Verdict |", "|---|---|---|---|"]
    for v in reg.get("reviews", []):
        out.append(f"| {v.get('chapter')} | {v.get('quote')} | {v.get('ref')} | {v.get('verdict')} |")
    if not reg.get("reviews"):
        out.append("| — | no prose drafted yet | — | — |")
    (C.root() / "canon" / "VISUAL_REVIEW.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote canon/VISUAL_REVIEW.md")


if __name__ == "__main__":
    if "--write" in sys.argv:
        write_review()
    C.cli(run)
