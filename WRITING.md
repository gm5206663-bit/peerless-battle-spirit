# WRITING — how this book is written

**Owns: the style band, the voice of the narration, dialogue, emotion, fights, the point-of-view doctrine (§6) and scene craft (§7).**

The rules here are craft, not quotas. A tool can count words; only a reading can tell whether a scene lives (H1, gate 13).

---

## 1 · The band

- **Language:** English narration. Native names and terms are kept: Qin Nan, martial soul, rank, Body Tempering realm. Chinese is given at first use, then the English form. This is the house practice (STORY §7).
- **The chapter file is the reader's text (rule 50):** the title and the titled scenes only. No comment, tag, ID, card or footer appears in it. All of that lives in `chapters/notes/` (`RULES.md` §6). His words, message 25: "How can even put this type of thing's in chapter".
- **No modern style (rule 53, M-21).** The canon's words and units only: double-hours, "the time it takes to drink a cup of tea", "the time an incense stick burns", feet, li; never minutes, metres, "okay", "crazy" or a modern idiom, in narration or dialogue (`lint_prose.py` MODERN). His words, message 28: "don't use morden style or anything, use canon style and others All things".
- **Canon words only, in design too (rule 54, M-22).** Every gift, term or property of the OC is a word the novel uses that way (talent, comprehension, physique, spiritual energy, martial skill, entry · small success · great success · perfection · subtle mastery). Fire affinity, bone root, saber sense and combat instinct are his rulings (message 31), shown only through what happens; fire is written only as the novel writes fire: a saber wrapped in flame, the flame grows or sinks, a fire-natured skill strikes; never "fire energy". No house ladders (Orders, tiers, states), no energy elements, no look built on a property the canon does not have.
- **English only (rule 55, M-23).** No Chinese characters anywhere. Every term comes from `GLOSSARY.md`, always the same English word: martial soul, spiritual energy, Body Tempering level one, Yellow seventh rank, double-hour; mastery stages entry, small success, great success, perfection, subtle mastery.
- **Canon weight (rule 56, M-25).** Before writing a rank, realm or feat, find the canon's own parallel and how the world reacts to it (Changkong's fifth in ch.1 is the floor for Qin Yan's seventh). Write at least that reaction, with its consequences, and never answer a peak with a quip.
- **Describe what is (rule 52, M-20).** Every look on the page comes from a source, and only from a source: the novel's own words, a manhua page recorded in `canon/MANHUA_COVERAGE_CH1-5.md`, a donghua V-row, or a design file for authored things. Nothing is added to fill a gap: no worn stones, no weather, no sizes in numbers, no extra sounds that no source shows. This rule is about the looks of things, places and bodies. It never forbids people from reacting: faces changing, a crowd gasping, stacks of shouted lines, enemies sneering in their heads are the canon's own narration (rule 65, message 49) and are written wherever a cause on the page earns them. If no source gives a thing's colour or size, leave it unsaid. Each look is listed in the chapter notes' `## Looks` with its source (`visual_desk.py` TRACE). His words, message 27: "worn smooth by generations of feet? What the hell , you completely makeing yourself, use canon style, describe what is".
- **Describe everything from its source look (rule 51, M-19).** Every place, person, soul and object a chapter shows is described plainly and fully: size, shape, colour, clothes, faces, what it does to the people who see it. Looks come from the 3D donghua first, the manhua where the donghua is unseen, the novel's own words always (the novel itself describes: a huge, fierce, savage white tiger phantom…like the king of all beasts descending; the white light as though turned into great snakes of nothing). Authored things come from their designs (`OC.md`, `MARTIAL_SOUL.md`, `CAST.md`). Each shown subject is tied to its V-row by a review in `canon/visual_registry.json` (`visual_desk.py` SEEN). Plain is not bare: canon-plain means clear words, not missing pictures. His words, message 26: "Suddenly a tiger's roar came out of him? … how i know how Big and others All things, you should use manuha donghua about this both, I want you to properly describe naturally everything".
- **Length:** natural, 1,800–6,000 words a chapter. A chapter carries its whole canon span: every canon beat it covers is lived on the page, never summarised away (M-17, `coverage_check.py` ONPAGE). The house band was 1,800–2,500 (Framework v4.0). It was widened on his word in message 24 ("you need work lot in this chapter, do everything you need to take") and to 6,000 in message 26 ("properly describe naturally everything"). A chapter ends where its turn lands, not at a count, and is never padded (F3).
- **The canon style, in full (rule 65, message 49, M-37): `foundation/STYLE_CANON.md` is the checklist.** The canon narrator stands over the whole scene and goes into any head; the crowd reacts; the narrator exclaims and asks; enemies sneer in their heads; sneers and rules are turned back on their owners in public. His words: "You completely put aside canon style".
- **Register: the canon style (rule 47, his words: "simple, clean and clear and readable and understandable"; M-15).** Write the way Jipin Yaonie writes Peerless Battle Spirit, in plain English:
  - Say what happens, in order, in plain words. Short paragraphs of one to three sentences.
  - Say what people feel and why, straight out: "Changkong's face was full of wild joy." "Qin Yan's heart went cold." The canon names feelings and shows them on faces.
  - The narrator explains stakes and world rules plainly when they matter ("A Yellow fifth rank appeared in Linshui only once in three years").
  - Crowds speak in a stack of short quoted lines, often ending with "…".
  - Thoughts are written plainly, as a thought in quotes or a plain sentence.
  - No poetic narration: no images for their own sake, no metaphors, no personified scenery, no meaning hidden between the lines. At most a rare plain simile (`lint_prose.py` POETIC, FIGURATIVE: cap 3 per 1000 narration words).
  - No modern, technical, game or corporate words (K10). No screen words: no camera, no cut, no episode (F8, gate 17).
