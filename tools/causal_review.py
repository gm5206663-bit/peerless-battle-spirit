#!/usr/bin/env python3
"""tools/causal_review.py — read-only consequence review of an action (the PBS form of the
Senior Brother karma/fortune review).

Before a chapter spends a big act — a public win, a killing, an exposed treasure, a broken
rule — this asks the questions the world would ask. It predicts NOTHING and changes NO
state: the outcome is always UNDETERMINED until the causes on the page decide it (D3, D6).
Profiles live in tools/config.json "action_profiles" so they can grow with the story.

Usage: python3 tools/causal_review.py <profile> [--actor "<name>"]
       python3 tools/causal_review.py --list
       python3 tools/causal_review.py --selftest
"""
import json
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402


def profiles():
    return C.config().get("action_profiles", {})


def review(key, actor=None):
    p = profiles()
    if key not in p:
        raise ValueError(f"unknown profile {key!r}; choose one of: {', '.join(sorted(p))}")
    world = [r for r in (C.table(C.read("foundation/WORLD_STATE.md"), "World registry") or []) if len(r) >= 6]
    return {"profile": key, "actor": actor or "(the OC, once placed)", "description": p[key]["desc"],
            "questions": p[key]["questions"],
            "who_could_answer": [f"{r[0]} {r[1]} — goal: {r[4]}" for r in world if r[2] in ("near", "due")],
            "outcome": "UNDETERMINED — decide from the causes on the page, the witnesses present and each faction's goal",
            "canon_physics": False, "state_changed": False}


def selftest():
    before = C.read("tools/config.json")
    for k in profiles():
        r = review(k)
        assert r["state_changed"] is False and r["canon_physics"] is False and r["questions"]
    try:
        review("no-such-profile")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown profile accepted")
    assert C.read("tools/config.json") == before
    print(f"causal_review selftest: {len(profiles())} profiles OK, nothing changed")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--list" in sys.argv or len(sys.argv) < 2:
        for k, v in profiles().items():
            print(f"{k:<28} {v['desc']}")
    else:
        actor = sys.argv[sys.argv.index("--actor") + 1] if "--actor" in sys.argv else None
        print(json.dumps(review(sys.argv[1], actor), indent=2, ensure_ascii=False))
