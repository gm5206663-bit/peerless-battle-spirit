#!/usr/bin/env python3
"""tools/index_eps.py — Layer 19: EPISODE INDEX (learned from The Twin's caption index).

canon/episodes.json is the donghua's episode map: which episodes exist, their season,
air date, what was actually consulted, and which novel chapters they cover. It is a map,
not a viewing: an episode is 'viewed' only when it was actually watched or its frames
inspected; a synopsis makes it 'synopsis only'.
  {"series": ..., "numbering": ..., "episodes": [{"ep": 1, "season": 1, "season_ep": 1,
    "aired": "2024-04-27", "status": "unconsulted|synopsis only|viewed", "witness": "W-03",
    "novel_chapters": "1-3 | unknown", "beats": "..."}]}
  SHAPE    episode numbers unique and ascending; season_ep consistent within a season
  STATUS   status is one of the three; 'viewed' needs a witness id that exists
  CARDS    every episode a chapter's CANON BASE names ("ep 12") is in the index
--summary prints coverage by season and status.

Usage: python3 tools/index_eps.py [--quiet] [--summary]
"""
import collections
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

STATUSES = {"unconsulted", "synopsis only", "viewed"}


def index():
    p = C.root() / "canon" / "episodes.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def run():
    rep = C.Report("index_eps (layer 19 · episode index)")
    idx = index()
    if idx is None:
        rep.bad("canon/episodes.json missing")
        return rep
    eps = idx.get("episodes", [])
    wits = C.witnesses()
    last = 0
    seasons = collections.defaultdict(list)
    for e in eps:
        n = e.get("ep")
        if not isinstance(n, int) or n <= last:
            rep.bad(f"SHAPE episode {n!r} not ascending/unique after {last}")
        last = n if isinstance(n, int) else last
        seasons[e.get("season")].append(e.get("season_ep"))
        if e.get("status") not in STATUSES:
            rep.bad(f"STATUS ep {n}: '{e.get('status')}'")
        if e.get("status") == "viewed" and e.get("witness") not in wits:
            rep.bad(f"STATUS ep {n} 'viewed' without an existing witness")
    for s, nums in seasons.items():
        if nums != sorted(nums):
            rep.bad(f"SHAPE season {s} season_ep out of order")
    have = {e.get("ep") for e in eps}
    for ch in C.chapters():
        for n in re.findall(r"\bep(?:isode)?s?\.?\s*(\d+)", ch.card.get("CANON BASE", ""), re.I):
            if int(n) not in have:
                rep.bad(f"CARDS {ch.name} names ep {n}, which is not in canon/episodes.json")
    c = collections.Counter(e.get("status") for e in eps)
    rep.ok(f"{len(eps)} episodes indexed · " + " · ".join(f"{k} {v}" for k, v in sorted(c.items())))
    return rep


if __name__ == "__main__":
    if "--summary" in sys.argv:
        idx = index() or {}
        by = collections.defaultdict(collections.Counter)
        for e in idx.get("episodes", []):
            by[e.get("season")][e.get("status")] += 1
        for s in sorted(by, key=str):
            print(f"season {s}: " + ", ".join(f"{k} {v}" for k, v in by[s].items()))
        sys.exit(0)
    C.cli(run)
