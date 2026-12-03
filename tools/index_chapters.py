#!/usr/bin/env python3
"""tools/index_chapters.py — list chapters: number, status, words, scenes, CANON BASE.

Status is read from the card, never guessed from loose words in the text.
Usage: python3 tools/index_chapters.py
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

if __name__ == "__main__":
    chs = C.chapters()
    if not chs:
        print("no chapters")
    for ch in chs:
        print(f"{ch.num:02d}  {ch.status:<10} {len(C.words(ch.prose)):>6} words  {len(ch.scenes()):>2} scenes  {ch.card.get('CANON BASE', '—')}")
