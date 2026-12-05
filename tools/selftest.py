#!/usr/bin/env python3
"""tools/selftest.py — MUTATION RED-TESTS for every layer (the Red-Test Law, H2).

A checker edited into a no-op still prints green. So: build a small synthetic project
that passes all twenty-two layers, then break it one way at a time and confirm the right
layer FAILs with the right message. A mutation that doesn't turn its layer red means the
checker is broken, so don't trust its green.

The fixture lives in a temporary directory; the real project is never touched.
The fixture OC "Mo Han" and everyone around him are test dummies, not story decisions.

Usage: python3 tools/selftest.py        (also run by run_all.py --selftest)
"""
import sys
sys.dont_write_bytecode = True   # a stale .pyc can hide a neutered checker (H5)
import importlib
import json
import pathlib
import re
import shutil
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _common as C  # noqa: E402
import run_all  # noqa: E402

DATE = "2026-01-01"

PROSE = """
## The Frozen Post

Frost lay white on the clan courtyard before the bell, and the old post by the gate was frozen hard. Mo Han crossed the courtyard and set his palm on the frozen post. Frost Palm answered; a ring of white spread under his heel.

"You came early," Elder Wu said from the gate.

"I came to ask for the dawn bout," Mo Han answered, and lifted his chin toward the hall. "At noon the sun sits in our eyes."

Elder Wu laughed and pushed off the gatepost.

"The dawn bout?"

"Is he mad?"

"The challenger will eat him alive!"

How bold! Who in the clan had ever asked the elders for the time of a bout? And at dawn?

## Before the Elders

The clan sat in a row under the eaves. Mo Han bowed, then spoke before the steward could dismiss him. "Dawn favours no one. Noon favours the challenger, and the clan loses face if the bout looks bought."

The third elder frowned. Mo Han held his ground and flexed his cold hand until the ache stopped.

"Dawn, then," the first elder decided. "You will stand second."

"I accept," Mo Han said, and took the wooden token.

## On the Roof

Night came down wet and grey. Mo Han ran the sequence nine times on the roof tiles until the cold settled into his ankles. Below, a cousin sharpened a borrowed blade and called up a question about the challenger.

"He drops the shoulder before he cuts," Mo Han called back. "Make him cut first."
"""

FOOTER = """
## Footer
### State
- Stage: 3
- Wounds: none
### Butterflies shown
- B1 Mo Han asks for dawn -> the bout moves [D01]
### Wires
SPENT: token | ALIVE: the bout | RESTED: —
### Panels
- U1 Mo Han — home
- U2 Mo Han — home
- U3 Mo Han — home
### Discoveries
SPECTATOR TEST: PASS
"""

TITLE = "# Chapter 01 — Test\n"

CLAIMS = """
## Claims

- U1 · fact=C001 technique=Frost_Palm row=O001 · "set his palm on the frozen post"

## Looks

- "Frost lay white on the clan courtyard" · V-001
- "a ring of white spread under his heel" · V-001
- "Night came down wet and grey" · V-001

## Voice

- playful · "Make him cut first."
- bold · "I came to ask for the dawn bout,"
- loyal · "Make him cut first."
- ruthless · no push · nobody pushes him in this chapter

## Soul

- held · "Make him cut first." · a dawn bout with a clan brother does not need it

## Butterfly pass

- The Frozen Post · kept · a training dawn with no canon beat behind it
- Before the Elders · canon: the elders set the bout at noon · now: "Dawn, then,"
- On the Roof · kept · his own night, no canon premise to carry

## Engine

- The Frozen Post · cause: "I came to ask for the dawn bout," · stakes: "At noon the sun sits in our eyes." · answer: "The challenger will eat him alive!" · inference: "Who in the clan had ever asked the elders for the time of a bout?" · account: "Frost Palm answered"
- Before the Elders · cause: "Dawn favours no one." · stakes: "Noon favours the challenger, and the clan loses face if the bout looks bought." · answer: "The third elder frowned." · inference: "Dawn, then," · account: "I accept,"
- On the Roof · cause: "Make him cut first." · stakes: "a borrowed blade" · answer: "called up a question about the challenger" · inference: "He drops the shoulder before he cuts," · account: "Make him cut first."
"""

CARD = """# Chapter 01 — Test · notes
```card
STATUS: draft
CANON BASE: ep 1; novel ch.1
EVIDENCE: I
WITNESS: W-01
STAGING: O001 (WORKING)
OC PRESENT: yes
```
"""

