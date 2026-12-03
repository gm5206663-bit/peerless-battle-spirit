# STYLE GOLD — what this book's own best pages do

**Owns: patterns measured from this book's accepted chapters (each with a citation and a rule for when to use it), the motif bank with its cadence, and the cliff bank. Nothing enters this file from another book or from taste; only from a chapter the author accepted.**

Learned from the Soul Land style file: the strongest guide to the next chapter is what already worked in this one, measured and cited, not a general style manual. `WRITING.md` holds the craft law; this file holds the evidence.

**Status:** §0 holds the canon style, measured from the novel (rule 47). The banks in §2–§4 stay empty until he accepts a chapter.

---

## 0 · The canon style (the house standard; rule 47, message 21)

His words: "you should write in canon style (style) simple, clean and clear and readable and understandable". Measured from the novel, ch.1–5 (W-01, hetushu text, watermarks stripped):

| Measure | Canon ch.1–5 | What it means for our English |
|---|---|---|
| Paragraph length | 39–44 characters on average (about 60–70 paragraphs a chapter) | one to three short sentences a paragraph |
| Sentence length | 32–36 characters | plain sentences, about 10–16 words |
| Dialogue share | 12–29% of the text | talk carries much of each chapter |
| Figurative markers (如同 / 仿佛 / 犹如 / 好像 / 宛如 / 似乎 / 一般 / 像是) | 1.6–3.4 per 1000 characters, an over-count, since 一般 is often literal | at most 3 similes or impressions per 1000 narration words (`lint_prose.py` FIGURATIVE) |

**How the canon writes (each seen in ch.1–2):**
1. **States the scene:** 只见到… ("He saw…" / "There, on the altar…"). Who is there, and what they are, in one plain line: 这名弟子，名为秦长空，乃秦家大长老之子 ("This disciple was Qin Changkong, the son of the Great Elder").
2. **Names the feeling on the face:** 脸上露出了抹狂喜之色 ("his face showed wild joy"); 脸色极其难看 ("his face looked terrible").
3. **Explains the stakes in narration:** 要知道黄级五品的武魂…三年难得出现一次 ("You had to know: a Yellow fifth appeared once in three years"). 毕竟… ("After all…").
4. **Crowd lines stacked, then "…":** "什么？黄级五品的武魂？" / "天啊…" / "……".
5. **Shock as plain questions:** 一道黄光？黄级一品的武魂？这怎么可能？ ("One yellow light? A Yellow first? How was that possible?").
6. **Thoughts in plain words:** 秦南心中暗道 ("Qin Nan thought to himself"), then the thought.
7. **Stock comparisons only, and rarely:** 就好像是一枚惊雷一般 ("like a thunderclap").

**How the canon opens a chapter (rule 49, message 23):**
- ch.1: a world rule (在苍岚大陆，若想要成为武者…), then the place and the event (此时，洛河王国，临水城，秦家，正在举行着武魂觉醒仪式), then the people on the altar.
- ch.2: straight on from the event (全场沉默了数个呼吸时间).
- ch.3 and ch.6: a time marker (翌日，清晨…; 接下来的几天…).
- ch.4, ch.5 and ch.7: the protagonist's situation, carried on from the last chapter.

For us: the world, the place, the time or the canon event comes first. Qin Yan enters inside it, never in the first line (`lint_prose.py` OPENING).

**Never (POETIC locks):** personified scenery ("the morning seemed to go into it"), literary figures ("more scar than wood", "a world away"), vague inner images ("something went cold and flat"), meaning left for the reader to dig out.

**Our one difference, kept on purpose:** canon moves between heads; our chapters stay close on Qin Yan (`WRITING.md` §6, `pov_check.py`). The narration is still the canon's: plain, explaining, naming feelings.

---

## 1 · Method

1. After each accepted chapter, reread it whole (the cold read) and mark what lands: a line, a beat shape, a transition.
2. A pattern enters §2 only when it can be cited (`Chapter_NN` §unit) and its effect named in one line.
3. Each pattern gets a **deploy rule**: when to use it and how often. A pattern used every chapter stops working.
4. A pattern that the author criticises is moved to §5 with his words.

## 2 · Patterns

| ID | Pattern | Cite | What it does | Deploy rule |
|---|---|---|---|---|

## 3 · Motif bank

| Motif | First used | Cadence (how often it may return) | Last used |
|---|---|---|---|

Candidates from canon that a motif could grow from (not yet motifs; a motif is earned on our page): the black altar's light (C004, C009); the blade Qin Nan took up at twelve (C007); the lightning at fourteen (C008).

## 4 · Cliff bank

| Chapter | How it ended | Type (question / reveal / threat / turn / quiet) | Used again? |
|---|---|---|---|

Rule: no two consecutive chapters end on the same type.

## 5 · Retired

| Pattern | Why | His words |
|---|---|---|
| A chapter that opens on Qin Yan's own morning instead of the canon's world, place or event. Chapter 01, 2026-12-03 | the canon never opens like that; the OC must enter naturally (M-16, rule 49) | "chapter should never start with yan it should like canon starting naturally" |
| Poetic narration (images, metaphors, personified scenery, implied meaning). First draft of Chapter 01, 2026-12-03 | not the canon's style; hard to read and understand (M-15, rule 47) | "you put poetic style you should write in canon style (style) simple, clean and clear and readable and understandable" |
