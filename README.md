# Peerless Battle Spirit · Peerless Battle Spirit — an OC fan fiction

**Owns: the map of the project: every top-level file and folder, every tool, and where to start.**

A Peerless Battle Spirit fan fiction with an original character, built on the author's house system (StoryOS v4.0 as practised in Against the Gods) and stewarded by **Sara**. The OC is **Qin Yan**, a Qin branch-line youth whose martial soul is himself (`foundation/OC.md`, `foundation/MARTIAL_SOUL.md`). The foundation, canon ledger and tools are ready; Chapter 01 waits on the author's word.

## Start here

1. `HANDOFF.md` if you are a new session; then `STATUS.md`: where it stands and what is next.
2. `OPEN.md`: what only the author decides, with Sara's suggestions.
3. `STORY.md`: the laws of this book.
4. `RULES.md`: the gates, the pass, the formats.
5. `python3 tools/run_all.py --selftest`: prove the tools, then run them.
6. `python3 tools/brief.py`: the next-chapter cockpit.

## Root files

| File | Owns |
|---|---|
| `00_USER_INSTRUCTIONS_LOG.md` | every word the author has said on this project, verbatim, with the rules drawn from it |
| `00_MISTAKES_LOG.md` | every mistake Sara made here, its root and its guard, so none happens twice |
| `README.md` | this map |
| `HANDOFF.md` | cold start for a new session: restore protocol, read order, chapter pipeline, canon-fetch card |
| `OPEN.md` | author-only decisions (OPEN-NN) |
| `STORY.md` | laws, world, names, clock, position, numbers |
| `RULES.md` | twenty-four gates, the pass, the sync ritual, chapter format, the twenty-two layers |
| `WRITING.md` | style band, voice, dialogue, emotion, fights, POV doctrine §6, scene craft §7 |
| `GLOSSARY.md` | every term, rank, realm, unit and stage of the canon in plain English; no Chinese anywhere (rule 55) |
| `LESSONS.md` | the lesson book, A–L; it never shrinks |
| `CANON.md` | witness classes, the registry, contests and rulings, the `canon/` index |
| `PROBLEMS.md` | every known problem (P-NNN), BLOCK, DEBT or RISK |
| `STATUS.md` | position, chapter ledger, current state, next step |
| `HISTORY.md` | the dated decision log (append-only) |
| `AUDIT_2026-12-04.md` | the full self-audit against canon and every message (message 54, M-39): findings, fixes, what is still owed |
| `STYLE_GOLD.md` | patterns measured from accepted chapters, motif and cliff banks (empty until a chapter is accepted) |
| `CRAFT.md` | non-canon practice specimens on the canon cast; never chapters |
| `AUDIT_2026-12-03.md` | the founding integrity audit (a record) |
| `GITHUB_PUSH.md` | how the tree goes to GitHub: what is excluded (`Sara/`), the exact push steps; the Drive mirror is "Peerless Battle Spirit — Project (Current)" (rule 44) |
| `MANIFEST.sha256` | the seal: one sha256 per file (`tools/seal.py`) |
| `.gitignore` | keeps `Sara/` and media out of any public tree |

## Folders

| Folder | Holds |
|---|---|
| `foundation/` | the living modules, including `QIN_YAN_MASTER_DESIGN.md` (the one complete design of Qin Yan, message 55) and the OC's file family (`OC.md`, `ADAPTATION_TALENT.md`, `MARTIAL_SOUL.md`, `NATURAL_TALENTS.md`, `OC_FOUNDATIONS.md`, `OC_STATUS_PANEL.md`, `ADAPTATION_TALENT_LOG.md`, `OC_SUGGESTIONS.md`, `GOLDEN_BODY.md`); index in `foundation/FOUNDATION.md` |
| `canon/` | the evidence; index in `CANON.md` §9 |
| `chapters/` | `Chapter_NN_*.md`, the reader's text only (title and titled scenes, rule 50); `notes/Chapter_NN_*.notes.md`, the workshop notes (card, claims, footer); and `ACCEPTED.json` (the author's acceptances, by hash) |
| `tools/` | the checker suite and support tools (below) |
| `Sara/` | Sara's private workshop: self-file, reading notes, sync map, study notes, the generated brief. Excluded from publishing |

## Tools

**The twenty-two layers** (`python3 tools/run_all.py`):

