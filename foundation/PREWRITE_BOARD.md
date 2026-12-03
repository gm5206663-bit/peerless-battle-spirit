# PREWRITE BOARD — read before every chapter

**Owns: the one page Sara reads before drafting: the laws in force, the live wires and their rest counts, the locks, the footer contract and the all-or-nothing state line. Its WIRES table is machine-read by `tools/prewrite_board.py`.**

<!-- SYNC: Chapter 04 -->

Learned from the Soul Land manifest: a chapter goes wrong when its writer starts from the last chapter instead of from the whole board. The board is short on purpose; everything on it points to the file that owns it.

---

## 1 · Laws in force (pointers, not copies)

| Law | Home |
|---|---|
| Canon facts only from rows; numbers only from `canon/CHARACTER_STATS.md` | `CANON.md` §6 |
| Divergence must derive; no forced canon, no forced divergence | `foundation/ADAPTATION_MODULE.md`, `foundation/BUTTERFLY_REGISTRY.md` |
| One mind per unit; panels sourced | `WRITING.md` §6 |
| A secret moves only through a discovery on the page | `foundation/KNOWLEDGE.md` |
| Realm is not combat strength | `canon/POWER_MODEL.md` §1 |
| The OC has scenes of his own, not only guest scenes | `foundation/ORIGINAL_SCENE.md` |
| Every chapter ends on a full footer | `RULES.md` §6 |
| Canon scenes keep their owners; presence, ensemble, realm gap, receiver, gains, symmetry | `foundation/STORY_LAWS.md` L1–L10 (L10: Qin Yan drives every chapter) |
| Power placement derives from him; speed tracked from footers | `foundation/ADVANTAGE_LEDGER.md` |

## 2 · The OC

**Qin Yan** (`foundation/OC.md`): sixteen, Qin branch line, male.
- **Voice:** playful · bold · ruthless when angered and pushed · adaptive · extremely loyal. Never a watcher.
- **Kit:** the True Self Martial Spirit (Yellow seventh rank, seven rays), the Scarlet Flame Saber as part of it, and the Talent, unnamed. Gifts: physique, talent for the saber, comprehension (O029); fire affinity (O030); bone root, saber sense, combat instinct (O031). Full absorption and the best foundation at every level (O032, O033).
- **After Ch02:** Body Tempering level three (level two before dawn, three by midnight on the head's twenty); the meeting settles the share after.
- **Pushes:** anyone who bends his father or touches his people.
- **Want:** Xuanling, then up. **Wound:** his father's bow. **Flaw:** doesn't stop at enough.

## 3 · LIVE WIRES

A wire is a planted thread the story owes a payoff: a hidden joy, a grudge, a promise, a clock. Each chapter's footer says which wires it SPENT (used on the page), which stay ALIVE (still owed) and which RESTED (deliberately not touched). A wire that rests too long is dropped without anyone deciding to drop it; `tools/prewrite_board.py` warns past the rest limit in `tools/config.json` (`wire_rest_limit`).

| Wire | Status | Planted | Last used | Note |
|---|---|---|---|---|
| W-QN-JOY · Qin Nan's hidden joy at a "trash" soul | ALIVE | canon Ch.1 (C009) | Ch02 | who could notice it: `foundation/KNOWLEDGE.md` S-01 |
| W-FORECAST · the Martial King forecast against the reading | ALIVE | canon (C011) | Ch01 | the height of his fall |
| W-SECT-CLOCK · the Xuanling selection | RESTED | canon (C012) | — | Arc 1's outside deadline |
| W-ELDER-LINE · the Great Elder's line pressing the head's | ALIVE | canon (C005, C019) | Ch04 | the council hall: the five hundred and the seventh's twenty in one quarrel (D11) |
| W-FATHER-BOW · Qin Shou bowing to the Great Elder's line | ALIVE | design (O017) | Ch03 | Qin Yan's wound; the push |
| W-SEVEN-RAYS · what a branch-line seventh rank does to the family | ALIVE | design (O009, `MARTIAL_SOUL.md` §7) | Ch04 | both lines court him on day 0; first genius of the Qin family; the head's summons (§7.2) |
| W-SABER-HAND · drawing the Scarlet Flame Saber into his own hand | RESTED | design (O008, `TECHNIQUES.md`) | — | an early technique to earn |
| W-TALLY-38 · bout thirty-eight, owed since the ceremony ("Thirty-eight is still owed") | ALIVE | Ch01 (D01) | Ch03 | Qin Nan now fights with a changed soul; Qin Yan's body notices before his mind (PB-10) |
| W-TEA-JAR · Lin Su's jar on Qin Nan's step | SPENT | Ch01 (D03) | Ch02 | found by Xiao Qin, drunk cold, answered in the pavilion (D07) |
| W-QIN-LU-BOW · Qin Lu's bow to Qin Shou across the court | SPENT | Ch01 (D02) | Ch03 | the offer came on day 4 and was refused (D12, registry A1 paid) |
| W-GREAT-ELDER-NO · the Great Elder's offer refused to Qin Lu's face; "The meeting will remember too" | ALIVE | Ch03 (D12) | Ch04 | the family meeting sets the share (registry A5); the Great Elder's line speaks against it there |
| W-PILL-POOL · a Yellow seventh rank's share against a pool of about a hundred, the head's promise and the 500 in one month | ALIVE | Ch02 (D05) | Ch03 | the 500 won on day 4 empties five months; the meeting sets the seventh's share (registry A5); the jar is spent (S-08) |
| W-EIGHTH · a Yellow eighth rank martial soul seen at the drained pool by a Great Elder's steward and two guards of the roster | ALIVE | Ch04 (D24, O043) | Ch04 | Qin Hong tells the family meeting all of it (D25); the Great Elder hears it first; what a Yellow eighth rank does to the family, the Fang and the city (`MARTIAL_SOUL.md` §5.10) |

Statuses: ALIVE (owed), SPENT (paid off, closed), RESTED (owed, deliberately held), DROPPED (closed by ruling; cite it).

## 4 · Locks

From `tools/config.json` "locks": no foreign ladders, no modern or game words in a cultivation voice, no OC name before OC.md places him. `tools/lint_prose.py` enforces them.

## 5 · Footer contract

Every accepted chapter ends with the `RULES.md` §6 footer: State, Butterflies shown, Wires (SPENT / ALIVE / RESTED), Panels, Discoveries, and SPECTATOR TEST. **The state line is all-or-nothing:** a footer that moves one field of state must restate every field, so `tools/state.py` never has to guess what stayed the same.

## 6 · Before you write (checklist)

1. `python3 tools/run_all.py` green, then `python3 tools/brief.py`.
2. Read this board, then `foundation/BUTTERFLY_REGISTRY.md` §A (what is owed).
3. Fetch the canon for the chapter's span as raw material (`canon/CANON_ACCESS.md`); fill its beats file.
4. Pick the wires this chapter spends; note the ones it rests and why.
5. Write. Then the voice pass, state, run_all, the sync ritual (`RULES.md` §5).
