# RULES — the definition of done, the pass, and the formats

**Owns: what "done" means (the gates), the pass that produces a chapter, the sync ritual, the chapter card and footer formats, and the map of the twenty-two tool layers.**

A chapter is never "done" because a tool printed green. Green is a claim about the tools (LESSONS H1). Done is every gate below plus the author's word, and only his word makes a chapter *accepted* (G8).

---

## 1 · The gates

| # | Gate | Held by |
|---|---|---|
| 1 | The chapter has a card: STATUS and CANON BASE | `check.py` |
| 2 | Every fact the prose spends has a row; no withdrawn, rejected or contested row is spent | `check.py`, `claim_gate.py` |
| 3 | The canon span was read or viewed for this chapter, beat by beat: `canon/SCENE_COVERAGE_NNN.md` has no `pending read` | `coverage_check.py` |
| 4 | Every OC ability, growth step or relationship has an O-row and a path to being true | `label_gate.py`, `technique_ledger.py` |
| 5 | The state footer carries every state line; nothing falls without a cause | `state.py` |
| 6 | The card declares EVIDENCE, WITNESS, STAGING, OC PRESENT | `check.py` |
| 7 | Every divergence is in the ledger with a cause and a ruling; butterflies are shown on the page | `divergence_engine.py` |
| 8 | The world moved: every pressure is answered or knowingly held | `world_tick.py` |
| 9 | Nobody knows what they haven't learned | `knowledge_check.py` |
| 10 | Every unit has one mind; every borrowed panel has a source | `pov_check.py` |
| 11 | Locks clean: no banned cliff, absolute, false realm, game word, sentient soul, confession | `lint_prose.py` |
| 12 | Voice matches the voice law (OC and cast) | `voice_check.py` (reported) and the cold read |
| 13 | **The cold read:** the whole chapter read as a reader, once, after the tools | Sara, by eye |
| 14 | The OC is present and acting, never furniture; the spectator test is honest | `presence_audit.py` |
| 15 | Every dependent file changed in the same pass (§5) | `sync_audit.py` |
| 16 | WORKING designs used on the page are named on STAGING | `label_gate.py` |
| 17 | The screen stays out of the story: no episode numbers or animation labels | `claim_gate.py` |
| 18 | Visual claims come from observed references; originals are labelled original | `visual_desk.py` |
| 19 | Every episode a card names is in the episode index | `index_eps.py` |
| 20 | The files agree with each other: paths, indexes, resolved OPENs | `coherence_check.py` |
| 21 | Nothing private or secret in the public tree | `publish_check.py` |
| 22 | An accepted chapter changes only with a REVISION record that quotes him | `check.py`, `check_revision.py` |
| 23 | Every live wire is accounted for in the footer (SPENT / ALIVE / RESTED) and on the prewrite board; every active divergence has a forward line in the butterfly registry; no debt is overdue | `prewrite_board.py` |
| 24 | Every designed fact about the OC carries its consequences into reputation, relationships, knowledge and butterflies, and every skill he has is one of those facts (M-13) | `ripple_check.py` |
| 25 | Every authored person carries a full card (soul and grade, realm, age, income, residence, routine, history, relation to Qin Yan, reputation), the household's tiers and the family lines are designed, and every person's card, canon or authored, carries **Looks** (how they look and what their looks make people do). **A character file with an open gap fails the gate**: a field a source does not give is written "not stated in ch.X–Y" with the chapters checked, never left open and never passed as a warning (rules 41–43, messages 11–12, M-14) | `completeness_check.py` |
| 26 | **Canon style (rule 47, M-15):** the prose is written in the style of Peerless Battle Spirit, "simple, clean and clear and readable and understandable". Plain statement, feelings named with their cause, stakes explained, no poetic narration; similes at most 3 per 1000 narration words (`STYLE_GOLD.md` §0, `WRITING.md` §1) | `lint_prose.py` (POETIC, FIGURATIVE) |
| 27 | **Canon opening (rule 49, M-16):** a chapter opens the way the canon opens (world rule, place, time, or the canon event and cast); Qin Yan enters inside the scene and is never named in the first 60 words. **Scene titles (rule 48):** every scene opens with a `## ` title | `lint_prose.py` (OPENING), `pov_check.py` (TITLE) |
| 28 | **The whole canon span reaches the page (M-17, restated by M-31):** every `retained` canon beat in the chapter's coverage file reaches the page (one of its C### rows is CLAIMed; never "off the page"), in this order of preference: lived through Qin Yan where a cause puts him there; a short Qin Nan panel for a big canon moment he cannot be at (key actions and lines, not every paragraph; WRITING §6.3); or as news and consequence in Qin Yan's line. "On the page" never means "retold in full" (STORY_LAWS L1) | `coverage_check.py` (ONPAGE) |
| 29 | **The chapter file is the reader's text only (rule 50, M-18):** title and titled scenes. No `<!-- -->` comment, card, footer, row ID or SPECTATOR line. The card, the claims (each anchored to its exact words in its scene) and the footer live in `chapters/notes/<stem>.notes.md` | `claim_gate.py` (CLEAN, NOTES, ANCHOR) |
| 30 | **Everything shown is described from its source look (rule 51, M-19):** each place, person, soul and object in `config.visual_subjects` that a chapter shows has a `met` review tying its description to a V-row (donghua first, manhua where the donghua is unseen; an original design for authored things) | `visual_desk.py` (SEEN) |
| 32 | **No modern style (rule 53, M-21):** no modern units, clock time, slang or idiom (`config.modern_words`) in narration or dialogue; design files: see gate 33 | `lint_prose.py` (MODERN) |
| 33 | **Canon words only in design (rule 54, M-22):** no house framework words (Orders, tiers, mortal/supernatural, Maturity, 0–10 states, substrate), not even as a mapping; no invented gift words or energy elements (fire affinity, bone root, saber sense and combat instinct are his own rulings, message 31; "fire energy" stays out); mastery in the canon's words (entry · small success · great success · perfection · subtle mastery) | `lint_prose.py` (HOUSE), `technique_ledger.py` |
| 34 | **English only (rule 55, M-23):** no Chinese character in any file; every term from `GLOSSARY.md`; quoted canon lines in English with their chapter | `lint_prose.py` (CHINESE) |
| 35 | **Canon weight (rule 56, M-25):** every rank, realm and feat gets at least the reactions and consequences the canon gives its own lesser parallel; no quip at a peak; no return to normal without a cause | `lint_prose.py` (WEIGHT, `config.weight_rules`); `MARTIAL_SOUL.md` §7.2 |
| 36 | **Speed at least canon (rule 57, M-28):** Qin Yan climbs at least at canon Qin Nan's pace and faster with pills; no stall without a cause on the page; no stall phrase ("days away", "not yet reached" for a level with pills in hand) | `lint_prose.py` (HOUSE, `config.house_words` stall patterns); `canon/CULTIVATION_PACE.md`; `MARTIAL_SOUL.md` §5.5 |
| 37 | **The canon's words for a martial soul (rule 58, M-30):** what a person awakens or has is "a Yellow ___ rank martial soul"; yellow lights only as the sight when a soul comes out; never a clipped grade ("a Yellow seventh", "a seventh"), never lights as a possession ("awakened seven yellow lights", "the boy's seven lights"); people by name or by a canon word (disciple, youth), never a label ("a branch boy", "the Shou boy") | `lint_prose.py` LOCKS (five rule-58 patterns in `config.locks`); `GLOSSARY.md` |
| 38 | **Qin Yan drives every chapter (rule 59, M-31):** he is the protagonist. On the page: a want of his own, someone or something acting against him, a choice of his that changes what happens, a deed of his body; his panels carry at least 60% of the words; a Qin Nan panel is at most 900 words (STORY_LAWS L1, L10) | `presence_audit.py` SHARE (footer `### Panels` against the units) and DRIVE (card `QIN YAN DRIVES:` quotes) |
| 39 | **Everything of his grows (rule 60, M-33):** because of the Adaptation Talent, Qin Yan's martial soul grows, its grade included, rank by rank as he outgrows it; his martial skills rise in grade at their peak (low-grade → middle-grade → high-grade → ultimate and beyond); his gifts, body and saber grow too. Every growth has its cause on the page and stays. No design file writes a cap on any of it (his messages 28 and 40; O037, O038; `ADAPTATION_TALENT.md` §2.4) | `technique_ledger.py` GROWTH (cap phrases in the OC design files; red-tested: 8 caught in the pre-message-40 files) |
| 40 | **Grow, rise, evolve, and new things (rule 61, M-34):** the Talent keeps, refines, grows, raises, evolves and joins every part of Qin Yan (body, appearance, senses, mind, heart, martial soul, the Scarlet Flame Saber, spiritual energy, natural gifts, martial skills) and brings forth what he did not have, each by a real cause on the page. No design file narrows it to "counts for more", "never adds", "unchanged in kind" or "only refines" (his messages 28, 40, 41; O039–O041; `ADAPTATION_TALENT.md` §0a, §2.2, §2.4) | `technique_ledger.py` GROWTH (widened; red-tested: 3 caught in the pre-message-41 files) |
| 41 | **Stronger under pressure (rule 62, M-35):** because of the Talent, his martial soul and everything of his, Qin Yan grows stronger naturally under pressure, in fights and at the edge of death, the harder the more: inside the fight if he lives, after it always. No fight he survives leaves him as he was; no design file writes pressure as cost only ("only takes note", "a little better each time", "never immune", "never a power-up"). The danger stays real (his message 42; O042, O006; `ADAPTATION_TALENT.md` §2.4 point 4, §5.2) | `technique_ledger.py` GROWTH (widened; red-tested: 6 new catches in the pre-message-41 files) |
| 42 | **Every source, every chapter (rule 63, M-36):** each chapter's coverage file carries a donghua row and a manhua row beside the novel, each "viewed" or "read" with the span it covers, and the chapter's looks cite them (`manhua chN pM`, V-###). "Not available" is refused while `canon/CANON_ACCESS.md` lists a working route (his message 46; messages 10, 11, 26, 27) | `coverage_check.py` SOURCES (red-tested: SC_006 with its manhua row set back to "not available" fails) |
| 43 | **His real voice, in the canon style (rules 64–65, M-37):** the chapter's notes carry `## Voice`, quoting Qin Yan from the prose being playful, bold and loyal, and either ruthless with its push named or "no push"; a Qin Yan sentence that spares, forgives, keeps silent or sends an enemy home fails unless listed as soft-ok with a reason; the prose has the canon narrator's crowd stacks and exclamations (2.5 or more per 1000 narration words) and few long narration paragraphs (`foundation/STYLE_CANON.md`). His words, message 49: "You never show real personality of oc never ever / You just make everything peaceful, healthly and balance nonsense … You completely put aside canon style" | `voice_check.py` VOICE, SOFT, STYLE (Chapters 01–06 trip it and WARN as rewrites owed, `style.voice_rewrite_owed`) |
| 44 | **His martial soul, shown (rule 66, M-38):** the chapter's notes carry `## Soul`, saying what True Self Martial Spirit did: `- shown · <ability A1–A5, awakening or draw> · "quote"` from the prose, or `- held · "quote" · <why it stayed in>`. When it comes out in a fight the page shows it the canon way: the yellow lights, the figure, its pressure on those near, the crowd, the grade said aloud (`foundation/MARTIAL_SOUL.md` §10). His words, message 53: "What you ever properly design his martial soul or show in fight" | `voice_check.py` SOUL |
| 45 | **Butterflies before canon, scene by scene (rule 70, M-42):** from Chapter 08 on, the chapter's notes carry `## Butterfly pass`: for every titled scene, the canon premise it inherits and what the butterflies have made of it, `- <Scene title> · canon: <premise> · now: "quote"` (the quote standing in that scene), or `- <Scene title> · kept · <why it still stands>`. No canon thought, line or reaction is carried onto the page when what Qin Yan has done makes it false. His words, message 59: "This entire scene copy of canon and it's forced canon, completely putting aside butterfly effects" | `voice_check.py` BUTTERFLY |
| 46 | **The canon engine (rule 71, M-46):** from config `engine_from` on, the chapter's notes carry `## Engine`: for every titled scene, `- <Scene> · cause: "q" · stakes: "q" · answer: "q" · inference: "q" · account: "q"`, each quote standing in that scene (the stated cause, the stakes through rank or in numbers, a party's answer with its reason, the expectation broken or the conclusion drawn, the hero's accounting or declaration). `foundation/CANON_ENGINE.md`. His words, message 66: "it's completely not canon style of writing, it's not how things work" | `voice_check.py` ENGINE |
| 47 | **A fix never undoes a fix (rule 73, M-48):** every spoken line recorded in `canon/kept_lines.json` still stands in its chapter, or is listed in the notes under `## Retired lines` as `- "quote" · why: <reason>`. Before any rebuild, the old text is diffed against the new and every removed or changed line is read against the user's orders and the M-log. His words, message 69: "You start forget many things we corrected" | `voice_check.py` KEEP |
| 48 | **Integration, not addition (rule 75, M-52):** from config `integration_from` (and every chapter in `integration_done`) on, the chapter's notes carry `## Integration`: for every titled scene, `- <Scene> · premise: "q" · logic: "q" · interplay: "q" · ripple: "q"`, each quote standing in that scene (the scene's premise as a world with Qin Yan in it makes it; a canon character acting on his own logic on that premise; Qin Yan and Qin Nan as two people who know each other, never one copying the other; what carries forward). ECHO: no two spoken lines in a scene share a run of six words unless the notes list `- echo kept · "six words" · why: <reason>`. Every medium for the span is actually watched or read (the donghua frame by frame with its subtitles). His words, message 75: "Adding and true' integration have big difference, natural, butterfly effects and many things difference" | `voice_check.py` INTEGRATE |
| 49 | **Every cause, every time (rule 76, M-54):** no chapter line gives one cause, least of all pressure (the weight, the aura), as the whole of his growth, and no line ranks his Yellow eighth rank as an ordinary eighth (O072). Every breakthrough or feat is accounted to what truly made it: the Adaptation Talent (all its causes), his natural talents (comprehension his own strong talent, developed to a good level, O078), his martial soul's grade and drawing, his resources. A character may misread the cause; the narration and the chapter's accounting never do. His words, message 76: "that is just one of thing of adaption telent, even other than this there is adaption telent others All things, natural telents, martial soul, resources" | `technique_ledger.py` SOLE, GROWTH |
| 50 | **The canon hand (rule 77, M-55):** every original line, in every chapter, is written in the novel's own hand, learned from its text (`canon/CANON_HAND.md`): short plain sentences; the narrator states each thought and each reason ("You must know…", "After all…"); crowds in stacked quoted lines; narrator exclamations and rhetorical questions; numbers and ranks named; looks in one clause (sources still manhua and donghua only); plain "like" similes only. Never: a "the way…" simile, a quip ending, withheld meaning, a layered image, a reaction with no stated reason. Before writing or rebuilding a span, re-read the novel's chapters for it and measure the original lines against them. Gate 50 (`voice_check.py` HAND) FAILS a "the way" simile; the rest is read against the sheet. His words, message 77: "Well needed canon style not your nonsense, your original is tooo bad seriously tooo bad, you should learn from canon". | `voice_check.py` HAND |
| 51 | **Every gain against every canon power law (rule 78, M-57):** before any growth goes on the page (a skill's mastery or grade, a skill of his own, a realm, a soul grade, a body part), read `canon/POWER_MODEL.md` §6a and every canon law it touches, and write what that gain implies in canon in the same chapter: a self-made skill at middle grade needs man and saber as one first formed; a saber skill raised to high grade or a feat above its grade needs great success and saber intent; great success brings saber intent (C139). `coherence_check.py` POWER checks every chapter's footer State against these laws on every run. His words, message 88: "How can even this possible that' yan created High level technique but don't yet achieve saber intent … why you don't learn and correct yourself" | `coherence_check.py` POWER |
| 52 | **Canon rendered, not summarised; nothing piled on (rule 79, M-58):** when a chapter carries a canon span, every canon scene is written in the novel's order with its own inner thoughts, reasoning, reactions and details (who thinks what and why, the wrong guesses before the right one, the looks and numbers), at the length the novel gives it, not cut down to make room. Qin Yan enters only where the world puts him, with one clear reason per entry; no invented scene that the novel's plot does not need, no stack of his lines laid into a canon exchange, no compressed or unnatural line ("The stone said purple with his soul."). Before sealing, every original line is read aloud beside the novel's chapter for that span: if a reader could not follow it at once, or the novel would not write it, it is rewritten. Passing the tools is not proof of the canon hand. His words, message 89: "What the hell is this nonsense , this type of too many mistakes,how can you even, this is writting style is tooo bad Missing thing's style and others like real like canon style missing and too many things also," | Sara, by eye |
| 53 | **Canon moves because he exists (rule 80, M-59):** rule 79 renders canon in full, and this rule keeps it from rendering a world without Qin Yan. Before a canon span is written, list every active D-row and every public fact about him (what the sect has seen, heard, been told), and for each canon actor in the span ask: what does this person now know about Qin Yan, and what would he or she naturally do differently? The keeper, the friend, the enemy and the scheme all count him in; rumours travel; the body method eats; a power that sees sees him too. Each change is written in the novel's hand with its cause and stays in proportion (rule 79, no piling on), and a canon line that his presence makes false is changed, not kept (rule 70). His words, message 90: "This is clearly show you lacking butterfly effects, natural and others All things" | Sara, by eye |
| 54 | **No turn, no copy (rule 81, M-60):** a canon person's line to Qin Nan is never followed by a turn ("And you.", "his eyes moved to Qin Yan") and a copy of the same attack for Qin Yan; Qin Yan is never "the other purple", "a second name" or the second of anything Qin Nan has. Each canon person meets Qin Yan from his own logic, what Qin Yan is to him, in his own words, or not at all; Qin Yan enters by his own deed. Check "too", "as well" and "both of you" appendix lines by eye. His words, message 92: "This perfect example of your fault, your foundation problems and mistakes, you can see difference complete" | tools/voice_check.py (TURN) |
| 31 | **Describe what is (rule 52, M-20):** every sentence with a colour, size, texture or age word (`style.look_words`) is covered by a `## Looks` line in the chapter notes naming a real source: `novel ch.N` with its words, a recorded `manhua chN pM`, an existing `V-###`, an existing `foundation/<FILE>.md`, or `reaction` (a face, eyes or ears changing colour with feeling). A look with no source is invention | `visual_desk.py` (TRACE) |

## 2 · The pass (one chapter)

The house pipeline LOAD → VERIFY → MAP → FORECAST → BLUEPRINT → DRAFT → AUDIT → REPAIR → DELIVER → RECORD, made concrete:

1. **Load.** `Sara/SARA.md`, `LESSONS.md`, `OPEN.md`, `PROBLEMS.md`; then `python3 tools/run_all.py --selftest` and `python3 tools/brief.py --write`.
2. **Verify.** Read or view the canon span: novel chapters and donghua episodes. Write `canon/SCENE_COVERAGE_NNN.md` beat by beat. Add a fact row before any prose spends a fact (C10, C12).
3. **Map.** Every beat is retained, altered (with its O/D row), deferred, or shown earlier. Every person present, where they stand, what they know.
4. **Forecast.** Who reacts to what the OC does: `python3 tools/causal_review.py <profile>` for any big act. World pressure from the brief.
5. **Blueprint.** Units, focal minds, the cliff kind (rotate it, F12), the butterflies this chapter shows.
6. **Draft.** One beat written once (F1). The scene is lived, not reported.
7. **Audit.** `python3 tools/run_all.py`; read every WARN; then the cold read (gate 13).
8. **Repair** at the root, not the symptom. A repair that changes canon reading goes back to step 2.
9. **Deliver** briefly: position, what moved, what he must decide (J1). Never call it accepted.
10. **Record.** The sync ritual (§5), `python3 tools/seal.py`, a HISTORY entry, a Sara ledger entry.

## 3 · Evidence levels (card EVIDENCE)

- **I:** every beat read on the page (novel) or viewed on screen (donghua).
- **II:** beat order from S-class witnesses; staging from the medium; the details that matter read.
- **III:** synopsis only. Allowed for a deferred or off-page beat, never for a scene on the page.

## 4 · What a chapter starts from

1. The derived state (`python3 tools/state.py --current`): what everyone has already become.
2. The last chapter's footer: open wires, butterflies in flight.
3. The brief's owed beats, threads, world pressure and use-everything board.

## 5 · The sync ritual (same pass, every time)

When a chapter moves anything: `STATUS.md` (ledger and Current state), `HISTORY.md`, and every doc in `tools/config.json` `sync_docs` gets its core rows refreshed (not tails appended) and its marker raised to `<!-- SYNC: Chapter NN -->`. Then `foundation/ADAPTATION_LOG.md`, `canon/facts.json`, `PROBLEMS.md` as touched, the Sara ledger, and finally `python3 tools/seal.py`.

The sync docs include the prewrite board (wires: SPENT / ALIVE / RESTED and Last used, from the footer), the butterfly registry (every footer butterfly pays an §A debt, echoes a §B line, or opens a line **and** a ledger row), the OC panel (refreshed whole from the footer) and `canon/CHARACTER_STATS.md` §0 (current stations). Before the next chapter, write its anchor sheet in `foundation/CONTINUITY_NOTES.md`. Every on-page measurement goes into `canon/REALM_READINGS.md` in the same pass.

### 5a · The carry audit (after each arc, or after any sweeping change)

A sweep of every chapter in the span against the files that should have carried it, written as `CARRY_AUDIT_YYYY-MM-DD.md`, in four parts:

1. **Scope:** a table of the span, the files checked and the method (tool or eye).
2. **Updates:** every row changed because of the sweep, with before and after.
3. **Honest exclusions:** what was not checked, and why.
4. **Verdict:** carried, carried with repairs, or not carried, with the problem rows opened.

A clean audit is not coverage: the exclusions are part of the result.

## 6 · Chapter file format

A chapter is **two files** (rule 50, M-18). The chapter file is what he reads: the title and the titled scenes, nothing else. No comment, no card, no ID, no footer. Everything the workshop needs lives in the notes file beside it. The tools read the two as one chapter; `claim_gate.py` CLEAN fails any workshop mark in the reader's text.

**1. The reader's text:** `chapters/Chapter_NN_Short_Title.md`

````
# Chapter NN — Title

## <Scene title>

<prose: every scene opens with a '## ' title (rule 48). Titles are plain and clear, in the canon style (rule 47). No '---' or '* * *' breaks. No <!-- --> comments, no C###/O###/D## or other IDs>
````

**2. The workshop notes:** `chapters/notes/Chapter_NN_Short_Title.notes.md`

````
# Chapter NN — Title · workshop notes
```card
STATUS: skeleton | draft | unaccepted | accepted
CANON BASE: donghua ep 1–3; novel ch.1–4
EVIDENCE: I | II | III
WITNESS: W-01, W-04
STAGING: none | O029 (WORKING), V-004
OC PRESENT: yes | no — <cause>
```

## Claims
- U1 · fact=C003 · "<the exact words in scene 1 that spend the fact>"

## Footer
### State
- Location: …
- Time: …
- Qin Nan realm: …
- Wounds: …
### Butterflies shown
- B1 <cause> -> <effect> [D01]
### Wires
SPENT: … | ALIVE: … | RESTED: …
### Panels
- U1 <focal> — home | canon: ep 2 / C012 | AU: O014
### Discoveries
- S-01 <who> -> <how>
SPECTATOR TEST: PASS
````

## 7 · The twenty-two layers

`python3 tools/run_all.py` runs them all. `python3 tools/selftest.py` breaks a synthetic project one way at a time to prove each layer still turns red (H2).

| # | Layer | Holds |
|---|---|---|
| 1 | `check.py` | card, citations, facts, owners, README map, OC names, accepted hashes |
| 2 | `state.py` | state chain |
| 3 | `sync_audit.py` | sync markers, STATUS ↔ footers |
| 4 | `lint_prose.py` | locks, confession, sentient forces, lecture, withdrawn claims, duplicates, canon copy; smells |
| 5 | `voice_check.py` | voice profile (reported) |
| 6 | `presence_audit.py` | OC presence, spectator test, named things kept alive |
| 7 | `divergence_engine.py` | divergence ledger and butterflies |
| 8 | `world_tick.py` | the world moves |
| 9 | `coverage_check.py` | every canon beat considered; both media inventoried |
| 10 | `check_sara.py` | steward file, floors, the name |
| 11 | `label_gate.py` | USER / CANON / WORKING / INFERENCE / OPEN |
| 12 | `knowledge_check.py` | who knows what |
| 13 | `technique_ledger.py` | every ability classified |
| 14 | `pov_check.py` | one mind per unit, panels sourced |
| 15 | `coherence_check.py` | the files as one system |
| 16 | `publish_check.py` | public safety |
| 17 | `claim_gate.py` | screen hygiene; the reader's text clean of workshop marks (CLEAN); notes file present (NOTES); claims anchored to their words (ANCHOR) |
| 18 | `visual_desk.py` | visual references, no media |
| 19 | `index_eps.py` | episode index |
| 20 | `check_revision.py` | revision records |
| 21 | `prewrite_board.py` | live wires, forward debts, registry ↔ ledger |
| 22 | `ripple_check.py` | every designed fact carries its consequences (`foundation/design_ripples.json`) |
| 23 | `completeness_check.py` | nothing authored is left undesigned (`foundation/completeness.json`); every card has Looks; an open gap in a character file is a FAIL (CP5, M-14) |
