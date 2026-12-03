#!/usr/bin/env python3
"""tools/brief.py — the NEXT-CHAPTER COCKPIT and USE-EVERYTHING BOARD.

Run before drafting. Prints (with --write, saves to Sara/BRIEF_NEXT.md, private and
unsealed) what the next chapter must answer, derived fresh from the files, never from
memory (C1, G5).
  1 position   newest chapter, status, CANON BASE; the next number
  2 blockers   OPEN-NN still awaiting the author · open PROBLEMS rows (BLOCK first)
  3 state      the derived current state: start from what the OC has already become
  4 owed       deferred source beats not yet dramatised
  5 threads    active and held divergences; storms
  6 world      world pressure: entities whose silence needs a decision
  7 board      every named skill, ensemble member, appearance probe and state line
  8 secrets    who must not learn what, in the next chapter
  9 cliff      the last two chapter endings by kind, so the next one rotates (F12)

Usage: python3 tools/brief.py [--write]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import state  # noqa: E402
import world_tick  # noqa: E402
import coverage_check  # noqa: E402
import divergence_engine  # noqa: E402
import knowledge_check  # noqa: E402


def cliff_kind(text):
    tail = text.strip()[-400:].lower()
    if "?" in tail[-120:]:
        return "question"
    if re.search(r"[\"”]\s*$", tail):
        return "line"
    if re.search(r"\b(blood|blade|struck|fell|scream)", tail):
        return "danger"
    return "image"


def build():
    out = ["# BRIEF — next chapter", ""]
    chs = C.chapters()
    last = chs[-1] if chs else None
    out += ["## 1 Position", f"- newest: {last.name if last else 'none'} ({last.status if last else '—'}) · CANON BASE: {last.card.get('CANON BASE', '—') if last else '—'}",
            f"- next: Chapter {((last.num if last else 0) + (0 if last and last.is_skeleton else 1)):02d}", ""]
    out.append("## 2 Blockers")
    for k, v in C.opens().items():
        if not v.startswith("RESOLVED"):
            out.append(f"- {k} [{v}]")
    for p in sorted(C.problems(), key=lambda r: r[1] != "BLOCK"):
        if p[2].upper() not in ("VERIFIED", "CLOSED"):
            out.append(f"- {p[0]} {p[1]} {p[2]}: {p[3]}")
    out += ["", "## 3 Derived state"] + ([f"- {k}: {v}" for k, v in state.current().items()] or ["- (no drafted chapter yet)"])
    out += ["", "## 4 Owed beats"]
    owed = [f"- Ch{c.num:02d}: {r[0]} ({r[2]})" for c in C.chapters(False) for r in (coverage_check.inventory(c.num) or []) if len(r) > 1 and r[1] == "deferred"]
    out += owed or ["- none"]
    out += ["", "## 5 Threads"]
    out += [f"- {r[0]} {r[1]}/{r[2]}: {r[3]}" for r in (divergence_engine.ledger() or []) if len(r) > 2 and r[2].upper() in ("ACTIVE", "HELD")] or ["- none"]
    out += ["", "## 6 World pressure"]
    out += [f"- {e} {n}: silent {g} — {m}" for e, n, g, m in world_tick.pressure()] or ["- none"]
    cfg = C.config()
    out += ["", "## 7 Use-everything board"]
    for s in cfg.get("skills", []):
        out.append(f"- skill: {s['name']} (window {s.get('window')})")
    for e in cfg.get("ensemble", []):
        out.append(f"- person: {e['name']} (window {e.get('window')})")
    for s in cfg.get("state_lines", []):
        out.append(f"- state line: {s['name'] if isinstance(s, dict) else s}")
    out += ["", "## 8 Secrets in play"]
    out += [f"- {r[0]} {r[1]} — must not know: {r[5]}" for r in (knowledge_check.ledger() or []) if len(r) > 5 and r[5] not in ("—", "")] or ["- none"]
    out += ["", "## 9 Cliff rotation"]
    out += [f"- {c.name}: {cliff_kind(c.prose)}" for c in C.chapters(False)[-2:]] or ["- no endings yet"]
    return "\n".join(out) + "\n"


def main():
    text = build()
    print(text)
    if "--write" in sys.argv:
        p = C.root() / "Sara" / "BRIEF_NEXT.md"
        p.parent.mkdir(exist_ok=True)
        p.write_text("**Owns: the generated pre-chapter brief (private, regenerated each session).**\n\n" + text, encoding="utf-8")
        print("wrote Sara/BRIEF_NEXT.md")


if __name__ == "__main__":
    main()
