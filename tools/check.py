#!/usr/bin/env python3
"""tools/check.py — Layer 1: THE GATE (structure, citations, ownership, acceptance).

The mechanical part of RULES §1:
  CARD       every chapter has a ```card with STATUS and CANON BASE (gate 1); a
             non-skeleton chapter also declares EVIDENCE, WITNESS, STAGING, OC PRESENT (gate 6)
  WITNESS    every W-NN on a card exists in canon/facts.json (C2)
  CITATIONS  every C###/O### a chapter cites exists (G6)
  WITHDRAWN  no chapter cites a withdrawn or rejected row (G7)
  FACTS      each row is well-formed: known witness, known grade, existing owner file;
             an authored row (O###) names its ruling (B1, C12)
  OWNERS     every living .md says what it owns in its first lines (G10)
  MAP        README.md names every top-level file and folder and every tool (I5)
  OC NAMES   no OC name appears in a chapter before foundation/OC.md places the OC (B2)
  ACCEPTED   an accepted chapter's body still matches chapters/ACCEPTED.json unless a
             REVISION_*.md names it (G8: an accepted hash is evidence of a reading)

Usage: python3 tools/check.py [--quiet]
"""
import hashlib
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

GRADES = {"verified", "provisional", "contested", "withdrawn", "rejected"}
LIVING_SKIP = re.compile(r"(^|/)(Sara|\.git)/|_\d{4}-\d{2}-\d{2}\.md$")


def body_hash(ch):
    return hashlib.sha256((ch.prose + ch.footer).encode("utf-8")).hexdigest()


def run():
    rep = C.Report("check (layer 1 · the gate)")
    root = C.root()
    rows = C.fact_rows()
    wits = C.witnesses()

    # FACTS
    if not (root / "canon" / "facts.json").exists():
        rep.bad("FACTS canon/facts.json missing")
    for rid, r in rows.items():
        for w in [x.strip() for x in str(r.get("witness", "")).split(",") if x.strip()]:
            if w not in wits:
                rep.bad(f"FACTS {rid} names unknown witness {w}")
        if r.get("grade") not in GRADES:
            rep.bad(f"FACTS {rid} has unknown grade {r.get('grade')!r}")
        own = r.get("owner", "")
        if own and not (root / own).exists():
            rep.bad(f"FACTS {rid} owner file {own} does not exist")
        if rid.startswith("O") and not re.search(r"OPEN-\d{2}|USER-CONFIRMED", str(r.get("ruling", ""))):
            rep.bad(f"FACTS {rid} is authored but names no ruling (OPEN-NN / USER-CONFIRMED)")
    if rows:
        rep.ok(f"{len(rows)} fact rows well-formed")

    # DRIVE-ONLY: old versions and archives live on Drive, never in the workshop (M-06)
    for p in root.iterdir():
        if p.is_dir() and p.name.lower() in ("archive", "archives", "backup", "backups", "old"):
            rep.bad(f"DRIVE-ONLY {p.name}/ is in the workshop; archives live on Drive only (USER rule 10, M-06)")

    # OWNERS
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root).as_posix()
        if LIVING_SKIP.search(rel) or rel.startswith("chapters/") or rel.startswith("00_"):
            continue
        head = "\n".join(p.read_text(encoding="utf-8").splitlines()[:6])
        if "Owns:" not in head:
            rep.bad(f"OWNERS {rel} does not say what it owns in its first lines")

    # MAP
    readme = C.read("README.md")
    for p in sorted(root.iterdir()):
        if p.name.startswith(".") and p.name != ".gitignore":
            continue
        if p.name in ("__pycache__",):
            continue
        if p.name not in readme:
            rep.bad(f"MAP README.md does not name top-level {p.name}")
    tdir = root / "tools"
    if tdir.is_dir():
        for t in sorted(tdir.iterdir()):
            if t.suffix in (".py", ".json", ".html") and t.name not in readme:
                rep.bad(f"MAP README.md does not name tools/{t.name}")

    # chapters
    placed = bool(re.search(r"(?m)^## Placed OCs", C.read("foundation/OC.md"))) and C.oc_configured()
    names = C.config().get("oc", {}).get("names", [])
    acc_path = root / "chapters" / "ACCEPTED.json"
    accepted = json.loads(acc_path.read_text(encoding="utf-8")) if acc_path.exists() else {}
    revisions = " ".join(p.read_text(encoding="utf-8") for p in root.glob("REVISION_*.md"))
    for ch in C.chapters():
        if not ch.card_text:
            rep.bad(f"CARD {ch.name} has no ```card block")
            continue
        for k in ("STATUS", "CANON BASE"):
            if not ch.card.get(k):
                rep.bad(f"CARD {ch.name} missing {k}")
        if not ch.is_skeleton:
            for k in ("EVIDENCE", "WITNESS", "STAGING", "OC PRESENT"):
                if not ch.card.get(k):
                    rep.bad(f"CARD {ch.name} ({ch.status}) missing {k}")
        for w in re.findall(r"W-\d{2}", ch.card.get("WITNESS", "")):
            if w not in wits:
                rep.bad(f"WITNESS {ch.name} names unknown witness {w}")
        for cid in sorted(ch.cited()):
            if cid not in rows:
                rep.bad(f"CITATIONS {ch.name} cites {cid}, which has no row")
            elif rows[cid].get("grade") in ("withdrawn", "rejected"):
                rep.bad(f"WITHDRAWN {ch.name} cites {cid} ({rows[cid].get('grade')})")
        if names and not placed:
            for n in names:
                if n in ch.prose:
                    rep.bad(f"OC NAMES {ch.name} uses '{n}' before foundation/OC.md places the OC")
        if ch.name in accepted and body_hash(ch) != accepted[ch.name].get("sha256"):
            if ch.name not in revisions:
                rep.bad(f"ACCEPTED {ch.name} changed since the author accepted it, and no REVISION_*.md names it")
        rep.ok(f"{ch.name} card read ({ch.status})")
    return rep


if __name__ == "__main__":
    C.cli(run)
