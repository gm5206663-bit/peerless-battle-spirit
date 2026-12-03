# Chapter 02 — Ten Pills and Twenty · workshop notes

**Owns: the workshop record of `chapters/Chapter_02_Ten_Pills_and_Twenty.md`: its card, its canon claims, its looks and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.3–5 (read in full, QQ abook, message 34); manhua ch.3–6 staging and looks (C044–C049, C087); donghua ep.1–2 recaps only (W-09)
EVIDENCE: I
WITNESS: W-01, W-10
STAGING: O028, O032, O033, O034, O035, O036, D05, D06, D07, D08, D09, D10 (WORKING; MARTIAL_SOUL.md §7.1 step 8; CAST §9.1 the pill jar S-08; BUTTERFLY_REGISTRY A2, A4; PB-02, PB-05, PB-07); U1, U3, U4, U5, U6 borrowed canon panels in Qin Nan's courtyard and the pavilion (novel ch.3–5, WRITING §6.3)
OC PRESENT: yes (Qin Yan)
```

## Canon span and how it was carried

Novel ch.3 (the God of War Soul reads six rays; level one in three double-hours; the provision; ten pills swallowed by the soul; the seventh ray; the gate smashed), ch.4 (Qin Xiao and Collapsing Fist; the pavilion; Elder Ying; the five finger marks; Qin Yu), ch.5 (Qin Yu and Elder Ying's warning; Startling Thunder Saber; the gate repaired; Qin Tian's visit; one hundred, two hundred, five hundred; "Good!"). Every beat is on the page in canon order (`canon/SCENE_COVERAGE_002.md`). Day 1 runs from first light to midnight.

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C025 · "They stopped only when there were six."
- U1 · fact=C088 · "In those three double-hours, he had broken straight through to the first level of Body Tempering."
- U1 · fact=C024 · "The God of War Soul had come to him in a mysterious way"
- U2 · fact=C034 · "Tie San came to the gate in his black clothes."
- U2 · fact=C087 · "He wore a long blue over-robe with gold borders and a darker blue pattern of clouds"
- U2 · fact=C027 · "He was the only man in the Qin family who had reached the Innate realm."
- U2 · fact=C076 · "The family has a share for a Yellow fifth rank martial soul."
- U2 · fact=C026 · "the whole family's disciples draw about a hundred pills a month"
- U2 · fact=C060 · "The Qin family has never sent a single disciple into the Xuanling Sect"
- U3 · fact=C044 · "Young master, this month's provision has come"
- U3 · fact=C088 · "Now I'll use your pills to break through to the second level of Body Tempering in one go!"
- U3 · fact=C026 · "An ordinary disciple might get only one to cultivate with."
- U3 · fact=C025 · "a seventh yellow light suddenly burst out"
- U3 · fact=C041 · "A martial soul was granted by heaven. Once awakened, it stayed with you for life."
- U4 · fact=C030 · "My martial soul is Yellow third rank. These past days I've cultivated without rest and taken a Body Tempering Pill, and I still haven't broken through!"
- U4 · fact=C047 · "Low-grade martial skill, Collapsing Fist!"
- U5 · fact=C029 · "Whoever broke the rule lost the right to enter it for life."
- U5 · fact=C048 · "Anyone who wants to go up must raise their cultivation to the first level of Body Tempering!"
- U5 · fact=C049 · "He had awakened a Yellow fourth rank martial soul, the Frost Bow, and the family counted him a genius."
- U5 · fact=C076 · "he got only three a month"
- U5 · fact=C088 · "Startling Thunder Saber. When the saber falls, it is like startling thunder, fast as lightning…"
- U6 · fact=C088 · "Nobody dares to bully my son, Qin Tian's son!"
- U6 · fact=C026 · "All the disciples of the Qin family together drew only about a hundred Body Tempering Pills a month"
- U6 · fact=C088 · "A hundred Body Tempering Pills. If I could have two hundred, or even five hundred, that would be even better!"
- U2 · fact=C033 · "The first level of Body Tempering tempered skin and flesh. The second tempered sinew and bone."
- U2 · fact=C090 · "A Yellow seventh rank martial soul appears in Linshui once in fifty years."
- U7 · fact=C033 · "The fourth level tempered the organs."

## Looks

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source: `novel ch.N` with the novel's words, `manhua chN pM` (a page in `canon/MANHUA_COVERAGE_CH1-5.md`), a `V-###` row, a design file, or `reaction`.

