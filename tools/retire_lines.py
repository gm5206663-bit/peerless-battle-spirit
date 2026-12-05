"""tools/retire_lines.py: record every kept_lines.json line a rebuild dropped (gate 47, rule 73) under the
chapter notes' '## Retired lines' with its reason, then drop them from the kept list (the notes keep the record).
Usage: python3 tools/retire_lines.py <chapter file stem> "<reason>"   (the reason must name the user's order)"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
stem, why = sys.argv[1], sys.argv[2]
prose_p = ROOT / "chapters" / f"{stem}.md"
notes_p = ROOT / "chapters" / "notes" / f"{stem}.notes.md"
k_p = ROOT / "canon" / "kept_lines.json"
k = json.loads(k_p.read_text(encoding="utf-8"))
prose = prose_p.read_text(encoding="utf-8")
key = "Chapter_" + stem.split("_")[1]
already = set(re.findall(r'^- "(.+?)" · why: ', notes_p.read_text(encoding="utf-8"), re.M))
gone = [q for q in k.get(key, []) if q not in prose and q not in already]
stale = [q for q in k.get(key, []) if q not in prose and q in already]
notes = notes_p.read_text(encoding="utf-8")
if gone:
    block = "\n".join(f'- "{q}" · why: {why}' for q in gone) + "\n"
    if "## Retired lines" in notes:
        i = notes.index("## Retired lines")
        j = notes.find("\n## ", i + 5)
        j = len(notes) if j < 0 else j
        notes = notes[:j].rstrip("\n") + "\n" + block + "\n" + notes[j:].lstrip("\n")
    else:
        i = notes.index("## Footer")
        notes = notes[:i] + "## Retired lines\n\nSpoken lines a rebuild changed, each with its reason (gate 47, rule 73).\n\n" + block + "\n" + notes[i:]
    notes_p.write_text(notes, encoding="utf-8")
k[key] = [q for q in k.get(key, []) if q in prose]
if stale:
    print(f"{stem}: {len(stale)} already retired, dropped from the kept list")
k_p.write_text(json.dumps(k, indent=1) + "\n", encoding="utf-8")
print(f"{stem}: {len(gone)} retired, {len(k[key])} kept")
