#!/usr/bin/env python3
"""tools/test_story_systems.py — keeps tools/story_systems.json honest (mistake M-05).

Fails if the machine map disagrees with run_all.LAYERS (order and names), with RULES.md
§1 (which gates each tool holds), with RULES.md §7 (layer numbering), or if a home doc
doesn't exist. Plain asserts: python3 tools/test_story_systems.py, or pytest.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import run_all  # noqa: E402


def _rules():
    return (ROOT / "RULES.md").read_text(encoding="utf-8")


def test_layers_match_run_all():
    s = json.loads((HERE / "story_systems.json").read_text())
    assert [r["tool"][6:-3] for r in s["systems"]] == list(run_all.LAYERS)
    assert [r["layer"] for r in s["systems"]] == list(range(1, len(run_all.LAYERS) + 1))


def test_gates_match_rules():
    gates_part = _rules().split("## 2 ·")[0]
    want = {}
    for m in re.finditer(r"^\| (\d+) \| (.+?) \| (.+?) \|$", gates_part, re.M):
        for t in re.findall(r"`(\w+)\.py`", m.group(3)):
            want.setdefault(t, []).append(int(m.group(1)))
    s = json.loads((HERE / "story_systems.json").read_text())
    for r in s["systems"]:
        t = r["tool"][6:-3]
        assert r["gates"] == want.get(t, []), (t, r["gates"], want.get(t))
    held = {g for r in s["systems"] for g in r["gates"]} | set(s["sara_only_gates"])
    total = len(re.findall(r"^\| \d+ \|", gates_part, re.M))
    assert held == set(range(1, total + 1)), sorted(set(range(1, total + 1)) - held)


def test_rules_layer_table_matches():
    part = _rules().split("## 7 ·")[1]
    rows = re.findall(r"^\| (\d+) \| `(\w+)\.py` \|", part, re.M)
    assert [t for _, t in rows] == list(run_all.LAYERS)


def test_home_docs_exist():
    s = json.loads((HERE / "story_systems.json").read_text())
    for r in s["systems"]:
        assert (ROOT / r["home_doc"]).exists(), r["home_doc"]
        for p in r["reads"]:
            assert (ROOT / p).exists(), p


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
