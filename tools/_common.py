#!/usr/bin/env python3
"""tools/_common.py — the single reader every PBS tool goes through.

One format, one parser (LESSONS G1: one source of truth holds for code too).
If the chapter format changes, it changes here and nowhere else.

Chapter file (RULES §6):

    # Chapter NN — Title
    ```card
    STATUS: skeleton | draft | unaccepted | accepted
    CANON BASE: <donghua episodes and/or novel chapters this chapter stands on>
    EVIDENCE: I | II | III
    WITNESS: W-01, W-02 ...
    STAGING: <WORKING rows used on the page, or "none">
    OC PRESENT: yes | no — <cause>
    ```
    <prose; every scene opens with a '## ' title (rule 48); pov_check fails an untitled scene>
    ## Footer
    ### State            - <Line>: <value>   (every config state line; 'HELD' allowed)
    ### Butterflies shown - B1 <cause> -> <effect> [D##]
    ### Wires            SPENT: ... | ALIVE: ... | RESTED: ...
    ### Panels           - U1 <focal> — <source>
    ### Discoveries      - S-NN <who> -> <how>
    SPECTATOR TEST: PASS | FAIL
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Fact ids: C### canon · O### ours · W-NN witness · D## divergence · S-NN secret · E## world entity
FACT_ID = re.compile(r"\b([CO]\d{3})\b")
LABELS = {"USER", "CANON", "WORKING", "INFERENCE", "OPEN"}


def set_root(path):
    """Point every tool at another tree (selftest runs on temporary copies)."""
    global ROOT
    ROOT = pathlib.Path(path)


def root():
    return ROOT


def read(rel):
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def table(text, heading):
    """Rows (as cell lists) of the first markdown table under '## heading'.
    The header row and the |---| rule are skipped; HTML comments (examples) are ignored."""
    text = strip_comments(text)
    m = re.search(r"(?m)^##\s+" + re.escape(heading) + r"\s*$", text)
    if not m:
        return None
    rows, started = [], False
    for line in text[m.end():].splitlines():
        s = line.strip()
        if s.startswith("## "):
            break
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not started:
                started = True          # header row
                continue
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            rows.append(cells)
        elif started and s and not s.startswith("|"):
            if rows:
                break
    return rows


def problems():
    """Live rows of PROBLEMS.md: | P-NNN | Kind | Status | ... | (examples in comments ignored)."""
    out = []
    for line in strip_comments(read("PROBLEMS.md")).splitlines():
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.fullmatch(r"P-\d{3}", cells[0]):
            out.append(cells)
    return out


def opens():
    """OPEN.md entries: {'OPEN-01': 'AWAITING' | 'RESOLVED' | ...} read from '### OPEN-NN — ... [STATE]'."""
    out = {}
    for m in re.finditer(r"(?m)^###\s+(OPEN-\d{2})\b[^\n]*\[(\w[\w -]*)\]", read("OPEN.md")):
        out[m.group(1)] = m.group(2).strip().upper()
    return out


def config():
    p = ROOT / "tools" / "config.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def facts():
    p = ROOT / "canon" / "facts.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def fact_rows():
    data = facts()
    rows = {}
    for r in data.get("facts", []) + data.get("authored_facts", []):
        if isinstance(r, dict) and "id" in r:
            rows[r["id"]] = r
    return rows


def witnesses():
    return {w["id"]: w for w in facts().get("witnesses", []) if isinstance(w, dict) and "id" in w}


class Chapter:
    """A chapter is two files (rule 50, M-18):
    chapters/Chapter_NN_*.md              the reader's text only: '# Chapter NN — Title' and titled scenes
    chapters/notes/Chapter_NN_*.notes.md  the workshop's notes: the card, '## Claims', '## Footer'
    A chapter with no notes file is read the old way (card and footer inline) so claim_gate can flag it."""

    def __init__(self, path):
        self.path = path
        self.name = path.name
        m = re.search(r"Chapter_(\d+)", path.name)
        self.num = int(m.group(1)) if m else 0
        self.notes_path = path.parent / "notes" / (path.stem + ".notes.md")
        self.raw = path.read_text(encoding="utf-8")
        self.meta = self.notes_path.read_text(encoding="utf-8") if self.notes_path.exists() else ""
        self.text = self.raw + ("\n" + self.meta if self.meta else "")
        src = self.meta or self.raw
        cm = re.search(r"```card\s*\n(.*?)```", src, re.S)
        self.card_text = cm.group(1) if cm else ""
        self.card = {}
        for line in self.card_text.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                self.card[k.strip().upper()] = v.strip()
        self.status = self.card.get("STATUS", "draft").split()[0].lower() if self.card.get("STATUS") else "draft"
        if self.meta:
            body = self.raw
            fcut = self.meta.find("## Footer")
            self.footer = self.meta[fcut:] if fcut != -1 else ""
            cut = body.find("## Footer")
            self.prose = body[:cut] if cut != -1 else body
        else:
            body = self.raw[cm.end():] if cm else self.raw
            cut = body.find("## Footer")
            self.prose = body[:cut] if cut != -1 else body
            self.footer = body[cut:] if cut != -1 else ""
        self.reader_text = re.sub(r"\A\s*# Chapter[^\n]*\n", "", self.raw)
        self.prose = strip_comments(self.prose)
        self.prose = re.sub(r"\A\s*# Chapter[^\n]*\n", "", self.prose)

    def claims(self):
        """[{unit, kv, anchor}] from the notes' '## Claims' list:
        - U1 · fact=C003 · "had to awaken a martial soul first"
        Legacy inline <!-- CLAIM: ... --> comments are returned with unit 0 and no anchor."""
        out = []
        m = re.search(r"(?ms)^## Claims\s*\n(.*?)(?=^## |\Z)", self.meta)
        for line in (m.group(1).splitlines() if m else []):
            lm = re.match(r"\s*-\s*U(\d+)\s*·\s*(.+?)\s*·\s*\"(.+)\"\s*$", line)
            if lm:
                out.append({"unit": int(lm.group(1)), "kv": dict(re.findall(r"(\w+)=([^\s;·]+)", lm.group(2))), "anchor": lm.group(3), "line": line.strip()})
            elif line.strip().startswith("-"):
                out.append({"unit": -1, "kv": {}, "anchor": "", "line": line.strip()})
        for raw in re.findall(r"<!--\s*CLAIM:\s*([^>]+?)\s*-->", self.raw):
            out.append({"unit": 0, "kv": dict(re.findall(r"(\w+)=([^\s;]+)", raw)), "anchor": "", "line": raw})
        return out

    @property
    def is_skeleton(self):
        return self.status == "skeleton"

    def scenes(self):
        """[(heading, text)] split on '---' lines or '## ' headings."""
        parts = re.split(r"(?m)^\s*(?:---\s*|## [^\n]*)$", self.prose)
        heads = re.findall(r"(?m)^\s*(?:---\s*|## ([^\n]*))$", self.prose)
        out = []
        for i, part in enumerate(parts):
            if part.strip():
                head = heads[i - 1] if 0 < i <= len(heads) else ""
                out.append(((head or "").strip(), part))
        return out

    def units(self):
        """POV units: scenes further split on a focal-break line '* * *'."""
        out = []
        for _, sc in self.scenes():
            for u in re.split(r"(?m)^\s*\*\s\*\s\*\s*$", sc):
                if u.strip():
                    out.append(u)
        return out

    def footer_section(self, title):
        m = re.search(r"### " + re.escape(title) + r"\s*\n(.*?)(?=\n### |\Z)", self.footer, re.S | re.I)
        return m.group(1) if m else ""

    def state(self):
        out = {}
        for line in self.footer_section("State").splitlines():
            m = re.match(r"\s*-\s*\**([^:*]+?)\**\s*:\s*(.+)$", line)
            if m:
                out[m.group(1).strip()] = m.group(2).strip()
        return out

    def butterflies(self):
        return re.findall(r"(?m)^\s*-\s*\**B\d+\**\s+.+$", self.footer_section("Butterflies shown"))

    def cited(self):
        return set(FACT_ID.findall(self.text))


def chapters(include_skeletons=True):
    d = ROOT / "chapters"
    if not d.is_dir():
        return []
    chs = sorted((Chapter(p) for p in d.glob("Chapter_*.md")), key=lambda c: c.num)
    return chs if include_skeletons else [c for c in chs if not c.is_skeleton]


def words(text):
    return re.findall(r"[A-Za-z\u00C0-\u024F\u4e00-\u9fff'’-]+", text)


def sentences(text):
    text = re.sub(r"\b(Mr|Mrs|Ms|Dr|St)\.", r"\1", text)
    return [s for s in re.split(r"(?<=[.!?…])\s+|\n{2,}", text) if s.strip()]


def mentions(text, probes):
    low = text.lower()
    return any(p.lower() in low for p in probes if p)


def oc_configured():
    return bool(config().get("oc", {}).get("names"))


class Report:
    """Uniform PASS / WARN / FAIL so run_all aggregates honestly."""

    def __init__(self, layer):
        self.layer = layer
        self.passes, self.warns, self.fails = [], [], []

    def ok(self, m):
        self.passes.append(m)

    def warn(self, m):
        self.warns.append(m)

    def bad(self, m):
        self.fails.append(m)

    def print(self, quiet=False):
        print(f"== {self.layer} ==")
        if not quiet:
            for m in self.passes:
                print("  PASS ", m)
        for m in self.warns:
            print("  WARN ", m)
        for m in self.fails:
            print("  FAIL ", m)
        print(f"  {self.layer}: {len(self.fails)} FAIL · {len(self.warns)} WARN · {len(self.passes)} PASS")
        return 1 if self.fails else 0


def cli(run):
    """Standard main(): python3 tools/x.py [--quiet]"""
    import sys
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))
