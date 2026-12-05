# FOUNDATION — module index

**Owns: the index of foundation/: which module holds what, how they feed each other, and the order to read them in.**

`STORY.md` states the laws. These files hold the living state: the people, the plan, the positions, the secrets, the abilities and the divergence ledger. Every file here is named below (`tools/coherence_check.py` fails if one is missing).

---

## The modules

| File | Owns | Feeds |
|---|---|---|
| `ARC_01.md` | the arc plan: canon span → our chapters, bends, panels | each chapter card |
| `CAST.md` | the canon people of arc 1: who they are, what they want, their voice and panels | `WRITING.md` §3, §6; the cold read |
| `OC.md` | the OC, Qin Yan: profile, appearance, wants, voice law, never-list (O001–O018) | presence, voice, label checks |
| `OC_HISTORY.md` | Qin Yan's sixteen years before page one: year by year against Qin Nan's canon years, home, routine, skills, body, possessions, knowledge, secrets, reputation, expectations, the morning state, and the §0 completeness card (O019–O026; M-11) | `RELATIONSHIPS.md`, `KNOWLEDGE.md`, `BUTTERFLY_REGISTRY.md` §P, `MARTIAL_SOUL.md` §7.1; `tools/coherence_check.py` OCCARD |
| `LINSHUI.md` | the home ground of Arc 1: Qin family ranks, places, rules, calendar and pill economy; branch lines; Linshui City; the Longhu Mountains; the Fang family | `OC_HISTORY.md`, `WORLD_STATE.md`, `ARC_01.md` |
| `ADAPTATION_TALENT.md` | the OC's Adaptation Talent in its PBS-world version: translation law, mechanics, limits, personality tie, growth, page rules, God of War Soul locks | every OC scene; `TECHNIQUES.md`; `KNOWLEDGE.md` S-02 |
| `ADAPTATION_TALENT_LOG.md` | the Talent's milestone ledger (house §70 eight-part entries) and per-chapter Status Deltas | `OC_STATUS_PANEL.md` |
| `NATURAL_TALENTS.md` | the OC's innate gifts, separate from the Talent: the gifts the novel names and his three (physique, talent for the saber, comprehension), delegated to Sara (O029) | `OC_FOUNDATIONS.md` |
| `GOLDEN_BODY.md` | the OC's body method, the Pure Yang Golden Body (USER, messages 82, 84): conditions, golden energy refining five parts then the Full Body, no weakness, ungraded; completion as his constitution merged with the innate body; the soul's share; Yellow ninth at level nine, tenth inside Body Tempering; Prairie Fire Saber to high grade | `QIN_YAN_MASTER_DESIGN.md` |
| `MARTIAL_SOUL.md` | the OC's martial soul: True Self Martial Spirit with the Scarlet Flame Saber; the resonance law; grade; synergy map; ceremony butterflies | `OC_FOUNDATIONS.md` |
| `OC_FOUNDATIONS.md` | the nine-way separation of the OC's foundations, how they influence one another, and which canon powers stay canon's | `OC.md`, `OC_STATUS_PANEL.md` |
| `OC_STATUS_PANEL.md` | the full 34-row status panel (house §69) at each major checkpoint | `OC_PANEL.md` (the one-screen view) |
| `OC_SUGGESTIONS.md` | the record of every OC slot: his rulings, Sara's options, ★ picks and reasons | `OPEN.md` OPEN-01, 04, 09, 12–14 (all resolved) |
| `TECHNIQUES.md` | every ability, classified (canon and, later, the OC's) | `tools/technique_ledger.py` |
| `KNOWLEDGE.md` | who knows what: each secret, its holders, its discovery path | `tools/knowledge_check.py` |
| `RELATIONSHIPS.md` | the web between people, canon and ours | gate 4 |
| `TIMELINE.md` | the canon chronology, the branch point once ruled, forward arcs | `ARC_01.md`, `WORLD_STATE.md` |
| `WORLD_STATE.md` | who and what is where; the world registry | `tools/world_tick.py`, `tools/causal_review.py` |
| `ADAPTATION_MODULE.md` | the divergence rules: canon is the ore, the trajectory is ours | `ADAPTATION_LOG.md` |
| `ADAPTATION_LOG.md` | the dated ledger of every divergence (D##) | `tools/divergence_engine.py` |
| `SARA.md` | Sara's operating file and dated public ledger | `tools/check_sara.py` |
| `PREWRITE_BOARD.md` | the one page read before drafting: laws in force, LIVE WIRES, locks, footer contract | `tools/prewrite_board.py` (layer 21) |
| `BUTTERFLY_REGISTRY.md` | the forward duty of every divergence: owed debts (§A) and open lines (§B) | `tools/prewrite_board.py`; pairs with `ADAPTATION_LOG.md` |
| `ORIGINAL_SCENE.md` | the test that the OC has scenes of his own, its per-chapter record, his scene engines (seven, from the brief) | the chapter card's STAGING line; the cold read |
| `OC_PANEL.md` | the OC's one-screen status view, refreshed every sync from the footer (design state filled) | the writer, before each scene |
| `STORY_LAWS.md` | the nine writing laws (integration, scene ownership, presence, ensemble, realm gap, receiver, gains, symmetry, correction) in PBS form, with their checks | each chapter card; `PREWRITE_BOARD.md` |
| `ADVANTAGE_LEDGER.md` | Qin Yan's advantages and disadvantages against a normal Qin youth, the axes beside Qin Nan, and the placement rule | `OC_STATUS_PANEL.md`; every power claim |
| `QIN_YAN_MASTER_DESIGN.md` | **the one complete design of Qin Yan (message 55, rule 68):** who he is and his five traits, looks now and at each wall, True Self Martial Spirit (seven powers by stage, look at each grade, the Scarlet Flame Saber, grade rises), the Adaptation Talent (ten ways, growth, costs, who knows), seven gifts, martial skills and Reckoning Saber, realm road, what he carries, how it fits; wins over the files below where they differ |
| `QIN_YAN_COMPLETE_DESIGN.md` | Qin Yan's complete character design (house model: Hmm `XUAN_YUAN_COMPLETE_DESIGN`): stage by time, body, soul, Talent can/cannot, weapons as objects, techniques with boundaries and the marks each has left, combat benchmark against a baseline and the named cast, senses, skills outside fighting, fortune, future, his look in PBS's own style (text only, `canon/VISUAL_STYLE.md`), knowledge firewall, and §16 the ripple ledger |
| `STYLE_CANON.md` | the canon style as a checklist from the novel's own text (the canon narrator, crowd reactions, narrator exclamations, enemies' sneering thoughts, face-slapping) and Qin Yan's real voice inside it (message 49, rules 64–65) | `tools/voice_check.py` VOICE, SOFT, STYLE (gate 43) |
| `CANON_ENGINE.md` | how the canon makes things work underneath the style: the nine laws (cause stated, stakes through the ladder, every party answers with its reason, expectation broken and inferred, the hero's accounting, dialogue as argument, ties named, systems with numbers, the ladder of rank) and the templates every original fight, confrontation, ruling, relationship moment, reward, departure and cultivation session is built on (message 66, rule 71, M-46) | `tools/voice_check.py` ENGINE (gate 46) |
| `design_ripples.json` | the ripple registry: every designed fact about Qin Yan names where its reputation, relationship, knowledge and butterfly consequences are written. Checked by `tools/ripple_check.py` (M-13) |
| `completeness.json` | the completeness registry (rule 41): which authored people must have full cards and which fields; the shared designs that must exist (household tiers, family lines); the files where an open gap FAILS (rule 42, M-14; CAST, LINSHUI, OC_HISTORY, OC_STATUS_PANEL, OC, QIN_YAN_COMPLETE_DESIGN, RELATIONSHIPS, CHARACTER_STATS, STORY; since message 14 also MARTIAL_SOUL, ADAPTATION_TALENT, NATURAL_TALENTS, TECHNIQUES, KNOWLEDGE, OC_SUGGESTIONS, OC_FOUNDATIONS, ARC_01, BUTTERFLY_REGISTRY, POWER_MODEL: nineteen files); "Looks" is a required field (rule 43). Checked by `tools/completeness_check.py` |
| `CONTINUITY_NOTES.md` | the anchor sheet per chapter: canon anchor, timeline, location, each active character's state on entering | the draft's first page |
| `workspace_snapshot.json` | measured file inventory (`tools/file_inventory.py --write`); not a reading ledger | `--diff` at session start |

## How they fit

```
canon/facts.json (C### canon · O### ours)
      │
      ├─ OC · TECHNIQUES · KNOWLEDGE ──── who the OC is, what they can do, what they know
      │    └─ ADAPTATION_TALENT · MARTIAL_SOUL · NATURAL_TALENTS · OC_FOUNDATIONS · OC_STATUS_PANEL · ADAPTATION_TALENT_LOG
      ├─ CAST · RELATIONSHIPS ─────────── everyone else, and to each other
      ├─ TIMELINE · WORLD_STATE ───────── when and where
      ├─ ADAPTATION_MODULE · _LOG ─────── what changed because the OC exists
      ├─ BUTTERFLY_REGISTRY · PREWRITE_BOARD ── what the story still owes
      │
      └─ ARC_01 ── arranges all of it ──► chapter card ──► chapter ──► footer ──► tools
```

## Rule

A change isn't made until every dependent file changes in the same pass (RULES §5). When a fact row moves, these modules move with it, and `python3 tools/run_all.py` proves the joins still hold.

## Reading order (before a chapter)

1. `ARC_01.md`
2. `CAST.md`, `OC.md` and `OC_HISTORY.md` (the card must be green), then `ADAPTATION_TALENT.md` §9 and §12 (page rules and locks) and `OC_FOUNDATIONS.md`
3. `KNOWLEDGE.md`
4. `TECHNIQUES.md`
5. `TIMELINE.md`, `WORLD_STATE.md` and `LINSHUI.md`
6. `ADAPTATION_LOG.md` and `BUTTERFLY_REGISTRY.md`
7. `PREWRITE_BOARD.md` (last, so the board is fresh in mind)
8. `CONTINUITY_NOTES.md`: write the chapter's anchor sheet

Then run `python3 tools/brief.py --write`.