- **Tense and person:** past tense, close third person.

## 2 · The voice of the world

Canglan is a world where a person's worth is announced in front of a crowd. Yellow lights rise over a black altar and everyone counts them (C003, C004). Write that pressure: how people stand, who looks at whom when the light stops, who laughs too early. Status is the air in this world, and every scene breathes it.

## 3 · Dialogue

- Each person speaks as only they could (C20). Qin Changkong's lines carry the envy of the second-best (C005). An elder's carry rank.
- The dialogue dial: talk carries conflict, information and character all at once. A line that only delivers information is cut or given a motive.
- No lectures: no character recites the rules of the world for the reader (B9). The narrator may explain a rule or a stake in one or two plain sentences when it matters, as the canon does (as the name says, You must know…; rule 47).
- Attribution: "said" is invisible, but not ten times in a row (F10). Action beats do the rest.

## 4 · Emotion

Feelings are written straight onto the page, with their cause and the room's reaction (standing order 2026-11-12; A4). **In the canon style a feeling may be named plainly** ("he was furious", "his face went white", "his heart went cold"), and then shown in what the person does and what it costs (F7, rule 47). The earlier line here, "emotion is not a label", pushed Chapter 01 toward literary showing and is withdrawn (M-15). Fear can stand beside courage (F14). Desire is written as desire.

## 5 · Fights

- A fight is a conversation between causes: realm, soul grade, technique, will, terrain, circumstance (K8). Realm alone decides nothing.
- Strength, character and consequence agree (E15). The full toolkit is carried in (E14).
- Show the shape: distance, timing, what each fighter reads in the other, the turn, the cost.
- No automatic victories and no nerfs (E1, E2). The causes on the page decide.
- Every technique used has a `foundation/TECHNIQUES.md` row (gate 4).

## 6 · Point of view (doctrine)

*Rewritten in message 49 (rule 65, M-37). The old house precedent, close third locked to one head per unit, is withdrawn: it is not how the canon is written.*

1. **The canon narrator.** Each titled scene has a home figure (Qin Yan in most), but the narration is the canon's: it may step into any head in the scene for a line or a paragraph (an enemy's sneer, an elder's fear, the crowd's shock), state what each side thinks, exclaim, ask and explain, exactly as Jipin Yaonie does (`foundation/STYLE_CANON.md` §1–§7). It never reveals a secret the story is keeping (`KNOWLEDGE.md`).
2. **Home viewpoint.** Qin Yan is home, in every chapter, and the chapter is his (message 39, M-31; STORY_LAWS L1, L10). Most units are his. A canon beat he cannot be at is a short borrowed panel (§6.3), never a run of them.
3. **Borrowed panels.** A canon beat that belongs to someone else (an elder deciding, the envoy judging, an enemy plotting) may be staged from that person's panel. It is read out of canon with the butterflies applied, and the footer cites its source (`canon: ep N / C###`).
4. **AU panels.** A panel with no canon behind it is an invention and is labelled `AU: O### / D##`.
5. **One floor, no other quotas.** Qin Yan's units carry at least 60% of the chapter's words (gate 38). Beyond that, other minds are used where the story needs them and nowhere else.
6. **No leaks.** A focal character never narrates another's secret (`foundation/KNOWLEDGE.md`).

7. **How a chapter opens (rule 49, M-16; his words: "chapter should never start with yan it should like canon starting naturally").** A chapter never opens on Qin Yan. It opens the way Jipin Yaonie opens his chapters: with the world rule, the place, the time, or the canon event and the canon cast ("On the Canglan Continent…", "At this time, in the Luohe Kingdom, in Linshui City, in the Qin family…", "The next day, early morning…", "In the next few days…", "The whole hall was silent for several breaths"). Qin Yan enters naturally inside that scene, as one person in it. Opening narration is the canon's narrator's, plain and outside any one head, until he enters. `tools/lint_prose.py` OPENING fails a chapter that names him in its first 60 words.

`tools/pov_check.py` holds the mechanical half. The cold read holds the rest.

## 7 · Scene craft

Before a scene, answer only what it needs (from the house visual desk, `canon/VISUAL_WORKFLOW.md`):

1. What establishes the person or place at first sight?
2. Where is everyone, relative to each other and to the objects that matter?
3. What moves, changes or draws attention?
4. What does the focal character perceive and understand?
5. What expression, gesture or consequence completes the beat?

Then:

- **Enter late, leave early.** Start at the pressure.
- **Desire first.** Everyone in the room wants something (F17).
- **Use the room.** Light, height, distance, crowd. Canon's staging is canon too (C8).
- **Turn every scene.** Something is different at the end, or the scene is cut.
- **Cliffs rotate:** question, line, danger, image (F12). No abstract cliffs (F11).
- **Legend in outside voices.** What the city says about someone carries more than the narration's praise (F20).
- **After a big act, the world answers.** Run `python3 tools/causal_review.py` and let the answer reach the page (D6).
