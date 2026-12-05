# CANON — how we know it

**Owns: the evidence: what a witness is, which ones we have, what is contested and how it was ruled, what is ours, what was withdrawn, and the index of `canon/`.** The rows live in `canon/facts.json`.

---

## 1 · Witness classes

| Class | What it is | Can prove |
|---|---|---|
| **P** | the novel text itself, on the page | events, order, who knows what, wording (when actually read) |
| **P-R** | production record: release listings, numbering, staff | how and when the work was released; never story |
| **M** | the donghua or manhua | what a scene looks like and how it moves: faces, costume, rooms, light, blocking, fight shape. Also what happens on screen, when actually viewed |
| **T** | a translation of a passage | the shape of a line, not the original words |
| **S** | synopsis, plot record, encyclopaedia summary | beat order and who is present. **Never** dialogue or motive |
| **E** | encyclopaedic record: realm charts, author and publication data | realms, publication facts (provisional until P confirms) |
| **D** | distributor blurb | that the work exists |
| **A** | the author's own rulings and archive | what is **ours** (O-rows). Never canon |

**A summary is not a witness** (C1). Absence from a summary is not evidence of absence. **Independence is by publisher** (C3): two streaming pages copying iQIYI's synopsis are one witness (W-05).

## 2 · The witnesses

| ID | Source | Class | Consulted | Good for |
|---|---|---|---|---|
| W-01 | Peerless Battle Spirit novel by Jipin Yaonie (Qidian, Shuqi) | P | Ch.1 opening read on the page, 2026-12-03 (partial) | everything on the page |
| W-02 | Baidu Baike entry | E | read 2026-12-03 | publication data; provisional character data |
| W-03 | QQ Reading encyclopaedia | S | read 2026-12-03 | world tiers, realm list, factions, beat order |
| W-04 | the donghua (iQIYI; Sanjie Donghua, Zhonghui Donghua) | M | **viewed** (Season One, YouTube zbnNw5pRAn8: 0:00–67:15 as frames, C110; 67:15–104:30 as frames, C131; 104:30–116:30 frame by frame at one a second with every burned-in subtitle read, message 75, C133) | staging, faces, costume, movement; donghua-span events (the Mo Li–Xiao bet, C133) |
| W-05 | official series synopsis (mirrored) | S | read 2026-12-03 | arc beat order |
| W-06 | episode listings (mirrors) | P-R | read 2026-12-03 | release dates, numbering (provisional) |
| W-07 | manhua | M | not yet located | staging |
| W-08 | the author's rulings and archive | A | none yet | O-rows |

Do not claim a witness that was never consulted. When a source is read, its row here and in `canon/facts.json` change in the same pass.

## 3 · Contests and rulings

| Contest | Witnesses | Ruling |
|---|---|---|
| The town's name | W-01 Linshui City (C004) vs W-05 "Shuicheng" in the selection beat. W-05 itself says "Linshui City" for the Beihai siege | **Linshui City** provisionally (novel text; the blurb is self-inconsistent). Re-rule when W-04 is viewed (OPEN-02, OPEN-10) |
| Qin Nan's age at the lightning strike | W-01 Ch.1 fourteen vs W-02 Baike ten years old (ten) | **Fourteen.** The novel's own text governs (C008; C15) |
| How the God of War Soul wakes | W-02: he sacrifices his own soul at the ceremony. W-03: hidden in him, grows by devouring pills. W-01 ch.2–3 (read in full): that night, alone in his courtyard, he sacrifices the Red Flame Blade with the Soul Offering Art; next morning the soul is Yellow sixth rank and it devours pills to Yellow seventh rank. W-09 (ep.1 recap): That night, the same night | **Ruled: the novel (C023, C025).** Baike compresses; QQ's "devours pills" is true and comes after the waking (C010 stands, its mechanism now read) |
| The ceremony age | W-02 Baike: eighteen. W-01 ch.1: his years listed to sixteen, then the ceremony. W-09: the soul lodged "two years before" a strike at fourteen | **Sixteen** (C039, O003) |
| Qin Nan's self-made saber technique | W-01 ch.1: middle-grade. W-01 ch.5: power only low-grade | **Not ruled; a contest inside the novel** (C031). The page says "a saber technique of his own" |
| How Qin Tian pays for the 500 pills | W-01 ch.6: gives up his own monthly allotment for good. W-09 ep.4: trades his past merit | **The novel for the mechanism** (C028); both recorded |
| Qin Nan's maid or friend | W-09: Xiao Qin (maid). W-02: Xiao Qing (friend) | **Not merged** (C038) |
| Original publisher | W-02 Zhangyue/Migu vs W-03 Qidian (and a Qidian page exists) | Not a story contest; both recorded (C001) |
| Donghua season boundary | W-06 mirrors: "season 1, 180 episodes"; ep 181 airs 2026-06-09 | Provisional: season 2 starts at 181 (C018); confirm on iQIYI (P-003) |

