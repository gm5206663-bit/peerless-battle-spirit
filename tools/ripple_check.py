#!/usr/bin/env python3
"""tools/ripple_check.py — Layer 22: RIPPLE (every designed fact carries its consequences).

Learned from M-13 (message 10: "you degine he created martial techniques okey but what
you did in reputation") and from the house's Naagin RIPPLE registry (a changed fact must be
carried into every sentence it touches). A fact about the OC is not designed until its
consequences are written where they live.

Registry: foundation/design_ripples.json
  {"required": ["reputation", "relationships", "knowledge", "butterflies"],
   "design_file": "foundation/QIN_YAN_COMPLETE_DESIGN.md", "design_section": "## 16.",
   "skills_from": {"file": "foundation/OC_HISTORY.md", "section": "## §4"},
   "facts": [{"id": "DF-01", "fact": "...", "covers": ["skill name", ...],
              "reputation": {"file": "...", "section": "## §9", "term": "regex"} | {"none": "reason"},
              ...}]}
  RP1  a fact lacks a required dimension (neither a pointer nor a 'none' with a real reason)
  RP2  a pointer's file or section is missing, or the section does not carry the term
  RP3  a term regex does not compile
  RP4  the design file's ripple table and the registry disagree on which DF ids exist
  RP5  a skill in the OC's skills table is covered by no fact (a skill with no consequence)

Usage: python3 tools/ripple_check.py [--quiet]
"""
import json
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common as C  # noqa: E402

REG = "foundation/design_ripples.json"
DF = re.compile(r"^\|\s*(DF-\d+)\s*\|", re.M)


def section(text, head):
    """Text from the first line starting with `head` to the next heading of the same or higher level."""
    lines = C.strip_comments(text).split("\n")
    level = len(head) - len(head.lstrip("#"))
    out, on = [], False
    for ln in lines:
        if not on and ln.startswith(head):
            on = True
            out.append(ln)
            continue
        if on:
            m = re.match(r"^(#+)\s", ln)
            if m and len(m.group(1)) <= level:
                break
            out.append(ln)
    return "\n".join(out) if on else None


def first_cells(sec):
    rows = []
    for ln in sec.split("\n"):
        if ln.startswith("|") and not re.match(r"^\|\s*-", ln):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if cells and cells[0]:
                rows.append(cells[0])
    return rows[1:]  # drop the header row


def run():
    rep = C.Report("ripple_check (layer 22 · ripple)")
    raw = C.read(REG)
    if not raw:
        rep.bad(f"RP1 {REG} missing: designed facts have no consequence registry")
        return rep
    reg = json.loads(raw)
    required = reg.get("required", [])
    ids = []
    covered = set()
    for f in reg.get("facts", []):
        fid = f.get("id", "?")
        ids.append(fid)
        covered |= {c.lower() for c in f.get("covers", [])}
        for dim in required:
            ptr = f.get(dim)
            if not isinstance(ptr, dict):
                rep.bad(f"RP1 {fid} has no '{dim}' consequence")
                continue
            if "none" in ptr:
                if len(str(ptr["none"]).strip()) < 12:
                    rep.bad(f"RP1 {fid} '{dim}' is 'none' without a real reason")
                continue
            try:
                rx = re.compile(ptr.get("term", ""), re.I)
            except re.error as e:
                rep.bad(f"RP3 {fid} '{dim}' term does not compile: {e}")
                continue
            if not ptr.get("term"):
                rep.bad(f"RP1 {fid} '{dim}' pointer has no term")
                continue
            text = C.read(ptr.get("file", ""))
            if not text:
                rep.bad(f"RP2 {fid} '{dim}' points at missing file {ptr.get('file')!r}")
                continue
            sec = section(text, ptr.get("section", ""))
            if sec is None:
                rep.bad(f"RP2 {fid} '{dim}' section {ptr.get('section')!r} not found in {ptr['file']}")
                continue
            if not rx.search(sec):
                rep.bad(f"RP2 {fid} '{dim}': {ptr['file']} {ptr['section']} does not carry /{ptr['term']}/")
                continue
            rep.ok(f"{fid} {dim}")
    # RP4: the design table and the registry agree
    dtext = C.read(reg.get("design_file", ""))
    dsec = section(dtext, reg.get("design_section", "")) if dtext else None
    if dsec is None:
        rep.bad(f"RP4 design table {reg.get('design_file')} {reg.get('design_section')} not found")
    else:
        table_ids = set(DF.findall(dsec))
        for x in sorted(table_ids - set(ids)):
            rep.bad(f"RP4 {x} is in the design table but not in {REG}")
        for x in sorted(set(ids) - table_ids):
            rep.bad(f"RP4 {x} is in {REG} but not in the design table")
    # RP5: every skill has a consequence
    sk = reg.get("skills_from")
    if sk:
        stext = C.read(sk.get("file", ""))
        ssec = section(stext, sk.get("section", "")) if stext else None
        if ssec is None:
            rep.bad(f"RP5 skills table {sk.get('file')} {sk.get('section')} not found")
        else:
            for name in first_cells(ssec):
                if not any(c in name.lower() for c in covered):
                    rep.bad(f"RP5 skill '{name}' is covered by no designed fact: a skill with no consequence")
    return rep


if __name__ == "__main__":
    r = run()
    r.print(quiet="--quiet" in sys.argv)
    sys.exit(1 if r.fails else 0)
