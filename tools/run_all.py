#!/usr/bin/env python3
"""tools/run_all.py — run every layer, aggregate honestly, optionally red-test first.

  python3 tools/run_all.py              all layers (PASS lines hidden)
  python3 tools/run_all.py --verbose    PASS lines too
  python3 tools/run_all.py --selftest   mutation red-tests first (H2), then the layers

Exit 1 if any layer FAILs. A green run is a claim about these tools only: not canon
truth, not acceptance, not quality (H1). The cold read is gate 13, done by a person.
"""
import sys
sys.dont_write_bytecode = True   # a stale .pyc can hide a neutered checker (H5)
import importlib
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LAYERS = ["check", "state", "sync_audit", "lint_prose", "voice_check", "presence_audit",
          "divergence_engine", "world_tick", "coverage_check", "check_sara",
          "label_gate", "knowledge_check", "technique_ledger", "pov_check",
          "coherence_check", "publish_check", "claim_gate", "visual_desk",
          "index_eps", "check_revision", "prewrite_board", "ripple_check",
          "completeness_check"]


def run_layers(quiet=True):
    total_f = total_w = 0
    summary = []
    for name in LAYERS:
        rep = importlib.import_module(name).run()
        rep.print(quiet=quiet)
        total_f += len(rep.fails)
        total_w += len(rep.warns)
        summary.append((name, len(rep.fails), len(rep.warns)))
        print()
    print("=" * 64)
    for name, f, w in summary:
        print(f"  {'FAIL' if f else 'ok  '}  {name:<18} {f} fail · {w} warn")
    print(f"TOTAL: {total_f} FAIL · {total_w} WARN across {len(LAYERS)} layers")
    print("RESULT:", "PASS" if total_f == 0 else "FAIL", "(structure only — the cold read is still owed)")
    return 1 if total_f else 0


def main():
    if "--selftest" in sys.argv:
        import selftest
        if selftest.main(exit_=False):
            print("SELFTEST FAILED — do not trust the layers below until it is fixed (H2)")
            sys.exit(1)
        import test_story_systems as tss
        for name in [n for n in dir(tss) if n.startswith("test_")]:
            getattr(tss, name)()
        print("  story_systems map agrees with RULES.md and run_all.py")
        print()
    sys.exit(run_layers(quiet="--verbose" not in sys.argv))


if __name__ == "__main__":
    main()