**Standing rule (OPEN-02, resolved under delegation):** record both, rule each contest with the stronger witness for that kind of fact, and never blend.

## 4 · The facts ledger

`canon/facts.json` is the single source of truth. A row:

```json
{"id": "C009", "claim": "…", "class": "P", "witness": "W-01", "grade": "verified", "owner": "foundation/CAST.md", "status": "canon"}
```

Authored rows use `O###`, `status: "ours"`, an `authority` (USER, WORKING or INFERENCE) and the `ruling` that placed them (`OPEN-NN` or `USER-CONFIRMED`). Grades: **verified** (read on the page, viewed on screen, or the author's own word), **provisional** (secondary witness, or awaiting a re-read), **contested**, **withdrawn**, **rejected**.

## 5 · Never average

When two sources disagree: record the contest (§3), rule it, keep the ruling. An averaged detail exists in neither source and can't be checked against anything (C7).

## 6 · What a chapter may spend

Only a fact with a row. If the prose needs a fact no row holds, go back to the source and add the row first. Adaptation staging used on the page is noted in that chapter's `SCENE_COVERAGE_NNN.md` with its witness and, for looks, a `canon/visual_registry.json` reference.

## 7 · Corrections

A corrected fact is struck **in place, with the date**, in every file that stated it. Nothing is silently overwritten.

## 8 · Withdrawn and contested rows

| Row | Claim | Date | Why |
|---|---|---|---|
| — | none yet | — | — |

Withdrawn rows stay in `canon/facts.json` with their note. `tools/lint_prose.py` blocks their claims on the page.

## 9 · The canon/ folder

| File | Owns |
|---|---|
| `canon/facts.json` | every fact row (C### canon, O### ours) and the witness list |
| `canon/RESEARCH.md` | what has been read and viewed, what is owed, the reading plan |
| `canon/SOURCE_ARCHIVE.md` | the map of the PBS source editions (novel platforms, donghua, manhua) and what each did and didn't establish |
| `canon/SCENE_COVERAGE_001.md` | beat-by-beat coverage behind Chapter 01. One per chapter |
| `canon/SCENE_COVERAGE_002.md` | beat-by-beat coverage behind Chapter 02 (novel ch.3–5) |
| `canon/SCENE_COVERAGE_003.md` | beat-by-beat coverage behind Chapter 03 (novel ch.6–8) |
| `canon/SCENE_COVERAGE_004.md` | beat-by-beat coverage behind Chapter 04 (novel ch.9–11) |
| `canon/SCENE_COVERAGE_005.md` | beat-by-beat coverage behind Chapter 05 (novel ch.12–16) |
| `canon/SCENE_COVERAGE_006.md` | beat-by-beat coverage behind Chapter 06 (novel ch.17–20) |
| `canon/SCENE_COVERAGE_007.md` | beat-by-beat coverage behind Chapter 07 (novel ch.21–26) |
| `canon/SCENE_COVERAGE_008.md` | beat-by-beat coverage behind Chapter 08 (novel ch.27–30) |
| `canon/SCENE_COVERAGE_009.md` | beat-by-beat coverage behind Chapter 09 (novel ch.31–33) |
| `canon/SCENE_COVERAGE_010.md` | beat-by-beat coverage behind Chapter 10 (novel ch.34–36) |
| `canon/SCENE_COVERAGE_011.md` | beat-by-beat coverage behind Chapter 11 (novel ch.37–38) |
| `canon/SCENE_COVERAGE_012.md` | beat-by-beat coverage behind Chapter 12 (novel ch.39–40) |
| `canon/SCENE_COVERAGE_013.md` | beat-by-beat coverage behind Chapter 13 (novel ch.41–45) |
| `canon/SCENE_COVERAGE_014.md` | beat-by-beat coverage behind Chapter 14 (novel ch.46–50) |
| `canon/CANON_AUDIT_2026-12-03.md` | the dated founding canon audit (a record) |
| `canon/episodes.json` | the donghua episode map, checked by `tools/index_eps.py` |
| `canon/EPISODES.md` | the readable episode guide and arc mapping, with what has been viewed |
| `canon/visual_registry.json` | text-only visual references and original designs, checked by `tools/visual_desk.py` |
| `canon/VISUAL_WORKFLOW.md` | the method: observe, design originals separately, judge the prose; pictures never live in the workshop |
| `canon/VISUAL_STYLE.md` | how PBS is drawn: novel, manhua, motion comic, 3D donghua; how the cast looks in each; what that means for Qin Yan. Text only, V-cited |
| `canon/MANHUA_COVERAGE_CH1-5.md` | the manhua (kanman 107271, W-10) page by page for ch.1–5 (164 pages), as text; what each page shows and which C-row or V-row it fed. Ch.1 from a mirror of the same release (kanman CDN 403) |
| `canon/MANHUA_COVERAGE_CH11-30.md` | the manhua (kanman 107271, W-10) page by page for ch.11–32 (novel ch.8–20), as text, with the cross-check against the novel; C111, V-028 to V-039 |
| `canon/MANHUA_COVERAGE_CH33-38.md` | the manhua (kanman 107271, W-10) page by page for ch.33–38 (novel ch.21–27), as text: the lots, Qin Hai, Fang Rulong and Qin Li, Bai Heng's favour, Fang Yu, Xiao Qingxue's water-light, Fang Huo, the five; C116, V-045 |
| `canon/MANHUA_COVERAGE_CH39-41.md` | the manhua (kanman 107271, W-10) for ch.39–41 (novel ch.27–30), partial, as text: Fang Rulong's hammer, Xiao Qingxue's verdict, Changkong on his knees, the Qin defectors, the God of War Soul captioned Yellow sixth rank; unviewed pages marked |
| `canon/MANHUA_COVERAGE_CH42-44.md` | the manhua (kanman 107271, W-10) for ch.42–44 (novel ch.31–33), every sheet viewed, as text: the God of War Soul's six, seven, eight lights, the verdict and the sentence, the exile under the wall, the council hall, Xiao Qingxue's doubt |
| `canon/MANHUA_COVERAGE_CH45-48.md` | the manhua (kanman 107271, W-10) for ch.45–48 (novel ch.34–36), viewed as contact sheets: the road, the scroll, the two bets, the born martial fanatic, eight steps, the tournament named |
| `canon/MANHUA_COVERAGE_CH49-50.md` | the manhua (kanman 107271, W-10) for ch.49–50 (novel ch.37–38), viewed as contact sheets: the sect gate, the halls and rules, the plaza, Mo Li, the fire blast for the flute |
| `canon/MANHUA_COVERAGE_CH51-52.md` | the manhua (kanman 107271, W-10) for ch.51–52 (novel ch.39–40), viewed as contact sheets: Lin Zixiao and the flute, Huang Long, Qin Nan's saber intent, the elder, the ten days and the Technique Hall |
| `canon/MANHUA_COVERAGE_CH53-57.md` | the manhua (kanman 107271, W-10) for ch.53–57 (novel ch.41–45), viewed page by page: Old Shan, floor one, Lin Zixiao's challenge, the Blue Sea Crescent Stone and its colours, Lin Zixiao banned, the floor-three keeper and the token |
| `canon/MANHUA_COVERAGE_CH58-62.md` | the manhua (kanman 107271, W-10) for ch.58–62 (novel ch.46–52), viewed sheet by sheet: floor three and Gong Yang, saber intent perfected, the door and Mo Li's scheme, the War God Pupil and Xiao Leng, the plaza, the rules and the island (for Chapter 15) |
| `canon/DONGHUA_COVERAGE_S1.md` | the donghua Season One (YouTube zbnNw5pRAn8, official iQIYI Anime Asia upload) viewed as frames 0:00–83:15, episodes 1–11 (67:15–83:15 in message 48, C117, V-046); what each span shows, where it departs from the novel, and what the project borrows; C110, V-040 to V-044 |
| `canon/VISUAL_REVIEW.md` | generated by `python3 tools/visual_desk.py --write` |
| `canon/CHARACTER_STATS.md` | every canon number (age, soul grade, realm, feat) with its row; numbers we don't have |
| `canon/CULTIVATION_PACE.md` | the canon's cultivation speeds, pill worth and breakthrough timetable (novel ch.1–20, C089–C093) and the benchmark Qin Yan is held to (message 36) |
| `canon/MARTIAL_SOULS_IN_CANON.md` | what a martial soul is and does in PBS: 22 laws read from the novel (ch.1–32 and the later chapters read), every named soul and what it does, and what it means for Qin Yan's soul (message 56) |
| `canon/POWER_MODEL.md` | the canon ladders (soul grades, realms, world tiers) and the governing principle; Qin Yan's power law §6 |
| `canon/REALM_READINGS.md` | every on-page measurement: instrument, subject, value, canon or AU, who reacts |
| `canon/CANON_ACCESS.md` | which routes to the source work, when last tested, what is held, the next fetch |
| `canon/CANON_HAND.md` | the novel's own hand, learned from its text (rule 77, gate 50): stated reasons, stacked crowds, one-clause looks, plain similes; my manner it never uses |
| `canon/CANON_LEARNING_DOSSIER.md` | the mechanics learned from the source itself and what each changes; what is still unread |
| `canon/SAGAS.md` | the arc map of donghua and novel, research scope, and the divergence question per arc |
| `canon/FAR_CANON_DOSSIER.md` | the far reaches from summaries only, quarantined until a primary read |
| `canon/SOURCE_DOSSIER.md` | the per-episode source hunt and coverage matrix |
| `canon/EP001_BEATS.md` | episode 1's beat ledger (empty shell until viewed). One per episode as each is viewed |
| `canon/excerpts/` | short canon passages kept only for the copy check (`lint_prose.py` CANON COPY); never published prose |
| `foundation/GOLDEN_BODY.md` | Qin Yan's body method, the Pure Yang Golden Body (USER, messages 82, 84): canon basis (C135, C136), the three conditions, golden energy refining five parts then the Full Body, no weakness, ungraded; completion as his constitution merged with the innate body; the soul's share; Yellow ninth at level nine and tenth inside Body Tempering; golden patterns only after his own upgrades; Prairie Fire Saber to high grade; Engine card |
| `foundation/CANON_ENGINE.md` | the canon engine (rule 71, M-46): how the canon builds a fight, an exchange, an event and a design; §4 is the template every original beat and every design file's Engine card follows; gate 46 checks each scene's cause, stakes, answer and inference |
| `canon/kept_lines.json` | every spoken line of the corrected Chapters 01–09 (message 69 snapshot); gate 47 fails a rebuild that drops one without a `## Retired lines` reason (rule 73, M-48) |

## Where the downloaded study material lives (message 64)

The novel text once saved in `work_tmp/nov/`, the manhua pages from `work_tmp/mh/` and the donghua frames and clip from `work_tmp/dh/` are not in the workshop. Since 2026-12-04 they are in the private archive: on Drive, "Peerless Battle Spirit — Project (Current) / Workshop backups (2026-12-04)" (`scratch_scripts_and_fixes.tgz`, `research_manhua_pages.tgz`, `research_donghua_frames_and_clip.tgz`), and in the private GitHub repo `gm5206663-bit/peerless-battle-spirit-backups`. Older notes that cite `work_tmp/...` mean those archives. A later reading downloads to scratch outside the workshop, is viewed, and is deleted (rule 10).
