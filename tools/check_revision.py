#!/usr/bin/env python3
"""tools/check_revision.py — Layer 20: REVISIONS (an accepted chapter changes only on the record).

Learned from the Supergirl audit (accepted hashes went stale after repairs) and The Twin's
revision checker. Every REVISION_*.md at the root must carry:
  Chapter:  <Chapter_NN_*.md>              (exists)
  Date:     YYYY-MM-DD
  Authorised: "<the author's words, quoted>"
  Before:   <sha256 of the accepted body>  (matches chapters/ACCEPTED.json)
  Reason:   <why>
  RECORD   fields present and the chapter exists                            FAIL
  HASH     'Before' equals the accepted hash (the record is about that reading) FAIL
  QUOTE    'Authorised' is a quotation, never a paraphrase                    FAIL
A revision does NOT restamp ACCEPTED.json: re-acceptance is the author's act (tools/accept.py).

Usage: python3 tools/check_revision.py [--quiet]
"""
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402


def run():
    rep = C.Report("check_revision (layer 20 · revisions)")
    root = C.root()
    acc_p = root / "chapters" / "ACCEPTED.json"
    acc = json.loads(acc_p.read_text(encoding="utf-8")) if acc_p.exists() else {}
    recs = sorted(root.glob("REVISION_*.md"))
    for p in recs:
        t = p.read_text(encoding="utf-8")
        f = dict((k.lower(), v.strip()) for k, v in re.findall(r"(?m)^\**(Chapter|Date|Authorised|Before|Reason)\**:\s*(.+)$", t))
        for k in ("chapter", "date", "authorised", "before", "reason"):
            if k not in f:
                rep.bad(f"RECORD {p.name} missing '{k.title()}:'")
        ch = f.get("chapter", "")
        if ch and not (root / "chapters" / ch).exists():
            rep.bad(f"RECORD {p.name} names {ch}, which does not exist")
        if ch in acc and f.get("before") and f["before"] != acc[ch].get("sha256"):
            rep.bad(f"HASH {p.name} 'Before' does not match the accepted hash of {ch}")
        if f.get("authorised") and not re.match(r"^[\"“].+[\"”]$", f["authorised"]):
            rep.bad(f"QUOTE {p.name} 'Authorised' must quote the author's words")
        rep.ok(f"{p.name} read")
    if not recs:
        rep.ok("no revision records (no accepted chapter has been revised)")
    return rep


if __name__ == "__main__":
    C.cli(run)
