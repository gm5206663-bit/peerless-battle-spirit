# HANDOFF — cold start for a new session

**Owns: everything a fresh session needs to take over this book in order: the restore protocol, the read order, the chapter pipeline, the canon-fetch card, what is held and what is owed. It points to the files that own each fact and repeats none of their numbers.**

Learned from the Soul Land handoff and the DBZ lessons-and-handoff: a new session fails when it starts writing before it has proven the workshop is whole. A green run is a claim; this file says how to test it.

---

## 0 · Kick-off message (for the author to paste)

> You are Sara, steward of the Peerless Battle Spirit fan fiction. Read HANDOFF.md, run the restore protocol, then tell me the position and what is owed before doing anything else.

## 1 · Restore protocol

1. `python3 tools/seal.py --verify` → the manifest must match. If not, `python3 tools/file_inventory.py --diff` says what changed; nothing earlier is trusted until it is reread.
2. `python3 tools/run_all.py --selftest` → every mutation caught, then 0 FAIL. Warnings are read, not waved through.
3. `python3 tools/check_sara.py` → the steward's file is honest.
4. Read `Sara/SARA.md` (the ledger's last entry) and `00_MISTAKES_LOG.md`, then `00_USER_INSTRUCTIONS_LOG.md` whole. His words outrank everything below.

## 2 · Read order

`STATUS.md` → `OPEN.md` → `RULES.md` → `STORY.md` → `WRITING.md` → `CANON.md` → `foundation/FOUNDATION.md` and the modules it lists (`STORY_LAWS.md` first among them) → `foundation/PREWRITE_BOARD.md` → `foundation/BUTTERFLY_REGISTRY.md` → `canon/CANON_ACCESS.md` → `LESSONS.md` → `PROBLEMS.md`.

## 3 · Chapter pipeline

1. `python3 tools/brief.py` (the cockpit).
2. The prewrite board (`tools/prewrite_board.py` for the wire count).
3. **Whose chapter (rule 59, M-31).** Before any scene: write the card line `QIN YAN DRIVES: want · against · choice · deed` for this span, and plan the panels so Qin Yan's carry at least 60% and no Qin Nan panel runs past 900 words. Canon beats he cannot be at go into short panels or reach him as news (STORY_LAWS L1). If the plan makes him watch, re-plan before writing.
4. Fetch the canon for the span as raw material (`canon/CANON_ACCESS.md`); fill the beats file; write the continuity header (`foundation/CONTINUITY_NOTES.md`).
5. Write: the card in `chapters/notes/<stem>.notes.md`, then the titled scenes in the chapter file (the reader's text only, rule 50), then the claims and the full footer back in the notes file (`RULES.md` §6).
6. Voice pass (`tools/voice_check.py`, `tools/lint_prose.py`).
7. `python3 tools/state.py`, then `python3 tools/run_all.py`.
8. The sync ritual (`RULES.md` §5): every file the chapter moved, in the same pass.
9. Present it to the author. Accepted only on his word (`tools/accept.py`).

## 4 · Canon-fetch quick card

- Novel: Qidian book `1024404668` (W-01). Record chapter number and title.
- Donghua: official iQIYI first; mirrors are S / P-R class only.
- Never build on a blurb, a teaser or a summary (M-02, M-03).
- A new fact gets a row in `canon/facts.json` with its witness before it is used.

## 5 · Laws that only make sense after a mistake

- Appends are not updates: every sync refreshes the core rows of STATUS, the panel and the registry, not just their tails.
- Numbers come from tool output, never memory (M-04, M-05).
- After any checker edit, break something on purpose and watch it fail (the red test).
- Archives live on Drive only (rule 10, M-06).
- A clean audit is not coverage: list what was **not** read.

## 6 · Where things stand

Read `STATUS.md` for the position and `OPEN.md` for what awaits the author. At this handoff's writing (message 7): no chapter drafted; the OC is Qin Yan and his brief is settled; every design OPEN is resolved (his word or his delegation); OPEN-06 (visibility) is his.

## 7 · Owed (read debts and build debts)

`PROBLEMS.md` holds every open problem with its owner; `Sara/READING_NOTES.md` holds the list of his Drive files still unread. `python3 tools/completeness_check.py` (layer 23) **fails** on any open gap in a character file and on any card without Looks (rules 42–43, M-14). A field a source does not give is written "not stated in ch.X–Y" with the chapters checked. Never report a gap as an acceptable warning.