FILES = {
    "OPEN.md": "# OPEN\n\n**Owns: test decisions.**\n\n### OPEN-01 — test [AWAITING]\n",
    "PROBLEMS.md": "# PROBLEMS\n\n**Owns: test problems.**\n\n| ID | Kind | State | Problem | Blocks | Proof |\n|---|---|---|---|---|---|\n",
    "STATUS.md": "# STATUS\n\n**Owns: test status.**\n\n<!-- SYNC: Chapter 01 -->\n\n## Chapter ledger\n\n- Chapter_01_Test.md\n\n## Current state\n\n- Stage: 3\n- Wounds: none\n",
    "HISTORY.md": f"# HISTORY\n\n**Owns: test history.**\n\n## {DATE} — Chapter 01 drafted\n",
    "LESSONS.md": "# LESSONS\n\n**Owns: test lessons.**\n\n| ID | Lesson | Where | Held |\n|---|---|---|---|\n| A1 | test | here | there |\n",
    "00_MISTAKES_LOG.md": "# M\n\n| # | Date | Mistake | Root | Guard |\n|---|---|---|---|---|\n| M-01 | x | x | x | x |\n",
    "CANON.md": "# CANON\n\n**Owns: test canon.** Files: facts.json, SCENE_COVERAGE_001.md, episodes.json, visual_registry.json.\n",
    ".gitignore": "Sara/\n",
    "foundation/FOUNDATION.md": "# F\n\n**Owns: index.** ADAPTATION_LOG.md WORLD_STATE.md KNOWLEDGE.md TECHNIQUES.md TIMELINE.md SARA.md OC.md PREWRITE_BOARD.md BUTTERFLY_REGISTRY.md OC_HISTORY.md design_ripples.json CAST.md completeness.json\n",
    "foundation/CAST.md": "# CAST\n\n**Owns: test cast.**\n\n## 9 · Cards\n\n### 9.1 Mo Lin\n\n| Field | Design |\n|---|---|\n| Age | 40 |\n| Martial soul | Yellow second |\n| Realm | Body Tempering level three |\n| Income | 8 silver |\n| Residence | the east yard |\n| History | a clerk |\n| Looks | plain, ink on the fingers; clerks forget he is there |\n\n## 10 · Tiers\n\n| Rank | Realm |\n|---|---|\n| head | Innate |\n",
    "foundation/completeness.json": json.dumps({"required_fields": ["Age", "[Ss]oul", "[Rr]ealm", "[Ii]ncome", "Residence", "History", "Looks"], "placeholders": "^(—|-|tbd|read owed|unknown|\\?+)?$", "cards": [{"person": "Mo Lin", "file": "foundation/CAST.md", "section": "### 9.1"}], "must_mention": [{"what": "tiers", "file": "foundation/CAST.md", "section": "## 10", "terms": ["Innate"]}], "gap_scan": {"files": ["foundation/CAST.md"], "pattern": "read owed"}}),
    "foundation/OC_HISTORY.md": "# H\n\n**Owns: test OC history.**\n\n## §0 · Completeness card\n\n| # | Item | State | Where |\n|---|---|---|---|\n| 1 | birth | GREEN | §1 |\n| 2 | reputation | GREEN | §2 |\n\n## §4 · Skills\n\n| Skill | What |\n|---|---|\n| Frost Palm | a ring of frost |\n\n## §9 · Reputation\n\n| Group | Say |\n|---|---|\n| clan | the frost boy |\n\n## §16 · Ripples\n\n| DF | Fact |\n|---|---|\n| DF-01 | Frost Palm |\n",
    "foundation/design_ripples.json": json.dumps({"required": ["reputation", "knowledge"], "design_file": "foundation/OC_HISTORY.md", "design_section": "## §16", "skills_from": {"file": "foundation/OC_HISTORY.md", "section": "## §4"},
                                                  "facts": [{"id": "DF-01", "fact": "Frost Palm", "covers": ["Frost Palm"], "reputation": {"file": "foundation/OC_HISTORY.md", "section": "## §9", "term": "frost boy"}, "knowledge": {"none": "a family art anyone in the clan may watch"}}]}),
    "foundation/PREWRITE_BOARD.md": "# P\n\n**Owns: test wires.**\n\n## 3 · LIVE WIRES\n\n| Wire | Status | Planted | Last used | Note |\n|---|---|---|---|---|\n| W-BOUT · the bout | ALIVE | Ch01 | Ch01 | — |\n| W-TOKEN · the token | SPENT | Ch01 | Ch01 | — |\n",
    "foundation/BUTTERFLY_REGISTRY.md": "# B\n\n**Owns: test registry.**\n\n## §A · Owed debts\n\n| ID | Owed | Born | By when | Status |\n|---|---|---|---|---|\n| O1 | the bout is fought | Ch01 / D01 | Ch03 | OWED |\n\n## §B · Lines\n\n| Line | Born | Magnitude | State | Last echo | OPEN OBLIGATION |\n|---|---|---|---|---|---|\n| the dawn bout | Ch01 / D01 | bend | open | Ch01 | the bout must be fought at dawn |\n",
    "foundation/OC.md": "# OC\n\n**Owns: test OC.**\n\n## Placed OCs\n\n| OC | Name | Label |\n|---|---|---|\n| OC-01 | Mo Han | WORKING |\n",
    "foundation/TIMELINE.md": "# T\n\n**Owns: test timeline.**\n\n<!-- SYNC: Chapter 01 -->\n",
    "foundation/SARA.md": f"# SARA\n\n**Owns: test steward.**\n\n## Ledger\n\n### {DATE}\n\n- test\n",
    "foundation/ADAPTATION_LOG.md": "# A\n\n**Owns: test ledger.**\n\n## Ledger\n\n| ID | Type | Status | Thread | Opened | Cause | Ruling | Last paid |\n|---|---|---|---|---|---|---|---|\n| D01 | bend | ACTIVE | the bout time | Ch01 | Mo Han's request | OPEN-01 | Ch01 |\n",
    "foundation/WORLD_STATE.md": "# W\n\n**Owns: test world.**\n\n## World registry\n\n| ID | Entity | Kind | Probes | Goal | Implied move |\n|---|---|---|---|---|---|\n| E01 | the elders | near | elder | order | rule on the bout |\n",
    "foundation/KNOWLEDGE.md": "# K\n\n**Owns: test secrets.**\n\n## Ledger\n\n| ID | Secret | Label | Knows | Suspects | Does not know | Probes | Discovery path |\n|---|---|---|---|---|---|---|---|\n| S-01 | the frost seal | WORKING | Mo Han | — | Elder Wu | frost seal | a slip in a fight |\n",
    "foundation/TECHNIQUES.md": "# T\n\n**Owns: test techniques.**\n\n## Ledger\n\n| Technique | Type | Origin | Label | Grade | Mastery | Current execution | Requirements & cost | Growth path | Row |\n|---|---|---|---|---|---|---|---|---|---|\n| Frost Palm | palm skill | family art | WORKING | AU-defined: O001 | entry | a ring of frost | cold hands | deeper frost | O001 |\n",
    "canon/SCENE_COVERAGE_001.md": "# SC\n\n**Owns: test coverage.**\n\n## Source inventory\n\n| Beat | Type | Source | Status | Notes |\n|---|---|---|---|---|\n| the bout | retained | ep 1 | read | C001 |\n\n## Adaptation inventory\n\n| Medium | Source | Status | Used for |\n|---|---|---|---|\n| donghua | ep 1 | viewed | staging |\n| manhua | ch1 | viewed | looks |\n| novel | ch.1 | read | events |\n",
    "canon/facts.json": json.dumps({"witnesses": [{"id": "W-01", "class": "P", "source": "t"}], "facts": [
        {"id": "C001", "claim": "The clan holds bouts at the courtyard.", "class": "P", "witness": "W-01", "grade": "verified", "owner": "CANON.md", "status": "canon"},
        {"id": "C002", "claim": "The clan once banished every sword student from the city forever.", "class": "P", "witness": "W-01", "grade": "withdrawn", "owner": "CANON.md", "status": "canon"}],
        "authored_facts": [{"id": "O001", "claim": "Frost Palm is the Mo family art.", "authority": "WORKING", "ruling": "OPEN-01", "witness": "W-01", "grade": "provisional", "owner": "foundation/OC.md", "status": "ours"}]}),
    "canon/episodes.json": json.dumps({"episodes": [{"ep": 1, "season": 1, "season_ep": 1, "status": "viewed", "witness": "W-01"}]}),
    "canon/visual_registry.json": json.dumps({"references": [{"id": "V-001", "subject": "courtyard", "kind": "donghua_still", "url": "https://example.com/x", "locator": "ep 1 01:02", "observed": "grey stone", "not_established": "season"}],
                                              "reviews": [{"chapter": "Chapter_01_Test.md", "quote": "set his palm on the frozen post", "ref": "V-001", "verdict": "met"}]}),
    "chapters/ACCEPTED.json": "{}",
    "chapters/Chapter_01_Test.md": TITLE + PROSE,
    "chapters/notes/Chapter_01_Test.notes.md": CARD + CLAIMS + FOOTER,
}

