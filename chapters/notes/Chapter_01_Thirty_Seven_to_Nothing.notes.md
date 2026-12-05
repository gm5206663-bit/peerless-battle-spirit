# Chapter 01 — Thirty-Seven to Nothing · workshop notes

**Owns: the workshop record of `chapters/Chapter_01_Thirty_Seven_to_Nothing.md`: its card, its canon claims and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.1–2 (read in full); manhua ch.1 staging (C053); donghua ep.1 recaps only (W-09)
EVIDENCE: I
WITNESS: W-01, W-10
STAGING: O009, O010, O028, O016, O018, O019, O020, O021, O022, O025, DF-20 (WORKING; ceremony staging foundation/MARTIAL_SOUL.md §7.1; his life foundation/OC_HISTORY.md); U4 a borrowed canon panel, Qin Nan's courtyard (novel ch.2, WRITING §6.3)
OC PRESENT: yes (Qin Yan)
QIN YAN DRIVES: want="A stone on an altar doesn't settle my account with you!" · against="A second grade is fine. A third is good. Don't hope for too much." · choice="He pushed the jade bottle back across the table." · deed="Thirty-seven to nothing, young master!"
```

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C003 · "person draw in the spiritual energy of heaven and earth and cultivate."
- U1 · fact=C004 · "Luohe Kingdom, the Qin family was holding its martial soul awakening ceremony."
- U1 · fact=C053 · "Anyone who disturbed an awakening would be punished by house law."
- U1 · fact=C005 · "This is a Yellow fifth rank martial soul! A Yellow fifth rank beast martial soul!"
- U2 · fact=C007 · "technique of his own, and it was ranked a middle-grade martial skill."
- U2 · fact=C011 · "called the first genius of Linshui City before he had even awakened."
- U2 · fact=C009 · "This was the Red Flame Blade."
- U2 · fact=C040 · "Most people awakened a martial soul of Yellow second rank or higher."
- U3 · fact=C033 · "He has broken through to the first level of Body Tempering. On the altar!"
- U3 · fact=C027 · "He looked at Qin Yan for a long time without any expression."
- U3 · fact=C011 · "The Martial King only said the young master's martial soul would be Yellow fifth rank or above!"
- U3 · fact=C060 · "my Qin family will finally have someone to send!"
- U5 · fact=C076 · "Ten was what the Great Elder's own son drew in a whole month."
- U5 · fact=C005 · "A Yellow fifth rank martial soul appears in Linshui only once in three years!"
- U4 · fact=C033 · "flesh first, then sinew and bone, then the organs, then the blood."
- U4 · fact=C024 · "Even his father did not know it."
- U4 · fact=C023 · "It needed no spiritual energy and asked no price."
- U4 · fact=C086 · "To break it was the same as breaking your own body."

## Looks

- "A Yellow seventh rank martial soul! In all of Linshui such a martial soul appears perhaps once in fifty years." · foundation/MARTIAL_SOUL.md (seven yellow lights at the awakening, O009)
- "A Yellow seventh rank martial soul, so what?" · foundation/MARTIAL_SOUL.md (O009)
- "The bald youth's face went red to the ears, and he could not say a word." · reaction
- "Changkong's face went from white to purple." · reaction

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source: `novel ch.N` with the novel's words, `manhua chN pM` (a page in `canon/MANHUA_COVERAGE_CH1-5.md`), a `V-###` row, a design file (`foundation/<FILE>.md §`), or `reaction` (a face or eyes changing colour with feeling). `visual_desk.py` TRACE fails any sentence with a colour or size word that no line here covers, and any line whose words are not in the chapter.