- "grey brick of his own courtyard, beside the red-pillared pavilion" · manhua ch2 p23 (red-pillared pavilion over a paved yard); V-012
- "long black robe, and his long black hair was still tied up with the small silver crown piece" · V-016 (small silver crown piece); novel ch.1 a black long robe
- "That ancient voice was terrifying." · novel ch.3 that ancient voice, too terrifying
- "His face was a little pale." · novel ch.3 his face slightly pale
- "yellow lights began to shine, one after another" · novel ch.3 one yellow light after another shone out
- "Inside the yellow light, the figure of a man rose from the ground" · novel ch.3 in the yellow light a figure rose from the ground and floated in mid-air
- "It wore red scale armour trimmed with gold, with horned shoulder plates and a white sash." · manhua ch3 p19 (red scale-plate armour, gold trim, horned shoulders, white sash)
- "Its hair was long and white, its face was hidden behind a horned mask, and red light glowed in its eyes." · manhua ch3 p19; ch3 p7 (red eye glow)
- "It stood about twice as tall as Qin Nan" · manhua ch3 p20 (about twice his height)
- "the aura that came off it was ancient, deep and endless" · novel ch.3 ancient, abyssal, endless aura
- "gathered around his body as a thin white mist" · novel ch.3 gathered into a faint white mist
- "faster than my old Yellow first rank Red Flame Blade" · novel ch.3 his Yellow first rank Red Flame Blade; manhua ch3 p16 my old Yellow first rank martial soul
- "truly no small thing" · novel ch.3 a Yellow sixth rank martial soul is truly no small matter
- "first genius of Linshui since he was small" · novel ch.3 Qin Nan became Linshui's first genius when young
- "Qin Lu's jade bottle" · foundation/MARTIAL_SOUL.md §7.1 step 7 (a jade bottle, novel ch.3's vessel)
- "the scarred post in the corner of the yard" · foundation/OC_HISTORY.md §1 (the post scarred by eight years of saber cuts)
- "Seven yellow lights rose behind him, one after another, and inside them his own figure stood up: his face, his tied hair, the Scarlet Flame Saber in its right hand." · V-018; foundation/MARTIAL_SOUL.md §1, §3.2
- "Then the figure sat down cross-legged behind him, as he sat." · foundation/MARTIAL_SOUL.md §5.6 (the sitting form)
- "gathered around him as a white mist" · novel ch.3 gathered into a faint white mist
- "a string of crackling sounds ran through his bones, like beans frying in a pan" · novel ch.9 dull drum-like bursts inside him at a breakthrough (C091); foundation/MARTIAL_SOUL.md §5.8
- "The flame on its saber flared as his strength went in." · foundation/NATURAL_TALENTS.md §3a (fire affinity: the flame grows with his strength, O030)
- "The post split from top to bottom." · foundation/MARTIAL_SOUL.md §5.6 (the moving form, first shown here)
- "Both halves were scorched black along the cut." · foundation/MARTIAL_SOUL.md §5.6; foundation/NATURAL_TALENTS.md §3a (the saber's flame, O030)
- "the white mist gathered around him" · novel ch.3 gathered into a faint white mist
- "Tie San came to the gate with a jade bottle from the storeroom" · novel ch.3 a jade bottle (the provision's vessel); novel ch.18 Tie San (C058)
- "His arms were heavy and his breath was short" · foundation/MARTIAL_SOUL.md §5.6 (the cost of the moving form, R6)
- "Two of Qin Lu's men stood at the storeroom door" · foundation/BUTTERFLY_REGISTRY.md (the climb on day 0 and day 1: the Great Elder's line counts the twenty, D08)
- "a second string of crackling ran through his bones, louder than the one at dawn" · novel ch.9 (C091); foundation/MARTIAL_SOUL.md §5.8
- "Tie San came to the gate in his black clothes" · novel ch.18 a middle-aged man in black (C058)
- "the tall hall of red and gold with the dark green tiled roof" · V-015 (multi-tier red-and-gold palace, dark green tiled roof, plaque Qin Manor)
- "He was a tall man." · novel ch.6 Qin Tian tall
- "long silver-white hair was swept back and hung loose behind him" · V-021 (kanman ch.6 pages 29 and 33)
- "thick white brows, a white moustache and a pointed white beard" · V-021
- "long blue over-robe with gold borders and a darker blue pattern of clouds, over a white robe with a black crossed collar, and black boots" · V-021
- "Qin Shou's face went pale." · reaction
- "red lattice door" · manhua ch4 p3 (maid enters by a red lattice door)
- "two side buns tied with pink ribbons, and her eyes were amber" · V-009; manhua ch4 p3
- "white robe with a blue butterfly pattern over a pink inner dress, with a dark blue sash" · V-009; manhua ch4 p3
- "tray wrapped in orange cloth, and on it stood a pale green jade bottle" · manhua ch4 p3 (orange cloth-wrapped tray, pale celadon bottle); novel ch.3 a jade bottle on a tray
- "Ten small red pills lay inside." · manhua ch4 p7 (about ten small red pills)
- "a seventh yellow light suddenly burst out" · novel ch.3 the seventh yellow light burst out; manhua ch4 p20
- "Seven yellow lights meant Yellow seventh rank." · novel ch.3 seven yellow lights stand for Yellow seventh rank
- "forgetting old friendship" · novel ch.3 old friendship (a phrase, not a look)
- "under its painted beam and between its red pillars, over the broken gate leaf on the paving" · manhua ch4 p26 (painted beam, red pillars, gate leaf broken on the paving); V-012
- "long pale silver-blue hair and pale blue eyes, and he wore a grey-green long robe with white lapels and grey trousers" · V-010; manhua ch5 p4
- "a green long sword, five feet long, with a gold guard, wrapped in blue flame" · novel ch.3 a green long sword five chi long; manhua ch5 p4 (jade-green sword, gold eye-guard); manhua ch4 p26 (blue flame)
- "Three yellow lights came from it" · novel ch.3 giving off three yellow lights
- "thought of their old friendship" · novel ch.4 old friendship (a phrase, not a look)
- "His face was deathly pale" · novel ch.4 his face extremely pale
- "tall hall of four storeys, with sweeping eaves of dark grey tile and red-brown timber brackets" · manhua ch5 p20; V-012
- "tall red lattice doors into a bright hall with a plank floor" · manhua ch5 p21
- "An old man sat at a desk behind a wooden railing." · novel ch.4 the white-haired old man sitting at the pavilion; V-011
- "long white hair hung down at the back" · V-011; manhua ch5 p22
- "long white beard and a scar on his cheek, and he wore a white robe with gold lapels over black" · V-011; manhua ch5 p22
- "walked past the old man" · novel ch.4 the old man (a person, not a look)
- "Old books lay on a carved reading desk beside an oil lamp." · manhua ch5 p31 (a carved reading desk with an oil lamp); novel ch.4 ancient books
- "silver hair tied in a high ponytail with a jade ornament" · V-010; manhua ch5 p33
- "olive-green vest over a cream robe, baggy grey trousers and black boots" · V-010; manhua ch5 p33
- "He forgot all our old friendship" · novel ch.5 old friendship (a phrase, not a look)
- "yellow light flashed at his back" · novel ch.5 yellow light flashing behind him
- "His face turned red." · reaction
- "the palm is like jade stone" · novel ch.5 Jade Stone Palm, the palm like jade stone
- "a yellowed old book" · novel ch.5 a yellowed ancient book
- "looked as if they had been carved with a saber" · novel ch.5 as if carved with a saber
- "tall and broad in the shoulder, his black hair tied up high with a plain cloth tie" · V-017; foundation/OC.md
- "The old man downstairs" · novel ch.4 the old man (a person, not a look)
- "the old book in Qin Nan's hand" · novel ch.5 the ancient book in Qin Nan's hand
- "face huge pressure" · novel ch.5 would face huge pressure
- "The figure rose behind him in seven yellow lights." · V-018
- "A Yellow seventh rank martial soul, and the first level of Body Tempering on the altar itself!" · V-018; chapters/Chapter_01_Thirty_Seven_to_Nothing.md (the reading and the breakthrough, D02, D04); foundation/MARTIAL_SOUL.md §7.2 (the city's talk)
- "A Yellow seventh rank martial soul, and the first level of Body Tempering on the altar." · V-018; chapters/Chapter_01_Thirty_Seven_to_Nothing.md (D02, D04)
- "A Yellow seventh rank martial soul. He had beaten Qin Yan" · V-018 (Qin Nan hears of the reading from Xiao Qin; he left the square before it)
- "the seven yellow lights stayed seven" · V-018; foundation/ADAPTATION_TALENT.md §2.8 (pills never raise his soul's grade)

## Design notes (why each new thing happens)

- **The city's talk on day 1 (message 35, M-27).** The canon's Qin Nan thinks his fall is "all over Linshui City" (novel ch.3). The same night carried Qin Yan's Yellow seventh rank martial soul and his breakthrough on the altar (Ch01, D02, D04), bigger news by the canon's own measure (a fifth is "once in three years", C005; `MARTIAL_SOUL.md` §7.2). So the lanes talk of him, main-line youths stand aside, his father is bowed to, and disciples of both lines stand on the hall steps (the canon's crowd flocking to Changkong's fifth, ch.1). Xiao Qin, who brings the provision and the tea, tells Qin Nan what the manor is saying: that is how Qin Nan knows of the reading at the pavilion. His seventh light is "the same as Qin Yan's": a fact, not a ranking (O011).
- **Qin Lu's bottle goes back at first light** because Qin Yan said so on day 0 ("Send it back tomorrow", Ch01). The servant's line, "the Great Elder's door stays open", keeps A1 (the offer) owed for Chapter 03.
- **The audience (D05).** The head summoned them on day 0 (Ch01 U5). He feels Qin Yan's breath with a hand on his shoulder: he is the only Innate (O033 on the page: a second level as steady as one held a year). Tie San saw the split post and told him. He names the canon's own measure, once in fifty years (C090). The share: see "The head's twenty" below; shares for the months after are settled at the meeting (C027). Qin Shou, keeper of the outer accounts, names the pool (C026), and the head cuts him off: the strain on the pool is now spoken in the head's own hall, ahead of the 500 (C028). Qin Yan's question, "Has the family head seen him since?", comes from his voice (loyal, bold) and from Ch01's lesson that nobody walked out with Qin Nan; it does not cause Qin Tian's visit, whose canon cause (the smashed gate) stays.
- **The jar answered (D07; registry A2).** Xiao Qin carries it in with the tray, because it stands on the step of the gate she comes through. She knows Lin Su's tea because Lin Su treated her mother's lung fever (PB-02, CAST §9.10). Qin Nan connects the Shou yard with the shout he heard at the gate (Ch01). He drinks it cold while forcing himself calm. In the pavilion he says "The tea was good"; Qin Tian passes on Qin Yan's question. Nothing of the God of War Soul moves: it stays his secret (C024).
- **Qin Xiao still goes for Qin Nan's gate (D06; PB-05).** The cause is on the page: the whole family is courting the seventh rank, and a Yellow third rank with no cultivation does not touch him; a fallen first rank with ten pills is the easy mark. One spoken line carries it; every canon beat of the fight stays.
- **Qin Yan on floor two (D09; PB-07).** Floor two opened to him with Body Tempering level one (C029, C048). Elder Ying lets him up with one line, having seen two first-levels in one day. He arrives after Qin Nan has chosen Startling Thunder Saber, so the canon choice is untouched. He takes Prairie Fire Saber, the designed pick (`TECHNIQUES.md`; `QIN_YAN_COMPLETE_DESIGN.md`, "Second floor at Body Tempering level one": not Qin Nan's saber, because copying it would prove the main line's joke right; his line says so). Chosen, not learned: entry is earned on a later page. His father told him to stay away from Qin Nan (Ch01); he speaks to him in front of the disciples anyway.
- **The climb (message 36, M-28; O034; `MARTIAL_SOUL.md` §5.5; `canon/CULTIVATION_PACE.md`).** The first draft held him at level one through a night with fifteen pills. Canon's Qin Nan, with the God of War Soul at the same seventh rank, doubled his speed and reached level two in three days without a pill (C089). Qin Yan draws at a seventh's rate with none lost, and every pill goes into his body (O032). So: on the night of day 0 (after the tea at Qin Nan's gate, Ch01) his drawing and the Second Elder's three pills take him to level two before first light; on day 1's night the head's twenty take him to level three. Each settles at once (O033). Level four (organs, C033) waits for about fifty pills' worth (C091), which is the meeting's business. The hunger is the cost (§5.8).
- **He cultivates alone, behind a shut door (message 36).** The first draft had his parents around him while he cultivated, while canon's Qin Nan cultivates alone. Now he shuts his door, as Qin Nan does; his father appears only with the bottle return and the twenty.
- **The split post (D10; `MARTIAL_SOUL.md` §5.6).** His soul is his own shape, so when he moves with it out, it moves with him: a mirror, not a martial skill, and costly. Tie San, sent to fetch him, sees it; that is how the head knows. It is the first time anyone sees what a self-form soul does.
- **The head's twenty (D05).** A Yellow fifth rank draws ten to twenty with favour (C076); the head gives a seventh twenty on his own order the same day, the meeting to settle the rest. Qin Shou names the pool's limit; the Great Elder's men count the pills at the storeroom (the Great Elder's line presses the head's, C019). In U6 the narrator counts those twenty against Qin Nan's five hundred: the head's cost is larger.
- **Elder Ying and Qin Nan hear it.** "The second level? The day after your awakening?" is said aloud in the pavilion, so Qin Nan learns it there, and the disciples with him.
- **The jar under the floor (S-08) stays unspent.** The twenty came from the head, so Qin Shou's twelve stay hidden; S-08 is still KNOWN PARTLY.

## Footer
### State
- Location: the Qin compound, Linshui City (Qin Nan's courtyard; the Shou yard; the main hall; the Martial Skill Pavilion)
- Time: day 1, the monthly resource day, first light to midnight
- Qin Nan realm: 1 (Body Tempering level one in three double-hours that morning; the God of War Soul read six rays, then rose to Yellow seventh rank after devouring the ten pills; secret; Startling Thunder Saber in hand; his father has agreed to find him pills, up to five hundred)
- Qin Yan realm: 3 (Body Tempering level two before first light from a night of drawing and the Second Elder's three pills; level three by midnight from the head's twenty; every pill fused whole, each level settled at once; O032, O033, O034)
- Qin Yan soul: True Self Martial Spirit, Yellow seventh rank, seven yellow lights; unchanged by the pills; the Scarlet Flame Saber in the figure's hand
- Wounds: none
### Butterflies shown
- B5 the head's summons from day 0 -> the audience: the head feels a second level the day after awakening, hears of the split post, names the once-in-fifty-years seventh, orders twenty pills that day and silences his own steward on the pool [D05]
- B6 a seventh rank in the family that no one dares touch -> Qin Xiao names the steward's son as the reason he goes for the fallen genius instead; the canon fight runs whole [D06]
- B7 Lin Su's tea on the step -> Xiao Qin knows it by smell, Qin Nan drinks it cold, says "The tea was good" in the pavilion, and hears from his father that Qin Yan asked about him [D07]
- B8 the Second Elder's three and the head's twenty -> level two before first light, level three by midnight; the Great Elder's men count the twenty at the storeroom [D08]
- B9 a second level the day after awakening -> Elder Ying says it aloud before Qin Nan; Qin Yan meets Qin Nan before the disciples against his father's warning and takes Prairie Fire Saber, not Qin Nan's saber [D09]
- B10 the soul released at the scarred post -> the figure cuts with him and the post splits, scorched; Tie San sees it and the head names it [D10]
### Wires
SPENT: W-TEA-JAR | ALIVE: W-QN-JOY, W-FORECAST, W-ELDER-LINE, W-FATHER-BOW, W-SEVEN-RAYS, W-TALLY-38, W-QIN-LU-BOW, W-PILL-POOL | RESTED: W-SECT-CLOCK, W-SABER-HAND
### Panels
- U1 Qin Nan — canon: novel ch.3 / C025, C088
- U2 Qin Yan — home | AU: D05, D08, D10 / O033, O034
- U3 Qin Nan — canon: novel ch.3 / C025, C044, C088; AU: D07
- U4 Qin Nan — canon: novel ch.3–4 / C030, C047; AU: D06
- U5 Qin Nan — canon: novel ch.4–5 / C029, C048, C049, C088; AU: D09
- U6 Qin Nan — canon: novel ch.5 / C026, C088; AU: D07
- U7 Qin Yan — home | AU: D08 / O032, O033, O034
### Discoveries
- none (S-08 stays under the floor; the twenty came from the head)
SPECTATOR TEST: PASS
