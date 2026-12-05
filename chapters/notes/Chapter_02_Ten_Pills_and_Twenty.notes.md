# Chapter 02 — Ten Pills and Twenty · workshop notes

**Owns: the workshop record of `chapters/Chapter_02_Ten_Pills_and_Twenty.md`: its card, its canon claims, its looks and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.3–5 (read in full, QQ abook, message 34); manhua ch.3–6 staging and looks (C044–C049, C087); donghua ep.1–2 recaps only (W-09)
EVIDENCE: I
WITNESS: W-01, W-10
STAGING: O028, O032, O033, O034, O035, O036, D05, D06, D07, D08, D09, D10, D16, D17, D18 (WORKING; MARTIAL_SOUL.md §7.1 step 8; CAST §9.1 the pill jar S-08; BUTTERFLY_REGISTRY A2, A4; PB-02, PB-05, PB-07); U2, U5, U7, U9 short borrowed canon panels in Qin Nan's courtyard and the pavilion (novel ch.3–5, WRITING §6.3, STORY_LAWS L1)
OC PRESENT: yes (Qin Yan)
QIN YAN DRIVES: want="He meant to walk into that hall a level higher than he had come down from the altar." · against="The family meeting settles the rest, and meetings can be long." · choice="If my twenty come out of their ones, twenty of them go without this month so that I can eat. Then I don't want them." · deed="The fist came down."
```

## Canon span and how it was carried

Novel ch.3 (the God of War Soul reads six rays; level one in three double-hours; the provision; ten pills swallowed by the soul; the seventh ray; the gate smashed), ch.4 (Qin Xiao and Collapsing Fist; the pavilion; Elder Ying; the five finger marks; Qin Yu), ch.5 (Qin Yu and Elder Ying's warning; Startling Thunder Saber; the gate repaired; Qin Tian's visit; one hundred, two hundred, five hundred; "Good!"). **Rebuilt in message 39 (M-31, STORY_LAWS L1 and L10).** Day 1 is Qin Yan's: six of ten scenes, 67% of the words. Qin Nan's canon beats are carried in four short panels (U2, U5, U7, U9), each keeping the beat's key actions and lines in canon order; one beat (Qin Xiao's gate) now has its cause on the page in Qin Yan's line (D16). Day 1 runs from the night of day 0 to midnight.

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C033 · "The first level of Body Tempering tempered skin and flesh. The second tempered sinew and bone."
- U1 · fact=C034 · "Tie San stood at the gate in his black clothes."
- U2 · fact=C025 · "They stopped only when there were six."
- U2 · fact=C088 · "He had broken straight through to the first level of Body Tempering."
- U2 · fact=C024 · "That ancient voice was terrifying."
- U3 · fact=C087 · "He wore a long blue over-robe with gold borders and a darker blue pattern of clouds"
- U3 · fact=C027 · "He was the only man in the Qin family who had reached the Innate realm."
- U3 · fact=C090 · "A Yellow seventh rank martial soul appears in Linshui once in fifty years."
- U3 · fact=C076 · "The family has a share for a Yellow fifth rank martial soul."
- U3 · fact=C026 · "the whole family's disciples draw about a hundred pills a month"
- U3 · fact=C060 · "The Qin family has never sent a single disciple into the Xuanling Sect"
- U5 · fact=C044 · "Young master, this month's provision has come."
- U5 · fact=C026 · "An ordinary disciple might get only one."
- U5 · fact=C025 · "a seventh yellow light suddenly burst out"
- U5 · fact=C041 · "A martial soul was granted by heaven. Once awakened, it stayed the same for life."
- U5 · fact=C030 · "My martial soul is Yellow third rank. I've taken a Body Tempering Pill and I still haven't broken through!"
- U5 · fact=C047 · "Low-grade martial skill, Collapsing Fist!"
- U7 · fact=C029 · "Whoever broke the rule lost the right to enter it for life."
- U7 · fact=C048 · "Anyone who wants to go up must have the first level of Body Tempering."
- U7 · fact=C049 · "with a Yellow fourth rank martial soul, the Frost Bow"
- U7 · fact=C088 · "Startling Thunder Saber. When the saber falls, it is like startling thunder, fast as lightning…"
- U9 · fact=C088 · "nobody dares to bully my son, Qin Tian's son!"
- U9 · fact=C026 · "All the disciples of the Qin family together drew only about a hundred pills a month"
- U9 · fact=C088 · "A hundred Body Tempering Pills. If I could have two hundred, or even five hundred, that would be even better!"
- U10 · fact=C033 · "The fourth level tempered the organs."

## Looks

- "It was heavier than Old Notch and hot along the edge, and the flame ran down the blade to the dark iron guard" · foundation/QIN_YAN_MASTER_DESIGN.md 3.2, 3.5 (the saber; a weapon soul taken into the hand, novel ch.2, ch.8)
- "It split along one line, scorched black." · foundation/QIN_YAN_MASTER_DESIGN.md 3.2 (the scarlet flame scorches what it cuts)

- "Qin Shou's face went white." · reaction

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source: `novel ch.N` with the novel's words, `manhua chN pM` (a page in `canon/MANHUA_COVERAGE_CH1-5.md`), a `V-###` row, a design file, or `reaction`.