CONFIG = {
    "oc": {"names": ["Mo Han"], "presence_markers": ["Mo Han"], "voice_min_turns": 2, "presence_min_markers": 5},
    "state_lines": [{"name": "Stage", "monotone": True}, "Wounds"],
    "sync_docs": ["STATUS.md", "foundation/TIMELINE.md"],
    "ensemble": [{"name": "Elder Wu", "probes": ["Elder Wu"], "window": 3}],
    "skills": [{"name": "Frost Palm", "probes": ["Frost Palm"], "window": 3}],
    "sentient_subjects_forbidden": ["God of War Soul"],
    "butterfly_pass_from": 1,
    "engine_from": 1,
    "locks": [{"pattern": "everything was about to change", "reason": "banned cliff"}],
    "confession_patterns": ["nobody noticed (him|her)"],
    "style": {"words_band": [10, 5000], "figurative_markers": r"\b(like a|like an|like the|as if|as though|seemed to)\b", "figurative_per_1000_fail": 3.0, "opening_oc_free_words": 15, "look_words": ["white", "grey", "old"]},
    "poetic_fingerprints": [{"pattern": r"\bseemed to\b", "reason": "impression instead of statement (rule 47)"}],
    "modern_words": [{"pattern": r"\b(minutes?|okay|half a beat)\b", "reason": "modern word (rule 53)"}],
    "weight_rules": [{"chapter": "Chapter_01", "trigger": r"\bseven yellow lights\b", "requires_all": [r"first genius"], "reason": "rank without its weight (rule 56)"}],
    "house_words": [{"pattern": r"\bOrders? (I|II|III)\b|\bsupernatural\b|\bfire energy\b", "reason": "house word (rule 54)"}],
    "canon_terms_files": ["foundation/OC.md"],
    "thresholds": {"world": {"near": 6}},
    "visual_subjects": [{"name": "the frozen post", "probes": ["frozen post"], "refs": ["V-001"]}],
}


