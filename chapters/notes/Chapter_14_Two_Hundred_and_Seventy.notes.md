# Chapter 14 — Two Hundred and Seventy · workshop notes

**Owns: the workshop record of `chapters/Chapter_14_Two_Hundred_and_Seventy.md`: its card, its canon claims, its looks and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.46–50 (read in full on fun8.us 30600046–30600050, message 87; C138) and ch.51 in part; manhua ch.58–62 viewed sheet by sheet (C138; `canon/MANHUA_COVERAGE_CH58-62.md`); donghua zbnNw5pRAn8 125:00–140:00 watched densely with subtitles in message 87 (C138; `canon/DONGHUA_COVERAGE_S1.md`)
EVIDENCE: I
WITNESS: W-01
STAGING: O008, O010, O038, O043, O048, O068, O071, O078, O082, O084, O087, O088, O089, O090, O091, O092, O093, O094, O095, O096, O098, D21, D24, D34, D40, D42, D62, D63, D64, D65, D66, D67, D68 (WORKING; BUTTERFLY_REGISTRY); O097 is USER (message 84); panels: U1 and U8 Qin Nan's canon panels, U2 and U6 Mo Li's (STORY_LAWS L1); the rest Qin Yan's
OC PRESENT: yes (Qin Yan)
QIN YAN DRIVES: want="So on the thirty-fourth, Qin Yan would be at this door too." · against="Kneel here, knock your head a hundred times to Lin Zixiao, and I'll forget the plaza." · choice="Qin Yan took the next step down. Then the next." · deed="At the tournament I'll collect all of it from him on the same day."
```

## Canon span and how it was carried

Novel ch.46 (floor three of blood-red ancient wood, the fragrance, ten shelves; Jiang Liu's notes on the Chasing Mystic Sword Technique; Gong Yang, ordinary-faced, a Martial King stronger than Mo Li and Xiao Qingxue; the token; "don't let it show, it's too frightening"; the self-created Flying Sky Saber Technique, one move; "a born martial fanatic?"), ch.47 (Hundred Steps Flying Sky; two days; the keeper's visit; floor three closed ten days for repairs and the keeper's real reason; the fourth day, the War God Soul, the heart's eye, saber intent from the heart; man and saber as one at perfection; "call me brother Yang"), ch.48 (Lin Zixiao and Mo Li at the door; kneel and knock your head a hundred times; "what a big mouth"; "who are you"; "this is senior brother Gong Yang"; "garbage"; "Qin Nan is my brother… the Life-and-Death Hall"; Gong Yang's hesitation; Xiao Qingxue: top ten, Yellow tenth rank; five days, level six; Mo Li's room: unite the geniuses, two hundred and seventy of three hundred), ch.49 (the courtyard of three li and two hundred rooms, arrays, four Martial Kings; number nineteen; fifty Innate Pills; the War God's Eyes; two days unconscious), ch.50 (three days to the peak of level five; the last day; Xiao Qingxue and Xiao Leng; the Earth Escape Bead; Xiao Leng's contempt; Xiao's warning; "as senior sister commands"). Ch.51 (the plaza) is held for Chapter 15.

**Time.** Day 29 night (Qin Nan on floor three) through day 33 (perfection on the fourth day); the news on day 31; the door on the evenings of days 31–33; day 34 morning (Gong Yang at the door, Xiao Qingxue, the courtyard); days 34–37 (the Innate Pills, Golden Skin complete on the night of day 37); day 38 (Xiao Leng, the bead; Golden Bones lit that night). The tournament at dawn on day 39.

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C138 · "The whole floor was built of an ancient wood as red as fresh blood."
- U1 · fact=C138 · "Ten huge bookshelves stood across the floor, and every shelf was full of old books."
- U1 · fact=C138 · "Inner disciple Jiang Liu of the Xuanling Sect, on cultivating the ultimate martial skill Chasing Mystic Sword Technique."
- U1 · fact=C138 · "This youth was at the Martial King realm, and stronger than Mo Li, stronger even than Xiao Qingxue, by a long way."
- U1 · fact=C138 · "I am Gong Yang, an inner disciple. How should I address you?"
- U1 · fact=C138 · "Don't let it show so easily. It's too frightening."
- U1 · fact=C138 · "Self-created Flying Sky Saber Technique. One move. Learn it, and kill above your level."
- U1 · fact=C138 · "A born martial fanatic?"
- U1 · fact=C138 · "The saber left the hand and took a head anywhere within a hundred steps."
- U1 · fact=C138 · "The third floor of the Technique Hall was closed for repairs, and would not open for ten days."
- U1 · fact=C138 · "On the fourth day, the War God Soul rose behind Qin Nan by itself."
- U1 · fact=C138 · "Man and saber as one, at perfection!"
- U1 · fact=C138 · "Call me brother Yang."
- U2 · fact=O094 · "On the twenty-ninth, on the Blue Sea Crescent Stone, two new disciples lit purple! Two in one day!"
- U2 · fact=O089 · "The steward's son had lit blue with his bare hand."
- U2 · fact=O090 · "No grade, no moves, no end. Isn't that a waste?"
- U2 · fact=O094 · "The Technique Hall has one door,"
- U3 · fact=O094 · "Kneel here, knock your head a hundred times to Lin Zixiao, and I'll forget the plaza."
- U3 · fact=O094 · "So Mo Li pressed as hard as a man could press without striking"
- U3 · fact=O094 · "Nine steps. He walked down all nine and stood on the paving in front of Mo Li"
- U3 · fact=O094 · "My business today is with the other one."
- U3 · fact=O093 · "Floor three was closed, and his red token did not open it."
- U4 · fact=C138 · "Qin Nan, you finally dare to come out! I'll give you one chance. Kneel down this instant and knock your head a hundred times."
- U4 · fact=C138 · "What a big mouth. You open it and tell people to kneel. Do you really think you're somebody?"
- U4 · fact=C138 · "Lin Zixiao, shut your mouth!"
- U4 · fact=C138 · "What I said was aimed at this garbage beside you, not at you."
- U4 · fact=C138 · "Qin Nan is my brother."
- U4 · fact=C138 · "and we'll meet in the Life-and-Death Hall!"
- U4 · fact=O095 · "He came into the sect owing me two teeth. Now he owes for your word as well."
- U4 · fact=O095 · "The other purple,"
- U4 · fact=C138 · "as if he were weighing whether to warn Qin Nan of something about Xiao Qingxue"
- U5 · fact=C138 · "Gong Yang is one of the top ten among the inner disciples. His martial soul is a Yellow tenth rank."
- U5 · fact=O095 · "Because it's a body method, and I lacked one,"
- U5 · fact=C138 · "Level six, if it can be done."
- U6 · fact=C138 · "But if three hundred take part in the tournament, at least two hundred and seventy of them will agree to our terms."
- U6 · fact=O096 · "For Qin Nan, the price is one thing. For Qin Yan, three times that."
- U6 · fact=O096 · "Nobody is to fight him alone."
- U7 · fact=C138 · "Xiao Qingxue led them to a courtyard about three li around, divided into more than two hundred rooms"
- U7 · fact=O097 · "Qin Nan, you're number nineteen. Qin Yan, twenty."
- U7 · fact=O087 · "Good. Then thirty-eight will hurt more."
- U7 · fact=O087 · "Pure yang. No woman, and nothing by my own hand, until it's complete. Break it, and the method stops."
- U7 · fact=O087 · "Until it's complete, young master. Not for life,"
- U8 · fact=C138 · "In number nineteen, Qin Nan took out the fifty Innate Pills he had won from Bai Heng."
- U8 · fact=C138 · "War God's Eyes. They see heaven and examine earth."
- U8 · fact=C138 · "Qin Nan fainted, and lay that way for two days."
- U9 · fact=O097 · "Four nights of Golden Skin in him were four nights in it."
- U9 · fact=O091 · "Half of every draw went to it."
- U9 · fact=O097 · "On the night of the thirty-seventh day, the burning reached the last of the soles and stopped."
- U9 · fact=O097 · "A white line rose on the skin, and faded. There was no blood."
- U9 · fact=O097 · "Level eight still."
- U10 · fact=C138 · "An Earth Escape Bead. Crush it, and it carries you a li away in an instant."
- U10 · fact=C138 · "Your level is five. Your martial soul is a Yellow eighth rank. Apart from a talent for martial skills, where are you Lin Zixiao's equal?"
- U10 · fact=O098 · "You lit purple on the stone, and then you threw it away on a dead book."
- U10 · fact=C138 · "A wise man knows the times."
- U10 · fact=C138 · "As senior sister commands,"
- U11 · fact=O098 · "On the night of the thirty-eighth day, in number twenty, Qin Yan lit Golden Bones."
- U11 · fact=O100 · "Prairie Fire Saber at high grade, man and saber as one at great success"

## Looks

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source.

- "an ancient wood as red as fresh blood" · novel ch.46 text (blood-red ancient wood; C138) and manhua ch58 p2–4
- "Ten huge bookshelves" · novel ch.46 text (ten huge bookshelves; C138)
- "full of old books" · novel ch.46 text (C138) and manhua ch58 p2–4
- "a youth with long brown hair, tied up on top of his head with a gold ornament" · V-051 (Gong Yang: brown hair tied up with a gold crown piece, manhua; long brown hair with a crown ornament, donghua)
- "the black-robed old man" · novel ch.45 text (the black-robed old man; C137) and manhua ch58 p9 (V-053)
- "A saber could be smooth" · novel ch.47 text (the saber's smoothness in Gong Yang's notes; C138)
- "two new disciples lit purple" · novel ch.44 text (purple; C137, O089)
- "Nobody's lit purple in years" · novel ch.44 text (how many years since purple; C137)
- "Purple?" · novel ch.44 text (purple; O089)
- "same small city" · novel ch.1 text (Linshui, a small city)
- "The stone said purple with his soul" · novel ch.44 text (purple; O089)
- "his Yellow ninth rank soul had carried it to blue" · novel ch.43 text (Lin Zixiao cyan then blue with his soul; C137)
- "had lit blue with his bare hand" · novel ch.43 text (blue; O089)
- "on the Blue Sea Crescent Stone" · novel ch.42 text (the Blue Sea Crescent Stone; C137)
- "the white jade plaza" · novel ch.37 text (the white jade plaza; C129)
- "had lit purple" · novel ch.44 text (purple; O089)
- "the old keeper" · novel ch.41 text (Old Shan, "just an ordinary old man"; C137)
- "One was thin and in black, with long dark red hair" · novel ch.38 text (Mo Li thin and black-clad; C129) and manhua ch50 p2–3 (C132: dark red hair)
- "long silver-white hair with a braid at one side" · manhua ch51 p3 (V-048) and donghua 109:22 (V-047)
- "a jade flute in his hand" · novel ch.39 text (the jade flute soul; C134) and manhua ch54 p8
- "Mo Li's yellow eyes" · manhua ch50 p2–3 (C132)
- "his red token" · novel ch.44 text (Old Shan's red token; C137, O093)
- "the red ribbon in his high ponytail" · V-007 (Qin Nan, manhua arc-1 costume: high ponytail tied with a red ribbon)
- "What a big mouth" · novel ch.48 text (Gong Yang's words; C138), not a look
- "tall and broad for sixteen, sun-browned" · V-017 (Qin Yan: tall and broad for sixteen, sun-browned)
- "The other purple" · novel ch.44 text (purple; O089)
- "the Purple Dragon Red Fang Token" · novel ch.45 text (C137)
- "a Yellow tenth rank" · novel ch.48 text (Gong Yang's Yellow tenth rank; C138), a canon grade, not a look
- "lit purple on the Blue Sea Crescent Stone" · novel ch.44 text (purple; O089)
- "Purple, and a level eight" · novel ch.44 text (purple; O089)
- "his eyes were red" · reaction
- "a Yellow ninth rank" · novel ch.39 text (C134), a canon grade, not a look
- "the reward is big enough" · novel ch.48 text (Mo Li's rewards; C138), not a look
- "I won't make big promises" · novel ch.48 text (Mo Li's words; C138), not a look
- "face was white and red by turns" · reaction
- "a Yellow eighth rank alone" · novel ch.9 text (Qin Nan's Yellow eighth rank; C124), a canon grade
- "An ancient voice" · novel ch.49 text (the ancient voice of the War God's Eyes; C138)
- "Golden Skin" · foundation/GOLDEN_BODY.md
- "Golden Bones" · foundation/GOLDEN_BODY.md
- "golden energy" · foundation/GOLDEN_BODY.md
- "Eight yellow lights rose behind him" · V-018 (True Self Martial Spirit: eight yellow lights, his likeness holding the Scarlet Flame Saber)
- "the figure in his own shape stood up inside them, the Scarlet Flame Saber in its hands" · V-018 (True Self Martial Spirit: his likeness holding the Scarlet Flame Saber)
- "laid its hand on the Blue Sea Crescent Stone" · novel ch.42 text (the stone; O089)
- "The black sweat" · foundation/GOLDEN_BODY.md
- "a Yellow eighth rank's draw" · foundation/MARTIAL_SOUL.md
- "held Old Notch" · foundation/TECHNIQUES.md
- "He drew Old Notch" · foundation/TECHNIQUES.md
- "A white line rose on the skin, and faded" · foundation/GOLDEN_BODY.md
- "a youth in black, with a cold air about him" · novel ch.50 text (Xiao Leng in black, cold; C138) and V-052
- "Your martial soul is a Yellow eighth rank" · novel ch.50 text (Xiao Leng's words; C138), a canon grade
- "Level eight with a Yellow eighth rank" · novel ch.50 text (Xiao Leng's measure; O098), a canon grade
- "You lit purple on the stone" · novel ch.44 text (purple; O089)
- "proud since he was small" · novel ch.50 text (Xiao Qingxue on her brother; C138), not a look
- "her face went a little red" · reaction
- "a Yellow eighth rank soul" · foundation/MARTIAL_SOUL.md

## Butterfly pass

Scene by scene: the canon premise each scene inherits, and what the butterflies have made of it on this page (gate 45, rule 70, M-42).

- The Third Floor · kept · floor three, Jiang Liu's notes, Gong Yang, the token, Flying Sky, "born martial fanatic", the ten-day closing, perfection and "brother Yang" stand in canon words; Qin Yan's red token stops at floor two, so nothing he did reaches this floor
- Two Purples · canon: the sect's news is Qin Nan's alone · now: "Two in one day!"
- Two Purples · canon: Lin Zixiao hates one youth · now: "The steward's son had lit blue with his bare hand."
- Two Purples · canon: Mo Li waits for Qin Nan · now: "Whoever goes in comes out of it."
- The Door · canon: no one comes out of the hall before Qin Nan · now: "That evening, when Qin Yan came down the steps of the Technique Hall, two men were standing at the bottom of them."
- The Door · canon: Mo Li's demand is for Qin Nan · now: "Kneel here, knock your head a hundred times to Lin Zixiao, and I'll forget the plaza."
- The Door · canon: no one stands in Mo Li's pressure · now: "Nine steps. He walked down all nine and stood on the paving in front of Mo Li"
- Brother Yang · kept · Mo Li's demand, Gong Yang's "big mouth", Lin Zixiao's "who are you", "garbage", the Life-and-Death Hall and Gong Yang's hesitation stand in canon words
- Brother Yang · canon: Qin Nan meets Mo Li alone at the door · now: "Qin Yan stood up from the bottom step. He had been sitting there since dawn."
- Brother Yang · canon: Mo Li leaves with no word after him · now: "At the tournament I'll collect all of it from him on the same day."
- Brother Yang · canon: Gong Yang meets one new disciple · now: "The other purple,"
- Five Days · kept · Xiao Qingxue's "top ten", the Yellow tenth rank and "level six" stand in canon words
- Five Days · canon: Xiao Qingxue has one youth to push · now: "And you. The whole sect is saying a level eight lit purple"
- Two Hundred and Seventy · canon: two hundred and seventy against one · now: "Against two men,"
- Two Hundred and Seventy · canon: one price · now: "For Qin Yan, three times that."
- Room Twenty · canon: Qin Nan alone, number nineteen · now: "Qin Nan, you're number nineteen. Qin Yan, twenty."
- Room Twenty · canon: no one in the courtyard has a body method · now: "Then thirty-eight will hurt more."
- Fifty Innate Pills · kept · the fifty pills, the eye sockets, the ancient voice and the two days stand in canon words
- Golden Skin · canon: no new disciple tempers his body in these days · now: "Golden Skin was complete."
- Xiao Leng · kept · the bead, "unless you don't count me as a friend", Xiao Leng's contempt for Qin Nan, "a wise man knows the times", the blush and "as senior sister commands" stand in canon words
- Xiao Leng · canon: Xiao Leng's contempt is for one youth · now: "You lit purple on the stone, and then you threw it away on a dead book."
- Golden Bones · canon: the night before the tournament holds only Qin Nan · now: "On the night of the thirty-eighth day, in number twenty, Qin Yan lit Golden Bones."

## Integration

How each scene is born from a world that has always held Qin Yan, not canon with him pasted in (rule 75, gate 48, M-52). premise: the scene's starting point as this world makes it · logic: a canon character acting on his own logic on that premise · interplay: Qin Yan and a canon character as people who know each other · ripple: what it changes forward.

- The Third Floor · premise: "Then his eyes fell on the token at Qin Nan's waist, and his face changed completely." · logic: "The keeper simply did not want anyone disturbing the youth who carried a Supreme Elder's token." · interplay: "Junior brother Qin Nan." · ripple: "The third floor of the Technique Hall was closed for repairs, and would not open for ten days."
- Two Purples · premise: "On the thirty-first day, two pieces of news went round the Xuanling Sect together." · logic: "Mo Li was a careful man, and he counted." · interplay: "With his soul," · ripple: "The Technique Hall has one door,"
- The Door · premise: "That evening, when Qin Yan came down the steps of the Technique Hall, two men were standing at the bottom of them." · logic: "So Mo Li pressed as hard as a man could press without striking" · interplay: "Some people do that in a Technique Hall, senior brother." · ripple: "So on the thirty-fourth, Qin Yan would be at this door too."
- Brother Yang · premise: "Qin Yan stood up from the bottom step. He had been sitting there since dawn." · logic: "He meant it as a hint: this has nothing to do with you, so stay out of it." · interplay: "He wasn't hiding from you, senior brother," · ripple: "Gong Yang turned and looked at Qin Yan properly for the first time."
- Five Days · premise: "The whole sect is saying a level eight lit purple on the Blue Sea Crescent Stone" · logic: "But in Linshui she had judged his soul with her own eyes, and he had not yet once been wrong about himself." · interplay: "You told me on the twenty-ninth not to force the ninth level before the tournament." · ripple: "Both of you, come with me."
- Two Hundred and Seventy · premise: "And the steward's son…" · logic: "A man who walked through Martial King pressure was not killed by one genius at level seven, or two." · interplay: "A man who says on a Martial King's back that he'll collect a debt has counted something we haven't." · ripple: "With a net like that, what hope did either of them have?"
- Room Twenty · premise: "Qin Nan, you're number nineteen. Qin Yan, twenty." · logic: "For eight years, at dawn in the Qin yard, Qin Yan had won every exchange of words between them and lost every exchange of sabers." · interplay: "and you'll still be explaining number two to senior sister" · ripple: "Qin Yan went into number twenty and closed the door."
- Fifty Innate Pills · premise: "In number nineteen, Qin Nan took out the fifty Innate Pills he had won from Bai Heng." · logic: "Forty Innate Pills. Four thousand Body Tempering Pills. And nothing?" · interplay: "One Innate Pill was worth at least a hundred Body Tempering Pills." · ripple: "Qin Nan fainted, and lay that way for two days."
- Golden Skin · premise: "In number twenty, where no aura could get out, Qin Yan released his martial soul." · logic: "The palms had held Old Notch every dawn for eight years" · interplay: "Four nights of Golden Skin in him were four nights in it." · ripple: "Level nine was more than half a level off, and the tournament was a day and a night away."
- Xiao Leng · premise: "The young master had found something in number nineteen." · logic: "A tournament isn't won on talent or on books. It's won on cultivation." · interplay: "You're judging a book you haven't read, brother Xiao," · ripple: "Qin Yan bowed to her once, and followed him."
- Golden Bones · premise: "The method went from skin and flesh to sinew and bone, in the order the book gave." · logic: "That would take days, and there were none left." · interplay: "Lin Zixiao would be on that ground, and whoever Mo Li could buy" · ripple: "let the fire burn in his bones, and did not stop until dawn."

## Soul

What True Self Martial Spirit did in this chapter (gate 44, rule 66, M-38; codes: `foundation/QIN_YAN_MASTER_DESIGN.md` 3.7).

- shown · A4 · "And his martial soul was himself. It did not stand behind him to be crushed. It stood in him."
- held · "Warning the young master was out of his reach." · under the ten-day rule a soul released at the door is a fight begun; it stays in him
- shown · A3 · "The method worked on the soul as it worked on him, because the soul was himself."
- shown · A1 · "Four nights of Golden Skin in him were four nights in it."
- shown · A2 · "He turned its flame inward, and began."
- shown · draw · "Half of every draw went to it."
- shown · A6 · "When he pressed it with his own will, as Mo Li had pressed him on the steps, it gave less than before."

## Voice

His own words (message 6, O010): playful, bold, ruthless when angered and pushed, adaptive, extremely loyal. Each line quotes him being it (rule 64, gate 43; `foundation/STYLE_CANON.md` §9 as corrected by `foundation/CANON_ENGINE.md` §3: playful is the enemy's own words turned on him, in public).

- playful · "You're not allowed in the hall. You know that, so I didn't expect you at its door."
- playful · "Some people do that in a Technique Hall, senior brother."
- playful · "On the thirty-third he asked whether senior brother Mo had thought of bringing a stool."
- playful · "and you'll still be explaining number two to senior sister"
- bold · "Senior brother, I don't kneel,"
- bold · "Then you'll be waiting a while,"
- bold · "You're judging a book you haven't read, brother Xiao,"
- ruthless · push=Mo Li calls the young master garbage twice in front of him, after pressing him three evenings to kneel to Lin Zixiao · "He came into the sect owing me two teeth. Now he owes for your word as well. At the tournament I'll collect all of it from him on the same day."
- loyal · "So on the thirty-fourth, Qin Yan would be at this door too."
- loyal · "He wasn't hiding from you, senior brother,"
- loyal · "You called the young master garbage twice, in front of me. I counted."
- adaptive · "Mountain-Bearing Step had been made for this."
- adaptive · "The keeper had closed the floor for ten days in the same days the young master was up there"
- adaptive · "He had counted four nights, on the thirty-third. It took five."

## Engine

Every scene built on `foundation/CANON_ENGINE.md` (rule 71, gate 46, M-46). Each quote stands verbatim in its scene.

- The Third Floor · cause: "Then his eyes fell on the token at Qin Nan's waist" · stakes: "Learn it, and kill above your level." · answer: "He sat down cross-legged on the spot and opened it." · inference: "Flying Sky was not the body's strength gathered to a point." · account: "Only saber intent that came from his own heart was truly his."
- Two Purples · cause: "two new disciples lit purple!" · stakes: "That was a slap on Lin Zixiao's face" · answer: "The Technique Hall has one door," · inference: "A man the old keeper had looked at was not killed at the old keeper's door." · account: "The steward's son had lit blue with his bare hand."
- The Door · cause: "Kneel here, knock your head a hundred times to Lin Zixiao" · stakes: "The elder had said that anyone who fought in these ten days would be expelled." · answer: "Qin Yan took the next step down. Then the next." · inference: "so the keeper did not want him disturbed" · account: "Every level of his Body Tempering had settled completely, so there was nothing loose in him for the pressure to find."
- Brother Yang · cause: "What I said was aimed at this garbage beside you, not at you." · stakes: "and we'll meet in the Life-and-Death Hall!" · answer: "At the tournament I'll collect all of it from him on the same day." · inference: "You're a Martial King, and out of my reach. Lin Zixiao isn't." · account: "He came into the sect owing me two teeth."
- Five Days · cause: "A book with no grade. Is it true?" · stakes: "There are five days left before the Myriad Phenomena Tournament." · answer: "Because it's a body method, and I lacked one," · inference: "he had not yet once been wrong about himself" · account: "I spent the nights on my body instead."
- Two Hundred and Seventy · cause: "The tournament scatters every disciple at random." · stakes: "at least two hundred and seventy of them will agree to our terms" · answer: "Against two men," · inference: "The level eight was another matter." · account: "For Qin Yan, three times that."
- Room Twenty · cause: "A body method." · stakes: "Break it, and the method stops." · answer: "Until it's complete, young master. Not for life," · inference: "Nine men in three hundred years had stopped inside a month, and that condition was one of the reasons." · account: "He had read the condition at the end of floor one, and counted it before he took the book down."
- Fifty Innate Pills · cause: "He swallowed one, and his War God Soul drew all of its force in." · stakes: "Four thousand Body Tempering Pills." · answer: "He swallowed the last ten." · inference: "And nothing?" · account: "War God's Eyes."
- Golden Skin · cause: "The palms had held Old Notch every dawn for eight years" · stakes: "But the ninth level needed more than five days of half." · answer: "He drew Old Notch, laid its edge on his left forearm" · inference: "Before the thirtieth it would have opened him to the bone!" · account: "Many things had done it."
- Xiao Leng · cause: "Which new disciple doesn't know the name Qin Nan?" · stakes: "Level eight with a Yellow eighth rank. Lin Zixiao is level eight with a ninth." · answer: "If the tournament puts Lin Zixiao in front of me, watch." · inference: "A level five on a tournament ground full of level sevens needed a way out more than anyone." · account: "He had no use for one."
- Golden Bones · cause: "The golden energy went deeper this time." · stakes: "The tournament began at dawn." · answer: "did not stop until dawn" · inference: "One night would not make the bones anything yet." · account: "He would walk onto it at level eight, with a Yellow eighth rank soul, Prairie Fire Saber at high grade"

## Retired lines

New chapter, message 87. Nothing retired yet.

## Design notes (why each new thing happens)

- **Canon hand (message 77, rule 77, M-55).** Built against novel ch.46–50 read in full: short plain sentences, the narrator states reasons, the crowd speaks in quoted lines, ranks and numbers named every time.
- **Opening (messages 22–23).** Opens as canon's ch.46 does, on Qin Nan stepping onto floor three. Qin Yan cannot enter (his red token opens floors one and two only, O093), so the canon panel stays canon.
- **The news (rule 75).** Two purples in one day is news the sect would carry; Lin Zixiao left before Qin Yan's stone (Ch13), so he learns it second-hand. The Linshui stories (D34, D42) reach the sect with a traveller, which pays the old storms with the sect's eyes.
- **The door (O094).** Mo Li's canon wait at the one door catches Qin Yan first, because he reads on floors one and two every day. Mo Li presses short of a blow because the ten-day rule makes a broken bone a fight, and because Old Shan has looked at both youths. Qin Yan walks through it for named reasons: Mountain-Bearing Step, settled levels, the soul as himself; Qin Hong's spear (D21, D24) is the measure of worse.
- **Day 34 (O095).** He works out the day from the keeper's closing and Xiao's five days. Gong Yang's rescue is canon and unchanged; Qin Yan's ruthless line goes to the one man he can reach, at the tournament, for Mo Li's word.
- **Mo Li's plan (O096).** The canon net is priced for two; the level eight is to be held and swarmed, not duelled. This is Mo Li on his own logic after the door.
- **Room twenty and the tease (O087, O097).** Message 84 approved the scene; the condition is said plainly once, and the only joke is between the two of them.
- **Golden Skin complete (O097).** The book's parts and the GOLDEN_BODY §4 date: night 37. He had counted four nights on day 33; five were needed because the palms and soles were thickened by eight years of Old Notch and Mountain-Bearing Step. Nothing golden shown; a white line under an iron saber.
- **Xiao Leng (O098).** His canon contempt for Qin Nan stands; a second for Qin Yan uses the sect's news. The bead stays Qin Nan's.
- **Held for Chapter 15.** The plaza (novel ch.51–52), the rules, Lin Zixiao's call, the elder's ruling, the island.
- **Length.** About 5,800 words.

## Footer
### State
- Location: the Technique Hall's door and the new disciples' courtyard of the Xuanling Sect (number twenty)
- Time: day 29 night to the dawn of day 39; the tournament begins at dawn
- Qin Nan realm: 5, peak (fifty Innate Pills); the War God's Eyes since day 34; Flying Sky Saber Technique learned; man and saber as one at perfection; the Earth Escape Bead
- Qin Yan realm: 8 (since the night of day 28, O068; no pills); half of each night's draw to the refining, so level nine waits past the tournament; Golden Skin complete on the night of day 37 (O097); Golden Bones lit on the night of day 38 (O098); Prairie Fire Saber at high grade, wholly his (O092); man and saber as one at great success, with saber intent (O100); Mountain-Bearing Step, middle grade, wholly his (O071); his own saber martial skill, middle grade, wholly his (O048)
- Qin Yan soul: True Self Martial Spirit, Yellow eighth rank since day 13 (O043); its outline firmer with Golden Skin (O097); the red token, floors one and two (O093)
- Wounds: none
### Butterflies shown
- B65 two purples in one day (D63) and the red token's floors (O093) -> Mo Li and Lin Zixiao at the door for Qin Yan; the pressure walked through; the wait on day 34 [D66]
- B66 the door (D66) and Lin Zixiao's two teeth (D62) -> Mo Li's "garbage" put on Lin Zixiao's debt; Gong Yang meets the other purple [D66]
- B67 a level eight who walked through Martial King pressure (D66) -> two hundred and seventy priced for two; nobody alone [D67]
- B68 the golden-body choice (D64, D65) -> room twenty, the tease, Golden Skin complete, Golden Bones lit; Xiao Leng's second contempt [D67, D68]
- B69 the Linshui storms carried as sect news (D34, D42) and Qin Hong's spear remembered (D21, D24) -> the old storms echoed [D34, D42, D21, D24]
### Wires
SPENT: none | ALIVE: W-GOLDEN-BODY, W-SEVEN-RAYS, W-TALLY-38, W-EIGHTH | RESTED: none
### Panels
- U1 Qin Nan — canon | AU: none / C138
- U2 Mo Li — home | AU: D66, D34, D42 / C138, O089, O094
- U3 Qin Yan — home | AU: D66, D21, D24 / O094, O093
- U4 Qin Yan — home | AU: D66 / C138, O095
- U5 Qin Yan — home | AU: D66, D40 / C138, O095
- U6 Mo Li — home | AU: D67 / C138, O096
- U7 Qin Yan — home | AU: D68 / C138, O087, O097
- U8 Qin Nan — canon | AU: none / C138
- U9 Qin Yan — home | AU: D68 / O091, O097
- U10 Qin Yan — home | AU: D67 / C138, O098
- U11 Qin Yan — home | AU: D68, D69 / O098, O100
### Discoveries
- O089 Qin Yan's purple: KNOWN by the whole sect as news; Lin Zixiao and Mo Li learn it second-hand on day 31
- O094 the nine steps through Mo Li's pressure: KNOWN by Mo Li, Lin Zixiao and a dozen disciples at the door
- O095 the debt put on Lin Zixiao: KNOWN by Mo Li, Lin Zixiao, Gong Yang, Qin Nan and the disciples on the steps
- O096 Mo Li's price on two: KNOWN by Mo Li and Lin Zixiao (and the geniuses he recruits); not by Qin Yan
- O097 Golden Skin complete: KNOWN by Qin Yan alone; the pure-yang condition: KNOWN by Qin Yan, Old Shan and now Qin Nan
- C138 the War God's Eyes: KNOWN by Qin Nan alone; Qin Yan sees only that the young master found something
- S-09 and the Talent: kept; no one learns of the gift
SPECTATOR TEST: PASS