- "That ancient voice was terrifying." · novel ch.3 that ancient voice, too terrifying
- "yellow lights began to shine, one after another" · novel ch.3 one yellow light after another shone out
- "Inside the yellow light, the figure of a man rose from the ground" · novel ch.3 in the yellow light a figure rose from the ground and floated in mid-air
- "It wore red scale armour trimmed with gold, with horned shoulder plates and a white sash." · manhua ch3 p19 (red scale-plate armour, gold trim, horned shoulders, white sash)
- "Its hair was long and white, its face was hidden behind a horned mask, and red light glowed in its eyes." · manhua ch3 p19; ch3 p7 (red eye glow)
- "It stood about twice as tall as Qin Nan" · manhua ch3 p20 (about twice his height)
- "the aura that came off it was ancient, deep and endless" · novel ch.3 ancient, abyssal, endless aura
- "gathered around his body as a thin white mist" · novel ch.3 gathered into a faint white mist
- "faster than my old Yellow first rank Red Flame Blade" · novel ch.3 his Yellow first rank Red Flame Blade; manhua ch3 p16 my old Yellow first rank martial soul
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
- "His arms were heavy and his breath was short" · foundation/MARTIAL_SOUL.md §5.6 (the cost of the moving form, R6)
- "a second string of crackling ran through his bones, louder than the one at dawn" · novel ch.9 (C091); foundation/MARTIAL_SOUL.md §5.8
- "He was a tall man." · novel ch.6 Qin Tian tall
- "long silver-white hair was swept back and hung loose behind him" · V-021 (kanman ch.6 pages 29 and 33)
- "thick white brows, a white moustache and a pointed white beard" · V-021
- "long blue over-robe with gold borders and a darker blue pattern of clouds, over a white robe with a black crossed collar, and black boots" · V-021
- "Qin Shou's face went pale." · reaction
- "red lattice door" · manhua ch4 p3 (maid enters by a red lattice door)
- "a seventh yellow light suddenly burst out" · novel ch.3 the seventh yellow light burst out; manhua ch4 p20
- "forgetting old friendship" · novel ch.3 old friendship (a phrase, not a look)
- "long pale silver-blue hair and pale blue eyes, and he wore a grey-green long robe with white lapels and grey trousers" · V-010; manhua ch5 p4
- "tall hall of four storeys, with sweeping eaves of dark grey tile and red-brown timber brackets" · manhua ch5 p20; V-012
- "long white hair hung down at the back" · V-011; manhua ch5 p22
- "silver hair tied in a high ponytail with a jade ornament" · V-010; manhua ch5 p33
- "looked as if they had been carved with a saber" · novel ch.5 as if carved with a saber
- "A Yellow seventh rank martial soul, and the first level of Body Tempering on the altar itself!" · V-018; chapters/Chapter_01_Thirty_Seven_to_Nothing.md (the reading and the breakthrough, D02, D04); foundation/MARTIAL_SOUL.md §7.2 (the city's talk)
- "the seven yellow lights stayed seven" · V-018; foundation/ADAPTATION_TALENT.md §2.8 (pills never raise his soul's grade)
- "Tie San stood at the gate in his black clothes" · novel ch.18 a middle-aged man in black (C058)
- "His nose still sat a little crooked at the bridge." · foundation/OC_HISTORY.md (the broken nose at fourteen, DF-09)
- "a green long sword floated up out of them, five feet long, with a gold guard, wrapped in blue flame" · novel ch.3 a green long sword five chi long; manhua ch5 p4 (jade-green sword, gold eye-guard); manhua ch4 p26 (blue flame)
- "with a pale green jade bottle on a tray" · manhua ch4 p3 (pale celadon bottle on a tray); novel ch.3 a jade bottle on a tray
- "Ten small red pills lay inside the bottle." · manhua ch4 p7 (about ten small red pills)
- "from the tall human-shaped soul" · novel ch.3 the tall human-shaped martial soul
- "his green long sword, and three yellow lights came from it" · novel ch.3 a green long sword giving off three yellow lights
- "his face deathly pale" · novel ch.4 his face extremely pale
- "with a jade ring on one finger and plum silk on his back" · foundation/CAST.md §9.5 (a jade ring; plum silk, better than a steward should wear)
- "put the bottle inside his robe" · novel ch.3 a jade bottle (the provision's vessel)
- "The top of his head was bald, and long white hair hung down at the back." · V-011; manhua ch5 p22
- "He had a long white beard and a scar on his cheek." · V-011; manhua ch5 p22
- "a youth with silver hair turned round" · V-010; manhua ch5 p33
- "Among more than ten books he found a yellowed old one" · novel ch.5 more than ten books; a yellowed ancient book
- "He had silver hair tied in a high ponytail with a jade ornament, and a sharp face." · V-010; manhua ch5 p33
- "His eyes were red at the rims." · reaction
- "a yellowed book in his hand" · novel ch.5 a yellowed ancient book
- "a thin manual with a scorched corner" · foundation/TECHNIQUES.md (Prairie Fire Saber, the fire skill he chose)
- "a pale green jade bottle" · manhua ch4 p3
- "grey brick beside the red-pillared pavilion" · manhua ch2 p23 (red-pillared pavilion over a paved yard); V-012
- "counted pills into a jade bottle" · novel ch.3 a jade bottle (the provision's vessel)
- "the stunned old man" · novel ch.4 the old man (a person, not a look)
- "still in yesterday's long black robe" · novel ch.1 a black long robe; V-016
- "the tall hall of red and gold with the dark green tiled roof" · V-015 (multi-tier red-and-gold palace, dark green tiled roof, plaque Qin Manor)
- "tall and broad in the shoulder, his black hair tied up high with a plain cloth tie" · V-017; foundation/OC.md
- "Pink petals from the blossom tree had blown across the bricks around him" · V-041 (donghua zbnNw5pRAn8 12:45–20:30)

## Butterfly pass

Scene by scene: the canon premise each scene inherits, and what the butterflies have made of it on this page (gate 45, rule 70, M-42; checked in message 60).

- Three Pills · kept · no canon premise: the Shou house the morning after (D08, D10)
- The God of War Soul · kept · Qin Nan alone in his courtyard; nothing Qin Yan has done can reach his waking, and the canon beat stands whole
- The Family Head · kept · no canon premise: the family head and Qin Yan (D05)
- The Nose · kept · no canon premise: Qin Yan and Qin Xiao in the lane (D16)
- The Broken Gate · canon: Qin Xiao comes for the pills full of pride, owing nobody · now: "dried blood under a nose swollen crooked"
- Twenty Counted · kept · no canon premise: the storeroom count (D16, D17)
- The Martial Skill Pavilion · kept · Qin Yu has not yet met Qin Yan; the canon quarrel stands, and its sequel is Qin Yan's scene after it (D18)
- Prairie Fire · kept · no canon premise: Qin Yan at the pavilion (D09, D18)
- Father · canon: Qin Tian's visit and the pills concern his son alone · now: "This morning Qin Yan of the Shou yard asked me whether I had been to see you."
- Twenty Pills · kept · no canon premise: the Shou house (D08)

## Integration

Each scene born from a world that has had Qin Yan in it for sixteen years (rule 75, gate 48, M-52; message 77 pass, measured against novel ch.2).

- Three Pills · premise: "people talked of only two things" · logic: "He had seen it. Even that cold face had changed." · interplay: "The family head is waiting." · ripple: "the Great Elder's servant had said their door stayed open."
- The God of War Soul · premise: "Only one man in the whole family had shouted for him." · logic: "The first thing now is to see what this God of War Soul really is…" · interplay: "He remembered that one voice from the square." · ripple: "He had broken straight through to the first level of Body Tempering."
- The Family Head · premise: "The bows in this lane were for a Yellow seventh rank martial soul." · logic: "A boy who would refuse pills that came out of the branch line's bowls, and send back the Great Elder's ten, was not a boy the Great Elder could buy." · interplay: "You count like your father." · ripple: "Now the twenty are the family head's order, and nobody can say they came out of the branch line's bowls."
- The Nose · premise: "Today he took the short one." · logic: "Yesterday you were the young master's whetstone. Today you think you can walk down our lane?" · interplay: "Or do you want me to break your nose a second time?" · ripple: "And Qin Xiao was going there because Qin Yan had put him against a wall."
- The Broken Gate · premise: "The whole family is crawling to the steward's brat today." · logic: "You're a waste now. The pills are no use to you at all." · interplay: "It's Aunt Lin's tea, from the Shou yard." · ripple: "dried blood under a nose swollen crooked"
- Twenty Counted · premise: "He came from me," · logic: "I came to see the family's arithmetic for myself." · interplay: "Then count them again in front of me." · ripple: "From today, Qin Yan decided, he would count everything that came to the Shou house, in front of whoever handed it over."
- The Martial Skill Pavilion · premise: "This morning the steward's brat broke his nose, and now you too?" · logic: "A waste like you holding Body Tempering Pills is wasting heaven's gifts!" · interplay: "Just now I used all of it to give your little brother a beating." · ripple: "Next time, you'd better not run into me."
- Prairie Fire · premise: "Now the waste says he beat him too. In one morning." · logic: "The Longhu Mountains don't forbid anything." · interplay: "The tea was good," · ripple: "I'll pick the place. You won't know it until you're standing in it."
- Father · premise: "This morning Qin Yan of the Shou yard asked me whether I had been to see you." · logic: "From now on, nobody dares to bully my son, Qin Tian's son!" · interplay: "Qin Nan thought of the jar of cold tea and said nothing." · ripple: "that very morning twenty had gone to Qin Yan on the head's order"
- Twenty Pills · premise: "Tie San says you counted the head's pills in front of Qin Lu." · logic: "Qin Lu does nothing carelessly." · interplay: "Then neither will I," · ripple: "If he walked into that meeting at the fourth level, no argument they had would stand."

## Soul

What True Self Martial Spirit did in this chapter (gate 44, rule 66, M-38; codes: `foundation/QIN_YAN_MASTER_DESIGN.md` 3.7, rebuilt from the canon in message 56).

- shown · A1 · "He cut, and it cut in the same line at the same moment"
- shown · A5 · "The Scarlet Flame Saber came out of the figure's grip and into his own."
- held · "Qin Yan did not even bother to release his martial soul." · Qin Xiao has no cultivation; a fist is the insult (ch.15 precedent: Qin Nan will not waste his soul on Changkong)

## Voice

His own words (message 6, O010): playful, bold, ruthless when angered and pushed, adaptive, extremely loyal. Each line quotes him being it (rule 64, gate 43; `foundation/STYLE_CANON.md` §9). Rewritten in message 50 ("Correct all chapters").

- playful · "Or do you want me to break your nose a second time?"
- playful · "Two years ago, once. Today, twice."
- playful · "If one pill is missing again, I'll count it in front of the family head."
- bold · "Family head," Qin Yan said. "Where do the twenty come from?"
- bold · "Then let it stay open. The Shou house won't walk through it."
- loyal · "Bow to him, not me. He did the hard part. He raised me."
- loyal · "Qin Yan turned back."
- ruthless · push=Qin Xiao mocks his father's bow in the lane, the old insult he was warned about · "The fist came down."
- adaptive · "He had learned no martial skill for this. The figure had simply moved when he moved."

## Design notes (why each new thing happens)

- **Whose chapter (message 39, M-31, STORY_LAWS L1, L10).** The first build gave Qin Yan 26% of the words and nothing to do but receive pills. Rebuilt: he wants something (to walk into the main hall as more than luck, then level four before the meeting), people act against him (Qin Xiao in the lane, Qin Lu at the storeroom, Qin Yu on the steps), he chooses (refusing twenty taken from other bowls; stopping his fist; turning back for Qin Nan; fire over thunder; all twenty in one night), and his body does it (the post, the lane, the count, the climb).
- **The city's talk on day 1 (message 35, M-27).** Kept in the lanes as he walks to the main hall; the opening carries it before he is named (rule 49).
- **The audience (D05).** The head feels a second level that sits like a year's, names the once-in-fifty-years measure, orders twenty. Qin Yan asks where they come from: a branch son who reads accounts (DF-07) and whose inner want is that no one bends his people (OC.md). The head's answer, "my order, not anyone's bowl", is why the Great Elder says "on your own word" in Chapter 03. He refuses Tie San's protection: "I'll settle my own trouble."
- **The lane (D16; PB-05).** The broken nose at fourteen was over a joke about the bow; Qin Xiao makes it again. Qin Yan's flaw (no stop at enough) pulls, and this time the fist comes down: the nose is broken from the other side, as promised two years before; the cost to his father is said aloud and accepted (message 50 rewrite, rule 64). Qin Xiao's own words carry the canon cause of the gate ("one in this house who's lower than me"), and his right wrist is what he rubs as he walks in. Qin Yan turns back for Qin Nan and arrives after the fight, so the canon win, blow and line stay Qin Nan's (L2).
- **At the broken gate.** Qin Yan sees a Yellow first rank break a Yellow third rank the day after, and says so. Qin Nan answers "ten pills, my father's". Qin Yan lets it lie: S-01 holds (he never learns of the God of War Soul in Arc 1), but the question is his.
- **The storeroom (D17; O036).** The twenty were counted by the Great Elder's men in the first build; now Qin Lu sits in, the clerk's bottle holds nineteen, and the steward's son counts aloud. "So can winters" is the Ledger Winter (S-04).
- **The steps (D18).** Qin Yu, just warned by Elder Ying, meets the one who twisted his brother's wrist: "The Longhu Mountains don't forbid anything… I'll pick the place." Paid in Chapter 03 (D20).
- **Floor two (D09; PB-07).** Seen from his side: he wanted the fast single cut, the pavilion gives books to whoever reaches them first, and Prairie Fire fits the moving form (every sweep doubled) and answers "Half-Cut Yan".
- **The climb (message 36, M-28; O034).** Three pills and a night of drawing to level two; twenty in one night to level three. His father says five tonight; he takes all twenty (his flaw, on the page).
- **The split post (D10; MARTIAL_SOUL §5.6).** He tests the soul's own shape on purpose at grey light; Tie San sees it.
- **The jar under the floor (S-08) stays unspent.**

## Engine

Every scene built on `foundation/CANON_ENGINE.md` (rule 71, gate 46, M-46; rebuilt message 67, M-47). Each quote stands verbatim in its scene.

- Three Pills · cause: "He meant to walk into that hall a level higher than he had come down from the altar." · stakes: "A Yellow seventh rank martial soul drew spiritual energy faster than any lower rank." · answer: "In all his years at the family head's side he had never seen such a thing." · inference: "If the family heard, who would believe it?" · account: "That was where his training would go."
- The God of War Soul · cause: "The first thing now is to see what this God of War Soul really is…" · stakes: "This cultivation speed must be dozens of times faster than my old Yellow first rank Red Flame Blade!" · answer: "He joined his mind with it." · inference: "The God of War Soul had reached the Yellow sixth rank." · account: "With this God of War Soul, my dream of becoming strong is no longer empty talk."
- The Family Head · cause: "Because a gift from that side of the family is a debt, family head." · stakes: "He was the only man in the Qin family who had reached the Innate realm." · answer: "Speaking like that to the family head, the only Innate cultivator in the Qin family?" · inference: "was not a boy the Great Elder could buy" · account: "Now the twenty are the family head's order, and nobody can say they came out of the branch line's bowls."
- The Nose · cause: "Your father must have bowed very low for that." · stakes: "The second level of Body Tempering against no cultivation at all." · answer: "Neither of them did." · inference: "And Qin Xiao was going there because Qin Yan had put him against a wall." · account: "You couldn't remember it before. Now you will."
- The Broken Gate · cause: "Your Body Tempering Pills." · stakes: "Today I'll show you the gap between a Yellow third rank martial soul and a Yellow first rank martial soul!" · answer: "His martial soul had taken a heavy blow, and his body was hurt along with it." · inference: "So… the God of War Soul can devour pills and raise its grade!" · account: "If he had enough pills, couldn't the God of War Soul rise to the Mystic grade"
- Twenty Counted · cause: "He came from me," · stakes: "Ten pills could not carry a Yellow first rank martial soul through a level in one night." · answer: "The two men by the door had stopped grinning." · inference: "Everyone in the storeroom understood what had just happened." · account: "From today, Qin Yan decided, he would count everything that came to the Shou house"
- The Martial Skill Pavilion · cause: "Anyone who wants to go up must have the first level of Body Tempering." · stakes: "Whoever broke the rule lost the right to enter it for life." · answer: "Qin Yu's anger drained away at once." · inference: "It seems the ten pills the family head forced through for you worked very well." · account: "This is the one!"
- Prairie Fire · cause: "The pavilion gave books to whoever reached them first, and that was not him." · stakes: "a middle-grade saber skill of wide, sweeping cuts" · answer: "none of them could tell what they were seeing" · inference: "So that was why the jar had come." · account: "This skill did not stop at all."
- Father · cause: "But the God of War Soul could devour pills and raise its grade" · stakes: "All the disciples of the Qin family together drew only about a hundred pills a month" · answer: "Shock showed on Qin Tian's face." · inference: "It was outrageous." · account: "If I could have two hundred, or even five hundred, that would be even better!"
- Twenty Pills · cause: "Qin Lu does nothing carelessly." · stakes: "His grandfather had died trying to reach it." · answer: "Five tonight. Five tomorrow. Your grandfather went too fast." · inference: "If he walked into that meeting at the fourth level, no argument they had would stand." · account: "The fourth level before the family meeting,"

## Retired lines

Spoken lines a rebuild changed, each with its reason (gate 47, rule 73).

- "Her martial soul was Yellow first rank too. Don't tell her you drank it cold." · why: message 77 (M-55, rule 77): a quip ending in my own manner, not the novel's; rewritten as a plain line that states his thought or reason in the novel's idiom, the same beat and the same voice kept
- "Level four before the meeting," · why: message 77 (M-55, rule 77): a quip ending in my own manner, not the novel's; rewritten as a plain line that states his thought or reason in the novel's idiom, the same beat and the same voice kept
- "Let Qin Lu count that." · why: message 77 (M-55, rule 77): a quip ending in my own manner, not the novel's; rewritten as a plain line that states his thought or reason in the novel's idiom, the same beat and the same voice kept
- "But it cuts." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "He can carry the pretty one." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "Because the count is mine. I'm not letting a rock settle it. Has the family head seen him since?" · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "I asked him in front of Tie San, father. A man who answers in front of a witness has to keep his word. Now the twenty are the family head's order, and nobody can say they came out of the branch line's bowls. And if I ever ask the wrong man, I'll ask louder." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "It's a lane," · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "Move. Or does the nose want a matching side?" · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "Now it's crooked from both sides. That's straight." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "Then the thirty-eighth bout will be worth something. Your gate needs a carpenter." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "So can winters, steward Qin Lu. We had one. Three winters ago my father stood it out in our yard, in front of you." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "Then let it stay open. The Shou house won't walk through it. The Great Elder can feel the draught." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "And next month, have the clerk count before I get here. It saves time." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "He walked into both." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "He took the thunder," · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "I took the fire." · why: message 77 (M-55, rule 77): a quip or a riddle in my own manner; rewritten as a direct line in the novel's idiom (a plain taunt, a stated reason, a number), the same beat and the same voice kept
- "You beat my brother? What's wrong with my brother taking your pills? A waste like you holding Body Tempering Pills is wasting heaven's gifts!" · why: message 77 (rule 75, integration): Qin Yu now names the steward's son too, since Qin Yan broke his brother's nose that morning; canon's line kept whole after the added clause

## Footer
### State
- Location: the Qin compound, Linshui City (Qin Nan's courtyard; the Shou yard; the main hall; the Martial Skill Pavilion)
- Time: day 1, the monthly resource day, first light to midnight
- Qin Nan realm: 1 (Body Tempering level one in three double-hours that morning; the God of War Soul read six rays, then rose to Yellow seventh rank after devouring the ten pills; secret; Startling Thunder Saber in hand; his father has agreed to find him pills, up to five hundred)
- Qin Yan realm: 3 (Body Tempering level two before first light from a night of drawing and the Second Elder's three pills; level three by midnight from the head's twenty; every pill fused whole, each level settled at once; O032, O033, O034)
- Qin Yan soul: True Self Martial Spirit, Yellow seventh rank, seven yellow lights; unchanged by the pills; the Scarlet Flame Saber in the figure's hand
- Wounds: none
### Butterflies shown
- B5 the head's summons from day 0 -> the audience: the head feels a second level the day after awakening, hears of the split post, names the once-in-fifty-years Yellow seventh rank martial soul, orders twenty pills on his own order, not from anyone's bowl, after Qin Yan asks [D05]
- B6 a seventh rank in the family that no one dares touch -> Qin Xiao names the steward's son as the reason he goes for the fallen genius instead; the canon fight runs whole [D06]
- B7 Lin Su's tea on the step -> Xiao Qin knows it, Qin Nan drinks it cold, says "The tea was good" in the pavilion, and hears from his father that Qin Yan asked about him [D07]
- B8 the Second Elder's three and the head's twenty -> level two before first light, level three by midnight, all twenty in one night against his father's "five tonight" [D08]
- B9 a second level the day after awakening -> Elder Ying says it aloud; Qin Yan takes Prairie Fire Saber, not Qin Nan's saber [D09]
- B10 the soul released at the scarred post -> the figure cuts with him and the post splits, scorched; Tie San sees it and the head names it [D10]
- B16 the father's bow joked about in the lane -> Qin Yan pins Qin Xiao and breaks his nose again; Qin Xiao goes for "one lower"; Qin Yan turns back and reaches the broken gate after the fight [D16]
- B17 the Great Elder's line counting the twenty -> Qin Lu sits in at the storeroom; nineteen, counted again, twenty [D17]
- B18 a twisted wrist and a broken sword on one brother in one morning -> Qin Yu names the Longhu: "I'll pick the place" [D18]
### Wires
SPENT: W-TEA-JAR, W-SABER-HAND | ALIVE: W-QN-JOY, W-FORECAST, W-ELDER-LINE, W-FATHER-BOW, W-SEVEN-RAYS, W-TALLY-38, W-QIN-LU-BOW, W-PILL-POOL | RESTED: W-SECT-CLOCK
### Panels
- U1 Qin Yan — home | AU: D08, D10 / O032, O033, O034
- U2 Qin Nan — canon: novel ch.3 / C025, C088
- U3 Qin Yan — home | AU: D05 / O033, O036
- U4 Qin Yan — home | AU: D16 / PB-05
- U5 Qin Nan — canon: novel ch.3–4 / C025, C044, C030, C047; AU: D06, D07
- U6 Qin Yan — home | AU: D16, D17 / O036
- U7 Qin Nan — canon: novel ch.4–5 / C029, C048, C049, C088
- U8 Qin Yan — home | AU: D09, D18 / PB-07
- U9 Qin Nan — canon: novel ch.5 / C026, C088; AU: D07
- U10 Qin Yan — home | AU: D08 / O032, O033, O034
### Discoveries
- none (S-08 stays under the floor; the twenty came from the head)
SPECTATOR TEST: PASS