def build(d):
    for t in HERE.glob("*.py"):
        (d / "tools").mkdir(exist_ok=True)
        shutil.copy(t, d / "tools" / t.name)
    for rel, text in FILES.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    (d / "tools" / "config.json").write_text(json.dumps(CONFIG))
    (d / "tools" / "floors.json").write_text('{"sara_ledger_entries": 1, "lesson_rows": 1, "mistake_rows": 1}')
    names = sorted(p.name for p in d.iterdir()) + sorted(p.name for p in (d / "tools").iterdir())
    (d / "README.md").write_text("# README\n\n**Owns: the map.**\n\n" + "\n".join(f"- {n}" for n in names + ["README.md"]) + "\n")


def sub(rel, old, new, count=1):
    def f(d):
        p = d / rel
        t = p.read_text(encoding="utf-8")
        if old not in t and rel == CH:
            p = d / NOTES
            t = p.read_text(encoding="utf-8")
        if old not in t:
            raise AssertionError(f"mutation anchor not found in {rel}: {old[:40]}")
        p.write_text(t.replace(old, new, count), encoding="utf-8")
    return f


def write(rel, text):
    def f(d):
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return f


def jset(rel, fn):
    def f(d):
        p = d / rel
        data = json.loads(p.read_text())
        fn(data)
        p.write_text(json.dumps(data))
    return f


def chain(*fs):
    def f(d):
        for g in fs:
            g(d)
    return f


CH = "chapters/Chapter_01_Test.md"
NOTES = "chapters/notes/Chapter_01_Test.notes.md"


def accept_then_edit(d):
    sys.path.insert(0, str(d / "tools"))
    C.set_root(d)
    import check
    ch = C.Chapter(d / CH)
    (d / "chapters" / "ACCEPTED.json").write_text(json.dumps({ch.name: {"sha256": check.body_hash(ch)}}))
    sub(CH, "flexed his cold hand", "rubbed his cold hand")(d)


def second_chapter(stage):
    def f(d):
        t = (d / CH).read_text().replace("Chapter 01", "Chapter 02").replace("- Stage: 3", f"- Stage: {stage}")
        (d / "chapters" / "Chapter_02_Test.md").write_text(t)
        n = (d / NOTES).read_text().replace("Chapter 01", "Chapter 02").replace("- Stage: 3", f"- Stage: {stage}")
        (d / "chapters" / "notes" / "Chapter_02_Test.notes.md").write_text(n)
        sub("STATUS.md", "- Chapter_01_Test.md", "- Chapter_01_Test.md\n- Chapter_02_Test.md")(d)
        sub("STATUS.md", "Chapter 01 -->", "Chapter 02 -->")(d)
        sub("foundation/TIMELINE.md", "Chapter 01 -->", "Chapter 02 -->")(d)
        sub("HISTORY.md", "Chapter 01 drafted", "Chapter 01 drafted; Chapter 02 drafted")(d)
        sub("STATUS.md", "- Stage: 3", f"- Stage: {stage}")(d)
    return f


LEAK = '\n\n"The frost seal is broken," Elder Wu said, staring at Mo Han.\n'

