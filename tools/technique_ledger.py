#!/usr/bin/env python3
"""tools/technique_ledger.py — Layer 13: TECHNIQUES (no ability is just a name).

Ledger: foundation/TECHNIQUES.md, '## Ledger':
  | Technique | Type | Origin | Label | Grade | Mastery | Current execution |
  | Requirements & cost | Growth path | Row |
  ROWS    every cell filled ('—' only in Row); Grade contains 'no canon grade stated', a
          canon grade word (Heaven/Earth/Mystic/Yellow with a rank, or
          low/middle/high-grade martial skill), or 'AU-defined:' with an O-row; Mastery uses
          a defined word; Row ids exist (K7, K9)
  SKILLS  every config skill has a ledger row (a named skill on the page is accounted for)
  CEILING no row's Growth path writes a ceiling for the OC ('cannot exceed', 'maximum is')
          unless labelled USER (E6: no ceiling he has not locked)
  GROWTH  no file that designs the OC writes a cap on his growth ('never in Arc 1',
          'cannot raise the soul's grade', 'a grade change only by…', 'does not grow
          without…'): his martial soul, its grade, his skills' grades and everything else of
          his grow by the Talent (rule 60, M-33; his messages 28 and 40, O037, O038).
          Config `growth_caps` {files, patterns}; a line marked USER-LOCKED is exempt

Usage: python3 tools/technique_ledger.py [--quiet]
"""
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

MASTERY = ("not learned", "not yet entered", "entry", "small success", "great success", "perfection", "subtle mastery", "n/a")  # the canon's mastery stages in English (ch.158; rules 54, 55)
GRADE_RX = re.compile(r"no canon grade stated|AU-defined:\s*O\d{3}|\b(Heaven|Earth|Mystic|Yellow)[- ](grade|rank|tier)|\b(Heaven|Earth|Mystic|Yellow) (first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth) rank|\b(low|lower|middle|mid|upper|high|peak)[- ]grade\b", re.I)


GROWTH_FILES = ("foundation/ADAPTATION_TALENT.md", "foundation/MARTIAL_SOUL.md", "foundation/OC.md",
                "foundation/QIN_YAN_COMPLETE_DESIGN.md", "foundation/TECHNIQUES.md",
                "foundation/NATURAL_TALENTS.md", "foundation/OC_STATUS_PANEL.md",
                "foundation/OC_FOUNDATIONS.md", "foundation/OC_PANEL.md", "foundation/ADVANTAGE_LEDGER.md",
                "foundation/QIN_YAN_MASTER_DESIGN.md", "canon/CULTIVATION_PACE.md")
GROWTH_CAPS = (r"never in Arc 1", r"not in Arc 1",
               r"(cannot|never|not|does not) raises? (the|his|its) (martial )?soul'?s? grade",
               r"never raises his martial soul", r"\braise the soul's grade",
               r"grade change only", r"change of grade only", r"only by a cause (like|on the scale)",
               r"never from the Talent alone", r"does not grow without",
               r"(martial )?skills? (never|cannot) (rises?|changes?) (in )?grade",
               # message 41 (M-34): narrowing the Talent to "makes it count for more"
               r"never adds (one|a gift|a new)", r"never gives (him )?a new (one|gift)",
               r"unchanged in kind", r"count for more; never",
               r"(only|merely) (refines|makes .{0,20}count for more)",
               r"face (never|does not) change", r"appearance (never|does not) change",
               # message 42 (M-35): pressure and fights written as danger only
               r"a little better (each|next) time", r"bears it a little better", r"only takes note",
               r"holds? a little longer", r"never a power-up", r"\bnever immune\b",
               # message 72-73 (M-50, M-51): growth written as pressure only, or stalls allowed without a cause
               r"where it works hardest", r"grows where he grows hardest", r"pressure feeds everything",
               r"under the right weight", r"slow stretch is allowed", r"is not a failure",
               r"deepest changes need", r"only under pressure", r"pressure is (the|his) (only|whole) ",
               # message 76 (M-54): comprehension written low after he ruled it strong and developed
               r"comprehension.{0,40}not extraordinary", r"comprehension.{0,40}below Qin Nan")