| # | Tool | Layer |
|---|---|---|
| 1 | `check.py` | the gate: cards, citations, facts, owners, this map, OC names, accepted hashes |
| 2 | `state.py` | state chain |
| 3 | `sync_audit.py` | sync markers; STATUS agrees with the footers |
| 4 | `lint_prose.py` | locks, confession, sentient forces, lecture, withdrawn claims, duplicates, canon copy; smells |
| 5 | `voice_check.py` | voice profile (reported) |
| 6 | `presence_audit.py` | the OC is never furniture |
| 7 | `divergence_engine.py` | divergence ledger, butterflies |
| 8 | `world_tick.py` | the world moves between chapters |
| 9 | `coverage_check.py` | every canon beat considered; donghua and novel inventoried |
| 10 | `check_sara.py` | the steward keeps her own file honest |
| 11 | `label_gate.py` | USER / CANON / WORKING / INFERENCE / OPEN |
| 12 | `knowledge_check.py` | who knows what |
| 13 | `technique_ledger.py` | every ability classified |
| 14 | `pov_check.py` | one mind per unit; panels sourced |
| 15 | `coherence_check.py` | the files work as one system |
| 16 | `publish_check.py` | public safety |
| 17 | `claim_gate.py` | screen hygiene; the reader's text clean (CLEAN); notes present (NOTES); claims anchored (ANCHOR) |
| 18 | `visual_desk.py` | visual references, text only |
| 19 | `index_eps.py` | the donghua episode index |
| 20 | `check_revision.py` | revisions to accepted chapters |
| 21 | `prewrite_board.py` | live wires, forward debts, registry ↔ ledger |
| 22 | `ripple_check.py` | every designed fact about the OC carries its consequences |
| 23 | `completeness_check.py` | every authored person has a full card (soul, realm, age, income, residence, routine, history, relation, reputation); Looks on every card; an open gap in a character file FAILS (rules 41–43, M-14) |

**Support:**

| Tool | Does |
|---|---|
| `_common.py` | the one reader every tool uses |
| `run_all.py` | runs all layers; `--selftest` red-tests first |
| `selftest.py` | mutation red-tests: 126 mutations and 4 warn probes across the 23 layers (from `python3 tools/selftest.py`) |
| `brief.py` | the next-chapter cockpit; `--write` saves it to `Sara/BRIEF_NEXT.md` |
| `accept.py` | records the author's acceptance (his words and the body hash) |
| `retire_lines.py` | after a rebuild, records each dropped kept line under '## Retired lines' with its reason and drops it from `canon/kept_lines.json` (gate 47) |
| `seal.py` | writes or verifies `MANIFEST.sha256` |
| `index_chapters.py` | lists chapters with status, words, scenes, canon base |
| `status_gen.py` | prints the machine half of STATUS from the live tree |
| `file_inventory.py` | measured inventory and the diff since last session |
| `causal_review.py` | read-only consequence questions before a big act |
| `watch_donghua.py` | how Sara watches the donghua: yt-dlp downloads only the needed span (360p), ffmpeg cuts one frame a second, and Pillow builds timestamped contact sheets plus subtitle strips that are read as images (`python3 tools/watch_donghua.py 140:00 145:00`); scratch goes in `/tmp/dh` and is deleted after |
| `studio_server.py` | the text-only study studio (`--port 8765`, binds 0.0.0.0) |
| `research_workbench.html` | the studio's page: sources, facts, decisions, problems, chapters, episodes, visual refs, notebook |
| `story_systems.json` | machine map of the twenty-two systems: layer, tool, home doc, the gates parsed from RULES.md §1 |
| `test_story_systems.py` | fails if story_systems.json drifts from RULES.md or run_all.py |
| `test_studio.py` | live smoke test of the studio on a temp copy: page, summary, notebook refusals |
| `config.json` | names, windows, locks, state lines, action profiles; the OC block holds Qin Yan (O014) |
| `floors.json` | floors that only rise: ledger entries, lesson rows, mistake rows |

## Drive only

Archives, old versions and backups live on Drive, never in this workshop (his rule, 2026-12-03). `tools/check.py` fails if an archive folder appears here.

## Language

English narration that keeps native names and terms; natural chapters of 1,800–6,000 words, each carrying its whole canon span (`STORY.md` §7).