MUTATIONS = [
    ("card removed", "check", sub(CH, "```card", "```text"), "has no ```card", True),
    ("archive folder in workshop", "check", write("archive/x.json", "{}"), "DRIVE-ONLY", True),
    ("unknown citation", "check", sub(CH, "Make him cut first.", "Make him cut first. C999"), "C999", True),
    ("withdrawn row cited", "check", sub(CH, "Make him cut first.", "Make him cut first. C002"), "WITHDRAWN", True),
    ("README forgets a tool", "check", sub("README.md", "- selftest.py\n", ""), "MAP", True),
    ("doc without owner line", "check", write("NOTES.md", "# notes\n\nno owner here\n"), "OWNERS", True),
    ("authored row without ruling", "check", jset("canon/facts.json", lambda x: x["authored_facts"][0].pop("ruling")), "names no ruling", True),
    ("accepted chapter edited", "check", accept_then_edit, "ACCEPTED", True),
    ("state line dropped", "state", sub(CH, "- Wounds: none\n", ""), "drops state line", True),
    ("monotone falls", "state", second_chapter("2"), "fell", True),
    ("monotone falls with cause (control)", "state", second_chapter("2 [crippled: O001]"), "fell", False),
    ("STATUS disagrees", "sync_audit", sub("STATUS.md", "- Stage: 3", "- Stage: 4"), "disagrees", True),
    ("stale sync marker", "sync_audit", sub("foundation/TIMELINE.md", "Chapter 01", "Chapter 00"), "synced to Chapter", True),
    ("HISTORY silent", "sync_audit", sub("HISTORY.md", "Chapter 01 drafted", "work"), "HISTORY.md does not mention", True),
    ("banned cliff", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. Everything was about to change."), "LOCKS", True),
    ("sentient soul", "lint_prose", sub(CH, "Night came down", "The God of War Soul whispered that night came down"), "SENTIENT", True),
    ("duplicate sentence", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. Mo Han ran the sequence nine times on the roof tiles until the cold settled into his ankles."), "DUPLICATE", True),
    ("confession", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. Nobody noticed him."), "CONFESSION", True),
    ("chapter opens on the OC", "lint_prose", sub(CH, "Frost lay white on the clan courtyard", "Mo Han saw frost lie white on the clan courtyard"), "OPENING", True),
    ("retained beat off the page", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| the bout | retained | ep 1 | read | C001 |", "| the bout | retained | ep 1 | read | C001; off the page |"), "ONPAGE", True),
    ("retained beat never claimed", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| the bout | retained | ep 1 | read | C001 |", "| the bout | retained | ep 1 | read | O001 |"), "ONPAGE", True),
    ("untitled scene", "pov_check", sub(CH, "## On the Roof", "---"), "TITLE", True),
    ("focal break without title", "pov_check", sub(CH, "## On the Roof", "* * *"), "TITLE", True),
    ("Chinese word in a file", "lint_prose", sub("foundation/OC.md", "**Owns:", "\u6b66\u9b42 **Owns:"), "CHINESE", True),
    ("house word in a design file", "lint_prose", sub("foundation/OC.md", "**Owns:", "Order II entered. **Owns:"), "HOUSE", True),
    ("modern word", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. Two minutes later he nodded."), "MODERN", True),
    ("rank without its weight", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. Seven yellow lights rose behind him."), "WEIGHT", True),
    ("poetic fingerprint", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. The morning seemed to go into the stone."), "POETIC", True),
    ("figurative density", "lint_prose", sub(CH, "Night came down", "He moved like a cat, like a ghost, like a shadow, like a wolf, as if the roof were water, as though the tiles were ice, like a reed, like a hawk. Night came down"), "FIGURATIVE", True),
    ("withdrawn claim in prose", "lint_prose", sub(CH, "Make him cut first.", "Make him cut first. The clan once banished every sword student from the city forever."), "WITHDRAWN", True),
    ("OC markers gone", "presence_audit", lambda d: (d / CH).write_text((d / CH).read_text().replace("Mo Han", "the boy")), "MARKERS", True),
    ("spectator claim missing", "presence_audit", sub(CH, "SPECTATOR TEST: PASS", ""), "SPECTATOR", True),
    ("absence without cause", "presence_audit", sub(CH, "OC PRESENT: yes", "OC PRESENT: no"), "ABSENCE", True),
    ("butterfly cites ghost row", "divergence_engine", sub(CH, "[D01]", "[D09]"), "D09", True),
    ("divergence without cause", "divergence_engine", sub("foundation/ADAPTATION_LOG.md", "Mo Han's request", "—"), "no cause", True),
    ("butterflies missing", "divergence_engine", sub(CH, "- B1 Mo Han asks for dawn -> the bout moves [D01]\n", ""), "shows no butterflies", True),
    ("malformed world row", "world_tick", sub("foundation/WORLD_STATE.md", "| near |", "| nearby |"), "malformed", True),
    ("pending read", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| read | C001 |", "| pending read | C001 |"), "pending read", True),
    ("altered beat unpaid", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| retained |", "| altered |"), "cites no O###/D##", True),
    ("no novel inventory row", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| novel | ch.1 | read | events |\n", ""), "no novel row", True),
    ("name misspelled", "check_sara", sub("HISTORY.md", "drafted", "drafted by Sar" + "ah"), "misspelled", True),
    ("ledger missing", "check_sara", sub("foundation/SARA.md", "## Ledger", "## Notes"), "Ledger", True),
    ("floor broken", "check_sara", write("tools/floors.json", '{"lesson_rows": 9}'), "below the floor", True),
    ("authority missing", "label_gate", jset("canon/facts.json", lambda x: x["authored_facts"][0].pop("authority")), "authority", True),
    ("WORKING row unstaged", "label_gate", sub(CH, "STAGING: O001 (WORKING)", "STAGING: none"), "STAGING", True),
    ("bad label", "label_gate", sub("foundation/TECHNIQUES.md", "| WORKING |", "| MAYBE |"), "TABLES", True),
    ("secret leaks", "knowledge_check", sub(CH, "Make him cut first.\"", "Make him cut first.\"" + LEAK), "LEAK", True),
    ("house mastery word", "technique_ledger", sub("foundation/TECHNIQUES.md", "| entry | a ring", "| minor | a ring"), "mastery", True),
    ("invented grade", "technique_ledger", sub("foundation/TECHNIQUES.md", "AU-defined: O001", "S-rank"), "grade", True),
    ("skill without row", "technique_ledger", sub("foundation/TECHNIQUES.md", "| Frost Palm |", "| Ice Palm |"), "SKILLS", True),
    ("unlocked ceiling", "technique_ledger", sub("foundation/TECHNIQUES.md", "deeper frost", "cannot exceed the fifth layer"), "ceiling", True),
    ("growth cap", "technique_ledger", sub("foundation/TECHNIQUES.md", "deeper frost", "deeper frost; a grade change only by a great cause, never in Arc 1"), "growth cap", True),
    ("narrowed talent", "technique_ledger", sub("foundation/TECHNIQUES.md", "deeper frost", "deeper frost; the Talent makes each gift count for more; never adds one"), "growth cap", True),
    ("pressure as danger only", "technique_ledger", sub("foundation/TECHNIQUES.md", "deeper frost", "deeper frost; under pressure he bears it a little better each time, never immune"), "growth cap", True),
    ("panel count wrong", "pov_check", sub(CH, "- U3 Mo Han — home\n", ""), "UNITS", True),
    ("canon panel unsourced", "pov_check", sub(CH, "- U2 Mo Han — home", "- U2 Mo Han — canon: somewhere"), "SOURCE", True),
    ("dead path", "coherence_check", sub("CANON.md", "Files:", "See `canon/GONE.md`. Files:"), "PATHS", True),
    ("unknown OPEN", "coherence_check", sub("CANON.md", "Files:", "OPEN-99. Files:"), "OPENS", True),
    ("OC card item not green", "coherence_check", sub("foundation/OC_HISTORY.md", "| 1 | birth | GREEN |", "| 1 | birth | AMBER |"), "OCCARD", True),
    ("OC card missing while drafting", "coherence_check", lambda d: (d / "foundation" / "OC_HISTORY.md").unlink(), "OCCARD", True),
    ("index forgets a file", "coherence_check", sub("foundation/FOUNDATION.md", "KNOWLEDGE.md ", ""), "INDEX", True),
    ("token in tree", "publish_check", write("leak.txt", "ghp_" + "a" * 36), "SECRETS", True),
    ("Sara not ignored", "publish_check", write(".gitignore", "*.pyc\n"), "PRIVATE", True),
    ("email in tree", "publish_check", write("leak.txt", "write to someone" + "@" + "mail.com"), "EMAILS", True),
    ("episode number in prose", "claim_gate", sub(CH, "Night came down", "In Episode 3 night came down"), "EPISODE", True),
    ("screen word in prose", "claim_gate", sub(CH, "Night came down", "A chibi night came down"), "META", True),
    ("workshop comment in the reader's text", "claim_gate", sub(CH, "Night came down", "<!-- CLAIM: fact=C001 --> Night came down"), "CLEAN", True),
    ("row ID in the reader's text", "claim_gate", sub(CH, "Make him cut first.", "Make him cut first. (O001)"), "CLEAN", True),
    ("card back in the chapter file", "claim_gate", sub(CH, "## The Frozen Post", "```card\nSTATUS: draft\n```\n\n## The Frozen Post"), "CLEAN", True),
    ("notes file missing", "claim_gate", lambda d: (d / NOTES).unlink(), "NOTES", True),
    ("claim words not in the scene", "claim_gate", sub(NOTES, '"set his palm on the frozen post"', '"laid his hand on the iron post"'), "ANCHOR", True),
    ("claim names the wrong scene", "claim_gate", sub(NOTES, "- U1 · fact=C001", "- U3 · fact=C001"), "ANCHOR", True),
    ("claim cites ghost fact", "claim_gate", sub(CH, "fact=C001", "fact=C777"), "C777", True),
    ("original with url", "visual_desk", jset("canon/visual_registry.json", lambda x: x["references"].append({"id": "V-002", "subject": "s", "kind": "original_au", "url": "https://example.com/y", "observed": "o"})), "original design", True),
    ("review quote stale", "visual_desk", sub(CH, "set his palm on the frozen post", "laid his palm on the frozen post"), "REVIEW", True),
    ("look with no source (rule 52)", "visual_desk", sub(CH, "Make him cut first.", "Make him cut first. The tiles were grey."), "unsourced look", True),
    ("looks phrase not in prose", "visual_desk", sub(NOTES, '"Night came down wet and grey"', '"Night came down black"'), "not in the prose", True),
    ("look cites a missing row", "visual_desk", sub(NOTES, '"Night came down wet and grey" · V-001', '"Night came down wet and grey" · V-999'), "bad source", True),
    ("look cites an unrecorded manhua page", "visual_desk", sub(NOTES, '"Night came down wet and grey" · V-001', '"Night came down wet and grey" · manhua ch1 p3'), "bad source", True),
    ("look cites nothing", "visual_desk", sub(NOTES, '"Night came down wet and grey" · V-001', '"Night came down wet and grey" · it felt right'), "bad source", True),
    ("reaction used for scenery", "visual_desk", sub(NOTES, '"Night came down wet and grey" · V-001', '"Night came down wet and grey" · reaction'), "is only for people's faces", True),
    ("subject shown with no source look", "visual_desk", jset("canon/visual_registry.json", lambda x: x.update(reviews=[])), "SEEN", True),
    ("subject review not met", "visual_desk", jset("canon/visual_registry.json", lambda x: x["reviews"][0].update(verdict="pending")), "SEEN", True),
    ("media kept", "visual_desk", write("canon/still.png", "x"), "MEDIA", True),
    ("picture anywhere in tree", "visual_desk", write("foundation/design.png", "x"), "MEDIA", True),
    ("registry names a picture", "visual_desk", jset("canon/visual_registry.json", lambda x: x["references"].append({"id": "V-003", "subject": "s", "kind": "original_au", "url": "", "file": "x.png", "observed": "o"})), "picture file", True),
    ("card names unindexed ep", "index_eps", sub(CH, "CANON BASE: ep 1", "CANON BASE: ep 99"), "ep 99", True),
    ("viewed without witness", "index_eps", jset("canon/episodes.json", lambda x: x["episodes"][0].update(witness="W-77")), "STATUS", True),
    ("wire with unknown status", "prewrite_board", sub("foundation/PREWRITE_BOARD.md", "| ALIVE |", "| MAYBE |"), "unknown status", True),
    ("wire dropped without ruling", "prewrite_board", sub("foundation/PREWRITE_BOARD.md", "| ALIVE | Ch01 | Ch01 | — |", "| DROPPED | Ch01 | Ch01 | gone |"), "without a ruling", True),
    ("wire spent with no chapter", "prewrite_board", sub("foundation/PREWRITE_BOARD.md", "| SPENT | Ch01 | Ch01 |", "| SPENT | Ch01 | — |"), "names no chapter", True),
    ("footer has no wires line", "prewrite_board", sub(CH, "SPENT: token | ALIVE: the bout | RESTED: —", "(none)"), "no Wires line", True),
    ("footer names ghost wire", "prewrite_board", sub(CH, "SPENT: token", "SPENT: W-GHOST"), "W-GHOST", True),
    ("active divergence without registry line", "prewrite_board", sub("foundation/BUTTERFLY_REGISTRY.md", "| the dawn bout | Ch01 / D01 |", "| the dawn bout | Ch01 |"), "no line in", True),
    ("registry cites ghost D-row", "prewrite_board", sub("foundation/BUTTERFLY_REGISTRY.md", "| the dawn bout | Ch01 / D01 |", "| the dawn bout | Ch01 / D01 D07 |"), "D07", True),
    ("open line without obligation", "prewrite_board", sub("foundation/BUTTERFLY_REGISTRY.md", "| the bout must be fought at dawn |", "| — |"), "no open obligation", True),
    ("debt overdue", "prewrite_board", chain(sub("foundation/BUTTERFLY_REGISTRY.md", "| Ch03 | OWED |", "| Ch01 | OWED |"), second_chapter(3)), "OVERDUE", True),
    ("reputation consequence dropped", "ripple_check", sub("foundation/OC_HISTORY.md", "the frost boy", "a boy"), "RP2", True),
    ("designed fact missing a dimension", "ripple_check", jset("foundation/design_ripples.json", lambda x: x["facts"][0].pop("knowledge")), "RP1", True),
    ("'none' without a reason", "ripple_check", jset("foundation/design_ripples.json", lambda x: x["facts"][0].update(knowledge={"none": "n/a"})), "RP1", True),
    ("skill with no consequence", "ripple_check", sub("foundation/OC_HISTORY.md", "| Frost Palm | a ring of frost |", "| Frost Palm | a ring of frost |\n| Ice Step | a slide |"), "RP5", True),
    ("design table ahead of registry", "ripple_check", sub("foundation/OC_HISTORY.md", "| DF-01 | Frost Palm |", "| DF-01 | Frost Palm |\n| DF-02 | the duel |"), "RP4", True),
    ("ripple term broken", "ripple_check", jset("foundation/design_ripples.json", lambda x: x["facts"][0]["reputation"].update(term="(frost")), "RP3", True),
    ("card field missing", "completeness_check", sub("foundation/CAST.md", "| Realm | Body Tempering level three |\n", ""), "CP2", True),
    ("card field left as a placeholder", "completeness_check", sub("foundation/CAST.md", "| Income | 8 silver |", "| Income | read owed |"), "CP3", True),
    ("card section missing", "completeness_check", sub("foundation/CAST.md", "### 9.1 Mo Lin", "### 9.9 Mo Lin"), "CP1", True),
    ("shared design loses a term", "completeness_check", sub("foundation/CAST.md", "| head | Innate |", "| head | strong |"), "CP4", True),
    ("open gap in a character file fails", "completeness_check", sub("foundation/CAST.md", "| History | a clerk |", "| History | a clerk |\n| Voice | read owed |"), "CP5", True),
    ("card has no looks line", "completeness_check", sub("foundation/CAST.md", "| Looks | plain, ink on the fingers; clerks forget he is there |\n", ""), "CP2", True),
    ("full card (control)", "completeness_check", sub("foundation/CAST.md", "| Age | 40 |", "| Age | 41 |"), "CP", False),
    ("voice: no playful line (gate 43)", "voice_check", sub(NOTES, '- playful · "Make him cut first."\n', ""), "no 'playful' line", True),
    ("voice: ruthless with no push named (gate 43)", "voice_check", sub(NOTES, "- ruthless · no push · nobody pushes him in this chapter", '- ruthless · "Make him cut first."'), "must name its push", True),
    ("hand: a 'the way' simile (gate 50)", "voice_check", sub("chapters/Chapter_01_Test.md", "and took the wooden token.", "and took the wooden token, the way a clerk takes a coin."), "HAND", True),
    ("soft: the OC spares an enemy (gate 43)", "voice_check", sub("chapters/Chapter_01_Test.md", "and took the wooden token.", "and spared him, and took the wooden token."), "SOFT", True),
    ("soul: no Soul section (gate 44)", "voice_check", sub(NOTES, "## Soul\n", "## Spirit\n"), "no '## Soul' section", True),
    ("soul: shown line names no ability (gate 44)", "voice_check", sub(NOTES, '- held · "Make him cut first." · a dawn bout with a clan brother does not need it', '- shown · "Make him cut first."'), "names no ability", True),
    ("butterfly: no Butterfly pass section (gate 45)", "voice_check", sub(NOTES, "## Butterfly pass\n", "## Ripples\n"), "no '## Butterfly pass' section", True),
    ("butterfly: a scene with no line (gate 45)", "voice_check", sub(NOTES, "- On the Roof · kept · his own night, no canon premise to carry\n", ""), "has no butterfly line", True),
    ("butterfly: quote outside its scene (gate 45)", "voice_check", sub(NOTES, 'now: "Dawn, then,"', 'now: "Make him cut first."'), "not verbatim in that scene", True),
    ("engine: no Engine section (gate 46)", "voice_check", sub(NOTES, "## Engine\n", "## Mechanics\n"), "no '## Engine' section", True),
    ("engine: a step missing (gate 46)", "voice_check", sub(NOTES, ' · inference: "Dawn, then,"', ''), "has no inference quote", True),
    ("engine: quote outside its scene (gate 46)", "voice_check", sub(NOTES, 'stakes: "Noon favours the challenger', 'stakes: "Night came down wet'), "not verbatim in that scene", True),
    ("keep: a corrected line dropped (gate 47)", "voice_check", write("canon/kept_lines.json", json.dumps({"Chapter_01": ["A line the rebuild silently dropped."]})), "KEEP corrected line dropped", True),
    ("style: no crowd stack (gate 43)", "voice_check", sub("chapters/Chapter_01_Test.md", '"Is he mad?"\n\n', ""), "no crowd stack", True),
    ("revision record incomplete", "check_revision", write("REVISION_2026-01-02.md", "# R\n\n**Owns: x.**\n\nChapter: Chapter_01_Test.md\n"), "RECORD", True),
    ("revision authorised unquoted", "check_revision", write("REVISION_2026-01-02.md", "# R\n\n**Owns: x.**\n\nChapter: Chapter_01_Test.md\nDate: 2026-01-02\nAuthorised: fix it\nBefore: abc\nReason: r\n"), "QUOTE", True),
]

WARN_PROBES = [
    ("chapter outside the band", "voice_check", write("tools/config.json", json.dumps(dict(CONFIG, style={"words_band": [5000, 6000]}))), "outside the natural band"),
    ("world entity silent", "world_tick", chain(sub("foundation/WORLD_STATE.md", "| E01 | the elders | near | elder |", "| E01 | the guild | near | guild |"), write("tools/config.json", json.dumps(dict(CONFIG, thresholds={"world": {"near": 1}})))), "WORLD PRESSURE"),
    ("wire rested too long", "prewrite_board", chain(sub("foundation/PREWRITE_BOARD.md", "| W-BOUT · the bout | ALIVE | Ch01 | Ch01 |", "| W-BOUT · the bout | RESTED | Ch01 | — |"), write("tools/config.json", json.dumps(dict(CONFIG, thresholds={"world": {"near": 6}, "wire_rest_limit": 0})))), "RESTED TOO LONG"),
    ("deferred beat", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| retained |", "| deferred |"), "deferred"),
]


def run_layer(name, d):
    C.set_root(d)
    mod = importlib.import_module(name)
    return mod.run()


def main(exit_=True):
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        base = pathlib.Path(tmp) / "base"
        base.mkdir()
        build(base)
        print("== selftest ==")
        for name in run_all.LAYERS:
            rep = run_layer(name, base)
            if rep.fails:
                bad += 1
                print(f"  BASELINE FAIL {name}: {rep.fails[:2]}")
        if not bad:
            print(f"  baseline clean across {len(run_all.LAYERS)} layers")
        for title, layer, mut, needle, expect_red in MUTATIONS:
            d = pathlib.Path(tmp) / "m"
            shutil.rmtree(d, ignore_errors=True)
            shutil.copytree(base, d)
            mut(d)
            rep = run_layer(layer, d)
            hit = any(needle in m for m in rep.fails)
            if hit != expect_red:
                bad += 1
                print(f"  MISS  {layer}: '{title}' — expected {'red' if expect_red else 'green'}; fails={rep.fails[:2]}")
        for title, layer, mut, needle in WARN_PROBES:
            d = pathlib.Path(tmp) / "w"
            shutil.rmtree(d, ignore_errors=True)
            shutil.copytree(base, d)
            mut(d)
            rep = run_layer(layer, d)
            if not any(needle in m for m in rep.warns):
                bad += 1
                print(f"  MISS  {layer}: warn probe '{title}' did not warn; warns={rep.warns[:2]}")
    C.set_root(HERE.parent)
    covered = {m[1] for m in MUTATIONS} | {w[1] for w in WARN_PROBES}
    for name in run_all.LAYERS:
        if name not in covered:
            bad += 1
            print(f"  MISS  {name} has no mutation or warn probe")
    print(f"  selftest: {len(MUTATIONS)} mutations + {len(WARN_PROBES)} warn probes across {len(covered)} layers · {bad} problem(s)")
    if exit_:
        sys.exit(1 if bad else 0)
    return bad


if __name__ == "__main__":
    main()