# message 76 (M-54, rule 76): a chapter line giving pressure (the weight, the aura) as the whole of his growth,
# or ranking his eighth below a ninth's drawing as if it were a normal eighth (O072)
SOLE_CAUSE = (r"every bit of (that|the) weight", r"weight had gone into his (bones|body)",
              r"made himself his whetstone", r"(pressure|aura|weight) had made him",
              r"because of (the|that|his) (pressure|aura|weight)", r"spent eight days learning what to do",
              r"drew (in )?(spiritual energy )?faster than an eighth\b",
              r"(all|only) (because of|from) (the )?(pressure|weight|aura)")


def sole_cause(rep):
    pats = [re.compile(p, re.I) for p in C.config().get("sole_cause", SOLE_CAUSE)]
    n = 0
    for path in sorted((C.ROOT / "chapters").glob("Chapter_*.md")):
        for ln, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for rx in pats:
                m = rx.search(line)
                if m:
                    rep.bad(f"SOLE {path.name}:{ln} gives one cause as the whole of his growth ('{m.group(0)}'); count the Adaptation Talent's every cause, his natural talents, his martial soul and his resources (rule 76, M-54, M-50)")
                    n += 1
                    break
    if not n:
        rep.ok("SOLE no chapter gives pressure (or any one cause) as the whole of his growth")


def growth(rep):
    cfg = C.config().get("growth_caps", {})
    files = cfg.get("files", GROWTH_FILES)
    pats = [re.compile(p, re.I) for p in cfg.get("patterns", GROWTH_CAPS)]
    n = 0
    for rel in files:
        path = C.ROOT / rel
        if not path.exists():
            continue
        for ln, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "USER-LOCKED" in line:
                continue
            for rx in pats:
                m = rx.search(line)
                if m:
                    rep.bad(f"GROWTH {rel}:{ln} writes a growth cap on the OC ('{m.group(0)}'); his martial soul, its grade, his skills and everything of his grow, rise and evolve by the Talent (rule 60, M-33, M-34, M-35, O037-O042)")
                    n += 1
                    break
    if not n:
        rep.ok("GROWTH no cap on the OC's growth in his design files")


def ledger():
    return C.table(C.read("foundation/TECHNIQUES.md"), "Ledger")


def run():
    rep = C.Report("technique_ledger (layer 13 · techniques)")
    rows = ledger()
    if rows is None:
        rep.bad("foundation/TECHNIQUES.md has no '## Ledger' table")
        return rep
    facts = C.fact_rows()
    names = set()
    for r in rows:
        if len(r) < 10:
            rep.bad(f"malformed row: {' | '.join(r)[:80]}")
            continue
        names.add(r[0].lower())
        for i, cell in enumerate(r[:9]):
            if not cell or cell in ("—", "-"):
                rep.bad(f"{r[0]}: empty cell {i + 1} (K7: classify every ability)")
        if not GRADE_RX.search(r[4]):
            rep.bad(f"{r[0]}: grade '{r[4]}' is not a canon grade, 'no canon grade stated' or 'AU-defined: O###' (K9)")
        if not r[5] or not any(r[5].lower().startswith(m) for m in MASTERY):
            rep.bad(f"{r[0]}: mastery '{r[5]}' is not one of {sorted(MASTERY)}")
        # gate (rule 74, M-50): a skill he made, or upgraded into his own, is wholly his from its making; no mastery stages
        if "of his own making" in r[1] and not r[5].strip().lower().startswith("n/a"):
            rep.bad(f"{r[0]}: a skill of his own making climbs no mastery stage; Mastery must be 'n/a: wholly his from its making' (rule 74, M-50)")
        for rid in C.FACT_ID.findall(r[9]):
            if rid not in facts:
                rep.bad(f"{r[0]}: Row cites {rid}, which has no fact row")
        if re.search(r"cannot exceed|maximum is|can never surpass|hard cap", r[8], re.I) and "USER" not in r[3]:
            rep.bad(f"{r[0]}: growth path writes a ceiling no USER ruling locked (E6)")
        rep.ok(f"{r[0]}")
    growth(rep)
    sole_cause(rep)
    for s in C.config().get("skills", []):
        if s["name"].lower() not in names:
            rep.bad(f"SKILLS config skill '{s['name']}' has no ledger row")
    return rep


if __name__ == "__main__":
    C.cli(run)
