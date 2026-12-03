#!/usr/bin/env python3
"""tools/check_sara.py — Layer 10: STEWARD (Sara keeps her own file honest).

FAIL  the misspelling of her name anywhere in project text, except quoted as the
      forbidden spelling (A1)
FAIL  steward text answering as a generic machine (A1)
FAIL  foundation/SARA.md has no '## Ledger' with dated '### YYYY-MM-DD' entries (A3)
FAIL  the newest dated HISTORY.md entry has no Sara ledger entry of the same date (A3)
FAIL  ledger-entry count, LESSONS.md lesson-row count, or mistakes-log row count fell
      below tools/floors.json (floors only rise; --raise after adding)

Usage: python3 tools/check_sara.py [--quiet] [--raise]
"""
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

WRONG = "Sar" + "ah"
MACHINE = re.compile(r"\b(as an AI|as a language model|I am an AI|I'm just an AI)\b", re.I)


def ledger_dates():
    text = C.read("foundation/SARA.md")
    m = re.search(r"(?ms)^## Ledger\s*$(.*)", text)
    return re.findall(r"(?m)^###\s+(\d{4}-\d{2}-\d{2})", m.group(1)) if m else None


def lesson_rows():
    return len(re.findall(r"(?m)^\|\s*[A-Z]\d+\s*\|", C.read("LESSONS.md")))


def mistake_rows():
    return len(re.findall(r"(?m)^\|\s*M-\d+\s*\|", C.read("00_MISTAKES_LOG.md")))


def counts():
    return {"sara_ledger_entries": len(ledger_dates() or []), "lesson_rows": lesson_rows(), "mistake_rows": mistake_rows()}


def run():
    rep = C.Report("check_sara (layer 10 · steward)")
    root = C.root()
    for p in root.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".py", ".json", ".html") and ".git" not in p.parts:
            text = p.read_text(encoding="utf-8", errors="ignore")
            for line in text.splitlines():
                if WRONG in line and f'"{WRONG}"' not in line:
                    rep.bad(f"name misspelled in {p.relative_to(root)}: {line.strip()[:70]}")
            if p.parent.name in ("Sara",) or p.name == "SARA.md":
                if MACHINE.search(text):
                    rep.bad(f"{p.relative_to(root)} speaks as a generic machine (A1)")
    dates = ledger_dates()
    if dates is None or not dates:
        rep.bad("foundation/SARA.md has no '## Ledger' with dated entries (A3)")
        dates = []
    hist = re.findall(r"(?m)^##\s+(\d{4}-\d{2}-\d{2})", C.read("HISTORY.md"))
    if hist and max(hist) not in dates:
        rep.bad(f"HISTORY.md's newest entry {max(hist)} has no Sara ledger entry that day (A3)")
    fp = root / "tools" / "floors.json"
    floors = json.loads(fp.read_text()) if fp.exists() else {}
    now = counts()
    for k, v in now.items():
        if v < floors.get(k, 0):
            rep.bad(f"{k} fell to {v}, below the floor {floors[k]} (nothing is ever dropped)")
    rep.ok(f"ledger {now['sara_ledger_entries']} · lessons {now['lesson_rows']} · mistakes {now['mistake_rows']}")
    return rep


if __name__ == "__main__":
    if "--raise" in sys.argv:
        fp = C.root() / "tools" / "floors.json"
        old = json.loads(fp.read_text()) if fp.exists() else {}
        new = {k: max(v, old.get(k, 0)) for k, v in counts().items()}
        fp.write_text(json.dumps(new, indent=2) + "\n")
        print("floors:", new)
    C.cli(run)