- "tall hall of several storeys, red and gold, with a dark green tiled roof" · manhua ch1 p2 (multi-tier red-and-gold hall, dark green tiled roof, Qin Manor)
- "pitch-black altar" · novel ch.1 the pitch-black altar
- "pale blue robes with black sashes" · manhua ch2 p7, p15 (youths in pale blue, black sash, cloth-ribbon topknots)
- "pink or lilac dresses" · manhua ch2 p14; ch1 p21
- "grey hair in a topknot held by a hairpin and wore a dark grey robe" · manhua ch2 p11
- "long white hair and a long white beard, and wore a white robe trimmed with gold" · manhua ch1 p3; ch2 p11
- "long purple hair and purple eyes" · manhua ch1 p6, p7
- "white robe with a crossed collar, tied with a black cord, under a dark open over-coat, with a red gem at the collar" · manhua ch1 p6
- "The black altar began to work" · novel ch.1 the pitch-black altar began to turn
- "Wisps of white light came out of it, like something in a dream" · novel ch.1 wisps of white light spread out, like a dream
- "his purple eyes narrowed with effort" · manhua ch1 p7 (purple eyes, a scowl of effort)
- "When the fifth yellow light rose, a huge white tiger leaped up" · novel ch.1 a full five yellow lights…huge white tiger phantom
- "Its fur was white with black stripes, and its eyes were green" · manhua ch1 p8
- "It leaped inside rings of gold light, and Changkong, sitting under it, looked small" · manhua ch1 p8 (leaping inside gold rings; Changkong small below it)
- "felt a huge pressure" · novel ch.1 felt a huge sense of pressure
- "Five yellow lights!" · novel ch.1 five yellow lights
- "white tiger over his head" · manhua ch1 p8
- "gathered around his body as a thin white mist" · novel ch.3 the spiritual energy of heaven and earth came rolling in…gathered into a faint white mist (the canon's picture of a soul drawing energy); foundation/ADAPTATION_TALENT.md §2.7
- "a tall youth watched the tiger" · foundation/OC.md Appearance (tall for sixteen)
- "taller than the youths around him and broad in the shoulder" · foundation/OC.md Appearance
- "sun-browned and strikingly handsome, with straight dark brows, a small bump on his nose" · foundation/QIN_YAN_COMPLETE_DESIGN.md §14.1
- "His black hair was tied up high with a plain cloth tie" · foundation/OC.md Appearance
- "pale blue robe washed to grey-blue, with a darned patch below the left shoulder blade and a brown leather belt instead of a black sash" · foundation/QIN_YAN_COMPLETE_DESIGN.md §14
- "big, square and plain, with cropped hair and forearms flecked with forge burns" · foundation/CAST.md §9.4
- "a thin, sharp-featured girl with ink on her left cuff" · foundation/CAST.md §9.4
- "long, thin face that nobody remembered, mild eyes, a steward's plain grey robe" · foundation/CAST.md §9.1
- "He wore a long black robe" · novel ch.1 wearing a pitch-black robe
- "long black hair was tied up high with a small silver crown piece" · V-006 (donghua key art), V-016 (donghua still)
- "His face was plain and his body was a little thin" · novel ch.1 plain-looking; inside his somewhat thin body
- "His skin was slightly pale" · novel ch.1 slightly pale skin…as if he had only just recovered from a serious illness
- "middle of the black stone" · novel ch.1 the pitch-black altar
- "Wisps of white light floated up from under the altar" · novel ch.1 wisps of white light at once drifted out from under the altar
- "a knot of youths in pale blue robes" · manhua ch1 p20
- "More and more white light floated out of the altar" · novel ch.1 more and more white light drifted up from the altar
- "Qin Nan's face turned a little red, and rings of golden light burst out around him" · novel ch.1 his face flushed slightly; manhua ch1 p23 (a burst of golden light rings)
- "from inside his thin body" · novel ch.1 inside his somewhat thin body
- "One yellow light rose up out of Qin Nan's body, and a pillar of light went straight up over the roofs of the hall into the red clouds" · novel ch.1 a single yellow light suddenly rose up; manhua ch1 p25
- "a big saber wrapped in flame slowly appeared, floating above his head" · novel ch.1 a great saber wrapped all over in flame…slowly appeared; manhua ch1 p27
- "a broad, curved, single-edged blade of dark red, with a gold ring at the end of its hilt and a gold guard worked with clouds" · manhua ch1 p27; ch2 p25–27, p41
- "One yellow light?" · novel ch.1 One yellow light?
- "white-bearded Second Elder" · manhua ch2 p11–12
- "walked away with long strides" · novel ch.2 strode straight away
- "bald, heavy youth in a black robe over white" · manhua ch2 p16
- "the black robe walking away" · novel ch.1 pitch-black robe
- "shouted at the black robe" · novel ch.1 pitch-black robe
- "his white beard shaking" · manhua ch2 p11
- "Three yellow lights rose behind Qin Shi, and in them floated an Iron Hammer" · foundation/CAST.md §9.4
- "a square-headed iron hammer as long as he was tall" · foundation/CAST.md §9.4
- "Two yellow lights rose behind Qin Wan, and in them floated an Ink Brush, a Yellow second rank martial soul: a long writing brush with a black tip" · foundation/CAST.md §9.4
- "cold black stone" · novel ch.1 the pitch-black altar
- "The white light came into his body and gathered at his hands" · foundation/MARTIAL_SOUL.md §7.1
- "A ring of yellow light rose behind Qin Yan" · foundation/MARTIAL_SOUL.md §7.1
- "among seven separate yellow lights, stood a figure made of yellow light" · foundation/OC.md Appearance (his spirit); V-018
- "broad in the shoulder, with roughly tied hair and the sleeves of a robe tied back for practice" · foundation/MARTIAL_SOUL.md §1 (Form); V-018
- "It was much bigger than he was, and he looked small sitting under it" · foundation/MARTIAL_SOUL.md §1 (Size); manhua ch1 p8
- "The blade was scarlet and wrapped in flame" · foundation/MARTIAL_SOUL.md §3.2; V-018
- "seven separate yellow lights" · foundation/MARTIAL_SOUL.md §1
- "his standing was no small thing" · novel ch.1 his standing and status were no small thing
- "Changkong's face had gone white" · reaction
- "and then settle at once, as steady as if he had held this level for years" · reaction; the best foundation at every level (USER, O033; foundation/ADAPTATION_TALENT.md §2.8: his breath steadies at once)
- "The Second Elder's voice cracked on the word." · reaction (foundation/MARTIAL_SOUL.md §7.1 step 6)
- "At that moment, every elder and disciple in the square felt a pressure, heavier than the white tiger's had been" · novel ch.1 felt a huge sense of pressure (the tiger); a higher grade, a heavier pressure (C003; foundation/MARTIAL_SOUL.md §7.2)
- "The Second Elder's white beard was shaking, and his face was full of a wild excitement" · manhua ch2 p11 (white beard); novel ch.1 his face filled with excitement (for Changkong); foundation/MARTIAL_SOUL.md §7.1 step 6
- "The bald, heavy youth in the black robe over white pushed his way to the front again." · manhua ch2 p16
- "In the afternoon a servant of Qin Lu's brought a jade bottle with ten Body Tempering Pills" · novel ch.3 a jade bottle of pills (C055); foundation/MARTIAL_SOUL.md §7.1 step 7
- ""A small gift from the Great Elder," the servant said, "for the family's new genius."" · foundation/MARTIAL_SOUL.md §7.1 step 7
- "He was a middle-aged man in black, with darkish skin and a cold face, and the people in the lane stepped out of his way" · novel ch.12 (middle-aged, in black, skin a little dark, a cold face, people keep their distance); foundation/CAST.md §9.7
- "Qin Lu's jade bottle stood in front of him, unopened." · novel ch.3 jade bottle (C055); foundation/MARTIAL_SOUL.md §7.1 step 7
- "He pushed the jade bottle back across the table." · foundation/MARTIAL_SOUL.md §7.1 step 7
- "an old man with a ruddy face, dressed in a robe of gold silk" · novel ch.6 (old man, ruddy, gold robe); foundation/CAST.md §4
- "sleek, well-fed man of fifty with a trimmed beard, a jade ring and a plum silk robe" · foundation/CAST.md §9.5
- "the seven yellow lights were gone" · foundation/MARTIAL_SOUL.md §1
- "courtyard paved with grey brick" · manhua ch2 p24, p50
- "A red-pillared pavilion with lattice panels and a grey tiled roof stood under a green tree, with low halls behind it" · manhua ch2 p23–24
- "His pale face turned red, like the face of a man who had drunk wine" · novel ch.2 his rather pale face turned red, like a man who had drunk too much wine
- "a ball of red thunder the size of a fist" · novel ch.2 a fist-sized ball of red lightning
- "a bolt of red lightning" · novel ch.2 a bolt of red lightning; manhua ch2 p31
- "a ball of red thunder had appeared in his body" · novel ch.2 inside his body there was now a ball of red lightning
- "this red thunder is a martial soul without a master" · novel ch.2 This ball of red lightning is a masterless martial soul
- "like a pool of black water pressing in on itself" · novel ch.2 the black light turned thick…like a pool of liquid, pressing in on itself again and again
- "Lines of blue script appeared in the air around him" · manhua ch2 p45
- "exploded into burning pieces, and then into a sky full of red points of light, like wisps of flame" · manhua ch2 p43–44; novel ch.2 turned into red points of light filling the sky, like wisps of flame
- "Qin Nan's face went white at once" · novel ch.2 his face instantly went white
- "The black water on his palm" · novel ch.2 the black liquid on his palm
- "The red points of light were swept in" · novel ch.2 countless red points were drawn in at once
- "a flash of purple-white light at his belly" · manhua ch2 p46
- "The red thunder swallowed them all" · novel ch.2 the red lightning swallowed all these red points
- "Then the red thunder exploded" · novel ch.2 the ball of red lightning suddenly burst open
- "filled with red veins" · novel ch.2 eyes full of red veins
- "spread through the whole Qin family" · novel ch.2 spread through the whole Qin family and Linshui City
- "a banner with the word "Tea" hung outside a teahouse under a string of red lanterns" · manhua ch2 p18
- "men in plain blue and khaki robes sat round a table with their teacups" · manhua ch2 p19–22
- "his ink-stained hands" · foundation/CAST.md §9.1
- "His eyes were red" · reaction
- "a square paved with stone, cracked in places" · manhua ch1 p20 (cracked stone paving)
- "an ancient, mysterious and terrifying aura" · novel ch.2 a profound, terrifying, ancient aura
- "chant an old incantation" · novel ch.2 chanted line after line of an ancient incantation
- "An ancient, overbearing voice roared through his head like a thousand thunderclaps" · novel ch.2 an ancient, domineering voice, as though countless thunderbolts were surging past at once
- "a wooden post scarred by eight years of saber cuts" · foundation/OC_HISTORY.md §3 (the Shou yard)
- "Qin Nan's gatehouse had a painted beam and red pillars" · manhua ch5 p17 (Qin Nan's gatehouse)
- "At the edge of the square stood two tall black pillars carved with runes, and on the day of the ceremony the runes glowed blue" · V-040 (donghua zbnNw5pRAn8 3:00–6:45)
- "Pink blossom hung over the back wall" · V-041 (donghua zbnNw5pRAn8 12:45–20:30)
- "His black hair was tied back, with a streak of white at one temple, and dark cloth was wound round both his forearms" · V-028 (manhua ch19 p9; ch27 p14)
- "Qin Yan cracked his knuckles." · foundation/OC.md (his hands, saber calluses)

## Butterfly pass

Scene by scene: the canon premise each scene inherits, and what the butterflies have made of it on this page (gate 45, rule 70, M-42; checked in message 60).

- The Awakening Ceremony · canon: every eye on the ceremony belongs to the main line; Changkong's tiger crushes the square · now: "By his third breath he was standing straight under it, and his grin had only grown wider."
- The First Genius of Linshui · canon: Qin Nan walks out of the square alone and no one speaks for him · now: ""Thirty-seven to nothing, young master!""
- Qin Yan's Martial Soul · kept · no canon premise: Qin Yan's own awakening, the first butterfly (D02)
- The Red Flame Blade · canon: Qin Nan leaves a square that turned its back on him to the last man · now: "Only one voice had followed him to the gate."
- Father and Son · kept · no canon premise: the Shou house that night (D02, D04)
- Tea at the Young Master's Gate · kept · no canon premise: Qin Yan's own night (D03)

## Integration

Each scene born from a world that has had Qin Yan in it for sixteen years (rule 75, gate 48, M-52; message 77 pass).

- The Awakening Ceremony · premise: "In the back rows, among the branch-family youths, a tall youth watched the tiger and grinned." · logic: "His eyes swept the crowd and stopped on a plain-looking disciple, full of challenge." · interplay: "Crying won't make it one rank higher." · ripple: "Either way, he meant to climb it."
- The First Genius of Linshui · premise: "Today the whole family had turned its back on him in a single breath. Qin Yan would not be one of them." · logic: "For years he had watched the Tally from the edge of the practice ground, to measure Qin Nan." · interplay: "Thirty-seven to nothing, young master!" · ripple: "Changkong found him at once."
- Qin Yan's Martial Soul · premise: "A branch steward's son was nothing special to him." · logic: "Such a soul could not be left lying where the head's line could pick it up." · interplay: "Now tell everyone here: which of us is the first genius of the Qin family?" · ripple: "The Great Elder's line would want something back for this one."
- The Red Flame Blade · premise: "The rest left his heart a little cold." · logic: "That was why he had not been sad for a moment in the square." · interplay: "Only one voice had followed him to the gate." · ripple: "Now. I'll use this blade as the sacrifice."
- Father and Son · premise: "Until that day, nobody important had ever come through its gate." · logic: "Qin Lu bowed in front of the whole family to tell everyone he means to pick it up." · interplay: "For thirty-seven fights he never once stayed away from me." · ripple: "The family head will see Qin Yan and his father tomorrow morning,"
- Tea at the Young Master's Gate · premise: "Today the whole family turned its back on that boy," · logic: "a man who walks away alone after being shamed does not want to be seen." · interplay: "With Qin Nan's pride, that would hurt him more than the altar had." · ripple: "Qin Yan meant to collect the thirty-eighth bout, whatever soul the young master carried into it."
- echo kept · "a martial soul is decided by" · why: Changkong says it twice as canon does, and Qin Yan throws it back at him on purpose; the echo is the blow
- echo kept · "martial soul is decided by heaven" · why: Qin Yan throws Changkong's own words back at him on purpose; the echo is the blow
- echo kept · "from today i'm your man tell" · why: the same fawning crowd turns the same words from Changkong to Qin Yan, as canon's crowd does; the repeat is the point

## Soul

What True Self Martial Spirit did in this chapter (gate 44, rule 66, M-38; codes: `foundation/QIN_YAN_MASTER_DESIGN.md` 3.7, rebuilt from the canon in message 56).

- shown · awakening · "Behind Qin Yan, among seven separate yellow lights, stood a figure made of yellow light."
- shown · draw · "But the moment the figure stood up behind him, the spiritual energy of heaven and earth began to roll in toward him from all sides"
- shown · A1 · "He lifted his right hand, and the figure behind him lifted its right hand."
- shown · A6 · "At that moment, every elder and disciple in the square felt a pressure, heavier than the white tiger's had been."

## Voice

His own words (message 6, O010): playful, bold, ruthless when angered and pushed, adaptive, extremely loyal. Each line quotes him being it (rule 64, gate 43; `foundation/STYLE_CANON.md` §9). Rewritten in message 50 ("Correct all chapters"); rebuilt on `foundation/CANON_ENGINE.md` in message 67 (M-46, M-47).

- playful · "Heaven hasn't decided mine yet. Wait until I come down from that altar before you count me."
- playful · "Three masters in one morning. Is your face made of the city wall?"
- playful · "Heaven counted to seven. Didn't you say you would wait for me to come down from the altar? I've come down."
- bold · "Thirty-seven to nothing, young master!"
- bold · "I'll take this back to Qin Lu myself tomorrow, and tell him to his face: the Shou house doesn't sell."
- loyal · "For thirty-seven fights he never once stayed away from me."
- loyal · "Let the Great Elder's line mark me. I'll mark them back."
- ruthless · no push · nobody tries to hurt him or his own in this chapter; Qin Lu's bow is answered by sending the pills back
- adaptive · "By his third breath he was standing straight under it"

## Engine

Every scene built on `foundation/CANON_ENGINE.md` (rule 71, gate 46, M-46; rebuilt message 67, M-47). Each quote stands verbatim in its scene.

- The Awakening Ceremony · cause: "Today the martial soul would decide whether the gap between him and the young master was a step or a mountain." · stakes: "A branch disciple drew one Body Tempering Pill a month." · answer: "Whatever martial soul stands up behind me, I'll use it to cut my own road." · inference: "A Yellow fifth rank martial soul appeared in Linshui City only once in three years" · account: "Either way, he meant to climb it."
- The First Genius of Linshui · cause: "Today the whole family had turned its back on him in a single breath." · stakes: "A branch-line disciple, who had not even awakened yet, shouting for the waste of the Qin family while the Great Elder's son stood in glory!" · answer: "He knew what the Great Elder's line did to a branch house that crossed them." · inference: "a crowd could leave in one breath" · account: "I won't be one of the ones who didn't."
- Qin Yan's Martial Soul · cause: "Such a soul could not be left lying where the head's line could pick it up." · stakes: "In all of Linshui such a martial soul appears perhaps once in fifty years." · answer: "Every one of them had heard him say it." · inference: "Heaven had decided." · account: "He counted what the morning had given him."
- The Red Flame Blade · cause: "That was why he had not been sad for a moment in the square." · stakes: "And the higher my own soul's grade, the smaller the chance it wakes." · answer: "Only one voice had followed him to the gate." · inference: "So the grade of a martial soul really does matter…" · account: "Now. I'll use this blade as the sacrifice."
- Father and Son · cause: "Qin Lu bowed in front of the whole family to tell everyone he means to pick it up." · stakes: "Ten was what the Great Elder's own son drew in a whole month." · answer: "He would not now teach his son to turn his back on the one man who had always faced him." · inference: "The boy had understood it anyway, and kept it for three years." · account: "three pills tonight might carry him to the second level of Body Tempering before dawn."
- Tea at the Young Master's Gate · cause: "Somebody in this family should not turn their back." · stakes: "no branch-line disciple went there without a reason" · answer: "With Qin Nan's pride, that would hurt him more than the altar had." · inference: "That debt was not paid by a stone on an altar." · account: "Qin Yan meant to collect the thirty-eighth bout, whatever soul the young master carried into it."

## Retired lines

Spoken lines a rebuild changed, each with its reason (gate 47, rule 73).

- "He'll want that written over his door." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "If I get a hammer," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "my father will cry." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "Happy crying or sad crying?" · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "With my father it's the same face." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "You talk too much when you're nervous," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "I'm not nervous." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "I'm hungry. Different thing. And whatever stands up behind me, I'll cut my own road with it." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "He's praying for the young master to fail," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "Look at him. He's praying so hard his ears are red." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "That counts as a step," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "I'm writing it down." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "you said it yourself a moment ago. A martial soul is decided by heaven, and nothing else counts. Heaven hasn't decided mine yet. Wait until I come down from that altar before you count me. You're busy counting to five anyway." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "Besides, did you see Changkong's face? Worth a beating." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "A brush is better than a hammer," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "You can write things about him." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "Shut up, Yan," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "Brother, you said that to Changkong a short while ago," · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "And before him, for years, to the young master. Three masters in one morning. Your tongue must be tired. Rest it." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "Heaven counted to seven. Didn't you say you would wait for me to come down from the altar? I've come down. Count them again if you like, young master. Slowly. It'll feel like more." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "You said it twice." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "The Great Elder's line is watching the head's house now. A branch-line disciple who shouts for Qin Nan in front of the whole family is easy to mark." · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept
- "And if he throws it at me?" · why: message 77 (M-55, rule 77): a quip in my own manner, not the novel's; rewritten in the novel's idiom (stated thought, a plain reason, the canon's stock phrases), the same beat and the same voice kept

## Footer
### State
- Location: the Qin compound, Linshui City (the altar court; Qin Nan's courtyard; the Shou yard; Qin Nan's gate)
- Time: day 0, the awakening ceremony, morning to late night
- Qin Nan realm: 0 (awakened, no level yet; the hall saw the Red Flame Blade, Yellow first rank; that night he sacrificed it with the Soul Offering Art, woke the God of War Soul and lies unconscious in his courtyard)
- Qin Yan realm: 1 (Body Tempering level one, broken through on the altar the moment his soul awoke; O028, ADAPTATION_TALENT §2.7)
- Qin Yan soul: True Self Martial Spirit, Yellow seventh rank, seven yellow lights read aloud in the altar court; the Scarlet Flame Saber in the figure's hand
- Wounds: none
### Butterflies shown
- B1 Qin Yan calls the Tally aloud as Qin Nan walks out alone -> the court hears one voice that is neither sycophant nor scorner; Qin Nan's step hitches; Changkong marks him by name [D01]
- B2 a Yellow seventh rank martial soul from Qin Yan, a branch-line disciple, after Qin Nan's one -> the court's verdict flips; Changkong is no longer the day's peak; Qin Lu bows to Qin Shou [D02]
- B4 the soul draws heaven-and-earth energy the moment it wakes, and Qin Yan breaks through to Body Tempering level one on the altar -> a Yellow fifth rank who has not broken through stands below a branch-line disciple in grade and realm; the elders' runners come to the Shou yard; the hall has a thing it has never seen [D04]
- B3 Lin Su's tea for "the boy who got my grade" -> a jar on Qin Nan's step on the night of his sacrifice [D03]
### Wires
SPENT: — | ALIVE: W-QN-JOY, W-FORECAST, W-ELDER-LINE, W-FATHER-BOW, W-SEVEN-RAYS, W-TALLY-38, W-TEA-JAR, W-QIN-LU-BOW | RESTED: W-SECT-CLOCK
### Panels
- U1 Qin Yan — home | canon: novel ch.1 / C003, C004, C005, C053
- U2 Qin Yan — home | canon: novel ch.1–2 / C007, C009, C011, C040
- U3 Qin Yan — home | AU: O009, O016, O028 / D02, D04
- U4 Qin Nan — canon: novel ch.2 / C023, C024, C033, C086
- U5 Qin Yan — home | AU: O021 / D02
- U6 Qin Yan — home | AU: O025 / D03
### Discoveries
- S-07 Qin Yan -> cracks (KNOWN PARTLY): the court turns on Qin Nan in a breath and nobody follows him out; "everything" was a crowd
SPECTATOR TEST: PASS
