#!/usr/bin/env python3
"""tools/accept.py — record the AUTHOR's acceptance of a chapter.

Run ONLY after the author has accepted the chapter in words (G8: uploading is not
acceptance; unaccepted is not accepted). Stores the body hash, the date and his words in
chapters/ACCEPTED.json, so check.py protects the accepted text from silent edits.

Usage: python3 tools/accept.py Chapter_01_Title.md --said "<the author's words, quoted>"
"""
import datetime
import json
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import check  # noqa: E402


def main():
    if len(sys.argv) < 4 or sys.argv[2] != "--said" or not sys.argv[3].strip():
        sys.exit("usage: accept.py <Chapter file> --said \"<the author's words>\"")
    p = C.root() / "chapters" / sys.argv[1]
    if not p.exists():
        sys.exit(f"no such chapter {p.name}")
    ch = C.Chapter(p)
    if ch.is_skeleton:
        sys.exit("a skeleton cannot be accepted")
    acc_p = C.root() / "chapters" / "ACCEPTED.json"
    acc = json.loads(acc_p.read_text()) if acc_p.exists() else {}
    acc[ch.name] = {"sha256": check.body_hash(ch), "accepted_on": datetime.date.today().isoformat(), "said": sys.argv[3]}
    acc_p.write_text(json.dumps(acc, indent=2, ensure_ascii=False) + "\n")
    print(f"recorded acceptance of {ch.name}. Now set STATUS: accepted on its card and reseal.")


if __name__ == "__main__":
    main()
