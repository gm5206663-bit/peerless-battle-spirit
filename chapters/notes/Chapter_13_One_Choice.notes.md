# Chapter 13 — One Choice · workshop notes

**Owns: the workshop record of `chapters/Chapter_13_One_Choice.md`: its card, its canon claims, its looks and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.41–45 (read in full on fun8.us 30600041–30600045, messages 82 and 85; C135, C137); manhua ch.53–55 and ch.57 viewed page by page (C137; `canon/MANHUA_COVERAGE_CH53-57.md`); donghua zbnNw5pRAn8 113:19–125:00 watched densely in messages 75 and 85 (C133, C137)
EVIDENCE: I
WITNESS: W-01
STAGING: O008, O010, O029, O043, O048, O057, O068, O038, O071, O078, O082, O083, O084, O087, O088, O089, O090, O091, O092, O093, D61, D62, D63, D64, D65 (WORKING; BUTTERFLY_REGISTRY); every panel Qin Yan's but U7, Qin Nan's canon panel with Old Shan (STORY_LAWS L1)
OC PRESENT: yes (Qin Yan)
QIN YAN DRIVES: want="What he lacked was a body method, and the window for one was closing." · against="A purple talent, and he spent his one choice on that? Ten days before the tournament?" · choice="Qin Yan closed the book and stood up." · deed="He put his shoulder in front of the young master, and his hands stayed empty."
```

## Canon span and how it was carried

Novel ch.41 (Huang Long leaves; Lin Zixiao laughing in the crowd; Xiao Qingxue's "hypocrite"; the notes of the strong; five days, cultivation too low, she will wait at the door; Qin Nan gone before she finishes; the pagoda palace of eight floors; Old Shan at the door, stronger than the elders; "call me Old Shan"; "only level five and he can look into me"; floor one, ten thousand ultimate martial skills, useless only at Martial King; five shichen of reading, more than a thousand books, no saber; Lin Zixiao with his followers; "without Xiao Qingxue, trash"), ch.42 ("timid as a mouse"; "less than trash"; the fire fist; "no loud noise"; the contest; the stone; Lin Zixiao's thought that his soul raises talent; Qin Nan's stake), ch.43 (the seven colours; cyan, then blue with the flute; "not bad, very good"; ten kowtows; three in the sect reach blue; "beyond heaven there is heaven"; red, the laughter, "is that so?"), ch.44 (purple; "how many years"; Lin Zixiao on his knees; "Get out!"; banned for life, "killed without mercy"; his vow; the crowd's turn and Qin Nan's view of it; the pavilion; the red token; the Blue Sea Crescent Vision; eight yellow lights) and ch.45 (the stone shattered; the Purple Dragon Red Fang Token; floor three for now; "senior brother, I have found"; the black-robed keeper). Carried in canon order, every canon beat in the novel's words where Qin Yan's being there leaves it true (rule 70), changed where his being there makes it false (Butterfly pass). Manhua ch.53–55 and ch.57 match the novel scene for scene; the donghua adds that a new disciple chooses from the bottom floor only (121:28), which moved the golden-body volume to floor one (`GOLDEN_BODY.md` §1, rule 69).

**Time.** Day 29, from the elder's leaving at late morning through the contest at lamp-lighting and Qin Nan's climb that night; day 30 (the choice; Golden Skin lit that night); days 31–33 (Prairie Fire Saber to high grade on the morning of day 33). Six days to the tournament at the close.

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C137 · "Huang Long was the first to leave."
- U1 · fact=C137 · "Hmph. This Lin Zixiao is a hypocrite."
- U1 · fact=C137 · "It holds the cultivation notes left by the sect's strong, through all its ages."
- U1 · fact=C137 · "After five days, you must come out. I'll wait for you outside its door."
- U1 · fact=C137 · "Qin Nan, your cultivation is far too low. You can't sink yourself in martial skills. You must raise your level."
- U1 · fact=O088 · "Your level is high enough for ten days. Don't force the ninth before the tournament. Five days for you too."
- U1 · fact=C137 · "When Xiao Qingxue looked back, the place beside him was empty. Qin Nan was gone."
- U2 · fact=C135 · "It was a pagoda palace, eight storeys high."
- U2 · fact=C137 · "This old man's cultivation was higher than an elder's of the Xuanling Sect!"
- U2 · fact=O088 · "But he could count, and he counted three things."
- U2 · fact=C137 · "Call me Old Shan. Qin Nan, is it? A fine young man. Go on in."
- U2 · fact=C137 · "Interesting. Only Body Tempering level five, and he can look into me. Interesting."
- U2 · fact=O090 · "This youth's levels sat firm, all eight of them, as firm as levels held for a year."
- U3 · fact=C135 · "The first floor of the Technique Hall was a hall of crystal."
- U3 · fact=C137 · "The first floor alone holds at least ten thousand ultimate martial skills."
- U3 · fact=C135 · "Only when a man reached the Martial King realm were they of no more use to him."
- U3 · fact=C137 · "A new disciple had one choice in the Technique Hall, from the first floor."
- U3 · fact=C137 · "He had leafed through more than a thousand, and among them there was not one saber skill."
- U3 · fact=O092 · "But when the saber reversed, the force went back to nothing, and the next sweep began again from the bottom."
- U3 · fact=C137 · "Without Xiao Qingxue, you show what you are. A heap of trash."
- U3 · fact=O088 · "On the plaza I promised you teeth for it. At the tournament I'll take two."
- U3 · fact=C137 · "You were as timid as a mouse."
- U3 · fact=C137 · "A man who can only pull his head in, isn't he even less than trash?"
- U3 · fact=O088 · "A blow taken was not a fight. A blow returned was."
- U4 · fact=C137 · "No loud noise in the Technique Hall!"
- U4 · fact=C137 · "In our Technique Hall there's a Blue Sea Crescent Stone to test it."
- U4 · fact=C137 · "His jade flute soul could kill with its notes, and it could also raise his martial talent."
- U4 · fact=C137 · "Whoever loses never sets foot in the Technique Hall again in this life!"
- U4 · fact=O088 · "Besides, you can only be thrown out of the hall once."
- U4 · fact=C137 · "Red, orange, yellow, green, cyan, blue, purple."
- U4 · fact=C137 · "Born cyan, and a soul to lift it to blue."
- U4 · fact=C137 · "Kneel and knock your head on the floor ten times"
- U4 · fact=C137 · "only three disciples had ever reached blue"
- U5 · fact=C137 · "Beyond heaven there is heaven, and beyond men there are men."
- U5 · fact=C137 · "Red? The lowest talent there was?"
- U5 · fact=C137 · "Is that so?"
- U5 · fact=O088 · "Keep laughing,"
- U5 · fact=C137 · "How many years? How many years since any disciple's martial talent had reached purple?"
- U5 · fact=C137 · "If you dare to come again, you will be killed without mercy!"
- U5 · fact=O088 · "Qin Nan. Steward's son. At the Myriad Phenomena Tournament, I'll make you both regret ever standing against me!"
- U5 · fact=C137 · "When a man showed himself strong, they flattered him."
- U6 · fact=O089 · "It did not stop at green. It went on to cyan, then to blue, and held there."
- U6 · fact=O089 · "Purple light rose out of the Blue Sea Crescent Stone, and for the second time that day the crystal floor turned purple."
- U6 · fact=O089 · "Purple. With your soul, purple."
- U6 · fact=O089 · "His gift for the saber was good with the saber and ordinary with every other weapon."
- U6 · fact=O089 · "But it was purple, and it was true now, not some day."
- U6 · fact=O090 · "A purple lifted by a soul was still purple."
- U6 · fact=C137 · "This isn't a place to talk. Qin Nan, would you like to take a walk with the old man?"
- U6 · fact=O090 · "The first floor is open to new disciples, and your one choice comes from it."
- U7 · fact=C137 · "The old man is poor, so this is all he could build."
- U7 · fact=C137 · "With it you may go in and out of the first and second floors as you please, and choose any martial skill, with no limit of time."
- U7 · fact=C137 · "It's called the Blue Sea Crescent Vision. Nobody has reached it in a hundred years."
- U7 · fact=C137 · "Then, with a crack, the Blue Sea Crescent Stone shattered into pieces!"
- U7 · fact=C137 · "But at your cultivation you can only go to the third floor for now."
- U7 · fact=C137 · "Senior brother, the one you were looking for, I have found."
- U7 · fact=C137 · "You may, you may, you may…"
- U8 · fact=O082 · "Pure Yang Golden Body. Only a body of pure yang may cultivate it. Begin it inside the Body Tempering realm, or never begin it."
- U8 · fact=O082 · "In three hundred years, eleven disciples had taken it down. Nine had stopped inside a month. Two had burned themselves."
- U8 · fact=O087 · "A book without its end had never been graded."
- U8 · fact=O084 · "Every level he had reached had settled at once, and every pill had gone into him whole."
- U8 · fact=O082 · "A method that lacked its end was one he could finish."
- U9 · fact=O090 · "Nobody has taken that down in forty years."
- U9 · fact=O087 · "A purple talent, and he spent his one choice on that? Ten days before the tournament?"
- U9 · fact=O090 · "The last one to take it down was forty years ago. He stopped on the ninth night."
- U9 · fact=O090 · "Qin Yan met all three, the first in three hundred years to do it."
- U9 · fact=O090 · "A man who fought with a bare chest and a blood-red sword knew what a body was worth."
- U9 · fact=O093 · "Your choice stands. You chose that book when you thought it was the only one you'd get."
- U9 · fact=C137 · "I like a high martial talent."
- U10 · fact=O091 · "Toward dawn, black sweat broke out of him all over, foul and sticky."
- U10 · fact=O091 · "The golden energy took half of what his martial soul drew that night."
- U10 · fact=O091 · "With half his drawing going to the refining, level nine would not come before the tournament. Golden Skin would."
- U11 · fact=O093 · "He read every one, and took none of them yet."
- U11 · fact=O092 · "Prairie Fire Saber had reached high grade!"
- U11 · fact=O092 · "The sweep on the way back climbed from where the last had ended."
- U11 · fact=O091 · "Golden Skin was four nights from complete."
- U11 · fact=O100 · "His saber intent, at great success since the road, had gone into every sweep"

## Looks

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source.

- "white jade plaza" · novel ch.37 text (the white jade plaza; C129)
- "with red faces" · reaction
- "eight storeys high" · novel ch.41 text (a pagoda-shaped palace eight floors high; C135, C137); the colour not used (V-050 not_established)
- "sat an old man" · novel ch.41 text (the old man at the door; C137) and manhua ch53 p10 (V-049)
- "His long white eyebrows hung down past his eyes, and a long white beard hung down to his chest" · manhua ch53 p11, p14 (V-049) and donghua 118:54 (C137: bald, a white beard)
- "old man" · novel ch.41 text (Old Shan, "just an ordinary old man"; C137) and novel ch.45 text (the black-robed old man)
- "one small city" · novel ch.1 text (Linshui, a small city)
- "his face was white" · reaction
- "His jade flute soul" · novel ch.39 text (C134) and manhua ch54 p8
- "Old Shan's white eyebrows lifted" · manhua ch54 p10 (V-049)
- "face went from white to dark" · reaction
- "Blue light poured out of it" · manhua ch54 p15 (V-049)
- "a great crescent of clear blue crystal" · manhua ch54 p16 (V-050) and novel ch.42 text (the Blue Sea Crescent Stone)
- "It was as tall as a man, and blue light turned slowly inside it" · manhua ch54 p16 (V-050)
- "Red, orange, yellow, green, cyan, blue, purple" · novel ch.43 text (the seven colours; C137) and manhua ch54 p18
- "Red is the lowest, purple the strongest" · novel ch.43 text (C137) and manhua ch54 p18
- "climbing through red and orange and yellow and green" · novel ch.43 text (Lin Zixiao's light rising to cyan; C137) and manhua ch54 p20
- "Nine yellow lights" · novel ch.39 text (C134)
- "turned blue" · novel ch.43 text and manhua ch54 p24 (V-050)
- "It reached blue" · manhua ch54 p25
- "to lift it to blue" · manhua ch54 p26
- "only three disciples had ever reached blue" · novel ch.43 text and manhua ch55 p3
- "You reach blue" · manhua ch55 p4
- "Can you pass blue and reach purple" · manhua ch55 p5
- "and it's red" · manhua ch55 p9
- "called that hand red" · novel ch.43 text (Qin Nan's light red first; C137) and manhua ch55 p9
- "The red light turned" · manhua ch55 p12
- "It became orange, then yellow, then green" · manhua ch55 p13–14
- "green…" · manhua ch55 p14
- "No, blue" · manhua ch55 p15
- "the whole crystal floor turned purple" · manhua ch55 p17 (V-050) and novel ch.44 text (the crystal hall lit purple)
- "A pillar of purple light" · manhua ch55 p17 (V-050)
- "the red ribbon in his high ponytail streamed back" · V-007 (Qin Nan, manhua arc-1 costume: high ponytail tied with a red ribbon)
- "had reached purple" · manhua ch55 p20
- "the purple left the stone" · novel ch.44 text (the purple light fades from the stone)
- "laughed at his red light" · manhua ch55 p9
- "laughed at red" · manhua ch55 p9
- "tall and broad for sixteen, sun-browned" · V-017 (Qin Yan: tall and broad for sixteen, sun-browned)
- "the figure in his own shape with the Scarlet Flame Saber in its hands" · V-018 (True Self Martial Spirit: his likeness holding the Scarlet Flame Saber)
- "two storeys high" · novel ch.44 text (Old Shan's pavilion, two storeys high; C137)
- "took out a red token" · novel ch.44 text (a red token; C137)
- "Eight yellow lights rose behind him, and he laid his hand on the stone" · novel ch.44 text (the War God Soul's eight yellow lights; C137)
- "It was purple all over, like a cloud of purple air, and a red dragon's head roared on its face" · novel ch.45 text (purple all over like a cloud of purple air, a roaring red dragon head; C137) and manhua ch57 p6 (V-050)
- "black-robed" · novel ch.45 text (the black-robed old man; C137) and manhua ch57 p3 (V-050)
- "golden energy" · foundation/GOLDEN_BODY.md
- "golden body" · foundation/GOLDEN_BODY.md
- "blood-red sword" · novel ch.39 text (the blood-red giant sword; C134)
- "black sweat" · foundation/GOLDEN_BODY.md
- "The light rose through red and orange and yellow" · novel ch.43 text (the light climbing the seven colours; C137; Qin Yan's reading O089)
- "It did not stop at green" · novel ch.43 text (the seven colours; O089)
- "It went on to cyan, then to blue" · novel ch.43 text (the seven colours; O089)
- "needed a Yellow ninth rank soul to reach blue" · novel ch.43 text (Lin Zixiao blue with his soul; C137)
- "The blue deepened, and turned" · novel ch.43 text (blue to purple; O089)
- "Purple light rose out of the Blue Sea Crescent Stone" · novel ch.44 text (the purple light rising from the stone; C137) and manhua ch55 p17 (V-050)
- "had not seen purple in more years" · novel ch.44 text (Old Shan: how many years since purple; C137)
- "With your soul, purple" · novel ch.44 text (purple; O089)
- "The purple went out of the stone" · novel ch.44 text (the purple light fades from the stone)
- "would have lit green" · foundation/NATURAL_TALENTS.md
- "carried the light past green" · foundation/NATURAL_TALENTS.md
- "his hand alone lit blue" · novel ch.43 text (blue; O089)
- "Blue turned to purple" · novel ch.43 text (blue to purple; O089)
- "the young master's purple" · novel ch.44 text (Qin Nan's purple; C137)
- "lit purple from red" · novel ch.43 text (Qin Nan's red to purple by the hand; C137)
- "But it was purple" · novel ch.44 text (purple; O089)
- "A purple lifted by a soul was still purple" · novel ch.44 text (purple; O089, O090)
- "purple talent" · novel ch.44 text (purple martial talent; C137)
- "took a red token out of his sleeve" · novel ch.44 text (Old Shan's red token; C137)

## Butterfly pass

Scene by scene: the canon premise each scene inherits, and what the butterflies have made of it on this page (gate 45, rule 70, M-42).

- A Hypocrite · kept · Huang Long's leaving, Lin Zixiao's crowd, "hypocrite", the notes of the strong and the five days stand in canon words; nothing Qin Yan did makes them false
- A Hypocrite · canon: Xiao Qingxue's warning goes to one youth · now: "Your level is high enough for ten days. Don't force the ninth before the tournament. Five days for you too."
- A Hypocrite · canon: Qin Nan vanishes and she is left alone · now: "He heard 'notes of the strong', senior sister. Nothing you said after that reached him."
- Old Shan · canon: one youth at the door, who sees through the old man · now: "But he could count, and he counted three things."
- Old Shan · canon: Old Shan writes one name · now: "Qin Yan. The level eight of twenty-nine days. The plaza's news gets here before the disciples do."
- Old Shan · canon: Old Shan's interest is for Qin Nan alone · now: "Pills did not leave levels like that."
- Ten Thousand Ultimate Skills · canon: one youth reads and finds no saber · now: "His Prairie Fire Saber had a fault, and these books had shown it to him."
- Ten Thousand Ultimate Skills · canon: Lin Zixiao comes for Qin Nan · now: "And the steward's son as well."
- Ten Thousand Ultimate Skills · canon: Lin Zixiao's fist meets only Old Shan's hand · now: "He put his shoulder in front of the young master, and his hands stayed empty."
- The Blue Sea Crescent Stone · kept · Old Shan's rule, the stone, Lin Zixiao's thought and Qin Nan's stake stand in canon words
- The Blue Sea Crescent Stone · canon: the stake is between two · now: "And the steward's son? Will you put down the same stake?"
- The Blue Sea Crescent Stone · canon: no one answers for a third party · now: "No, senior brother. My bet with you is at the tournament, with sabers. Today is the young master's."
- Purple · canon: the whole floor laughs at red · now: "Qin Yan did not laugh."
- Purple · canon: Lin Zixiao's vow is for Qin Nan · now: "Qin Nan. Steward's son. At the Myriad Phenomena Tournament, I'll make you both regret ever standing against me!"
- No Stake · canon: the stone is put away when Old Shan leads Qin Nan off · now: "The stone's out already. Do you want to try it? No stake."
- No Stake · canon: purple is seen once, from Qin Nan alone · now: "Purple again?"
- No Stake · canon: Old Shan takes one youth away and leaves the floor · now: "This one could wait for the door."
- The Purple Dragon Red Fang Token · kept · the pavilion, the red token, the eighth level, the shattered stone, the Purple Dragon Red Fang Token, "I have found" and the keeper stand in canon words; Qin Yan is on floor one and none of it changes
- The Last Shelf · canon: no one reads floor one to its end · now: "By morning he had reached the last shelves, where the young master had never come."
- The Last Shelf · canon: the floor holds only ultimate martial skills that anyone sees · now: "Every other book on the first floor said ultimate martial skill. This one said nothing at all."
- Forty Years · canon: Old Shan registers choices without remark · now: "Nobody has taken that down in forty years."
- Forty Years · canon: the red token goes to Qin Nan alone · now: "When the line had gone through, Old Shan took a red token out of his sleeve."
- Forty Years · canon: Huang Long's two choices are never shown · now: "He looked at the title of the book, and then at Qin Yan's shoulders, and he did not laugh."
- Golden Skin · canon: no new disciple tempers his body in these days · now: "Toward dawn, black sweat broke out of him all over, foul and sticky."
- Prairie Fire · canon: no new disciple but Qin Nan reads past floor one · now: "The second floor had saber skills."
- Prairie Fire · canon: floor one raises Qin Nan's insight · now: "Prairie Fire Saber had reached high grade!"

## Integration

How each scene is born from a world that has always held Qin Yan, not canon with him pasted in (rule 75, gate 48, M-52). premise: the scene's starting point as this world makes it · logic: a canon character acting on his own logic on that premise · interplay: Qin Yan and a canon character as people who know each other · ripple: what it changes forward.

- A Hypocrite · premise: "A little while ago, in front of the whole plaza, he had tried to push Huang Long onto the two youths beside her" · logic: "Every year she watched geniuses force a level in the last days before the Myriad Phenomena Tournament" · interplay: "I'll say the five days to him again inside." · ripple: "Xiao Qingxue shook her head, but the corner of her mouth moved a little."
- Old Shan · premise: "The new disciples who had shouted on the plaza a short while ago gave him their names in low voices, one by one." · logic: "A level eight in one month, if it could be done at all, was done with mountains of pills, and the levels it left were loose." · interplay: "Old Shan told the young master just now," · ripple: "Two of them, out of one small city,"
- Ten Thousand Ultimate Skills · premise: "And the steward's son as well." · logic: "If the Technique Hall had allowed fighting, he would have killed this trash on the spot." · interplay: "He put his shoulder in front of the young master, and his hands stayed empty." · ripple: "So he would take it on the shoulder, and Lin Zixiao would be the one who had struck first, in the Technique Hall, in front of ten witnesses."
- The Blue Sea Crescent Stone · premise: "He meant to take both of them out of the hall at once." · logic: "A contest of talent was made for him!" · interplay: "Today is the young master's." · ripple: "Somebody in the crowd choked."
- Purple · premise: "Eight years and thirty-seven bouts had taught him the young master's talent for martial skills better than any stone could." · logic: "Furious as he was, he did not have the nerve to defy this mysterious old man." · interplay: "It's still climbing." · ripple: "I'll make you both regret ever standing against me!"
- No Stake · premise: "With no stake, the stone cost him nothing, and it would tell him something true about himself." · logic: "But the other boy had lit purple from red with his bare hand, and had not even released his soul." · interplay: "I didn't hide it, young master. Nobody asked." · ripple: "They had turned once already today. They could turn back as fast."
- The Purple Dragon Red Fang Token · premise: "Even a new disciple had only one choice." · logic: "I like disciples with high martial talent, that's all." · interplay: "Old Shan, may I try once more?" · ripple: "Senior brother, the one you were looking for, I have found."
- The Last Shelf · premise: "He had not chosen yet, so no one had given him lodgings, and he had no wish for any." · logic: "A book without its end had never been graded." · interplay: "For eight years his dawns had gone to stances and his days to the young master's saber and the rent rounds." · ripple: "Qin Yan closed the book and stood up."
- Forty Years · premise: "Old Shan's eyes opened a crack." · logic: "They were geniuses, and they wanted strength they could use in ten days." · interplay: "I've spent eight years being beaten by the young master at dawn." · ripple: "A second floor, and no limit of time."
- Golden Skin · premise: "His soul's flame had always gone out along the saber." · logic: "The method said to turn the fire inward." · interplay: "It burned the whole night, from the soles of his feet to his scalp, and he did not stop." · ripple: "With half his drawing going to the refining, level nine would not come before the tournament. Golden Skin would."
- Prairie Fire · premise: "He thought of the spear on the first floor that turned its force at the end of a thrust." · logic: "Lin Zixiao was barred from the hall for life, and owed two teeth." · interplay: "Qin Nan was on the third floor." · ripple: "Golden Skin was four nights from complete."

## Soul

What True Self Martial Spirit did in this chapter (gate 44, rule 66, M-38; codes: `foundation/QIN_YAN_MASTER_DESIGN.md` 3.7).

- held · "his hands stayed empty" · under the elder's ten-day rule a soul released at Lin Zixiao is a fight begun and expulsion; he takes the blow on the shoulder instead
- shown · A7 · "It laid its free hand on the stone beside his."
- shown · A3 · "It laid its own hand on the stone and gave it the same talent a second time, from a soul of the Yellow eighth rank."
- shown · A2 · "Now he drew it back through his own body."
- shown · draw · "The golden energy took half of what his martial soul drew that night."
- shown · A2 · "His soul's flame rode the edge as it came round."

## Voice

His own words (message 6, O010): playful, bold, ruthless when angered and pushed, adaptive, extremely loyal. Each line quotes him being it (rule 64, gate 43; `foundation/STYLE_CANON.md` §9 as corrected by `foundation/CANON_ENGINE.md` §3: playful is the enemy's own words turned on him, in public).

- playful · "He heard 'notes of the strong', senior sister. Nothing you said after that reached him."
- playful · "Old Shan told the young master just now,"
- playful · "Besides, you can only be thrown out of the hall once."
- playful · "When would I have had time to spend it?"
- bold · "My bet with you is at the tournament, with sabers."
- bold · "It's still climbing."
- playful · "I said it about the young master,"
- loyal · "I didn't hide it, young master. Nobody asked."
- ruthless · push=Lin Zixiao names his father again, after the warning on the plaza ("Does your father keep the accounts for the pills that floated you up to level eight?"), before more than ten disciples · "On the plaza I promised you teeth for it. At the tournament I'll take two."
- loyal · "He put his shoulder in front of the young master, and his hands stayed empty."
- loyal · "Go, young master,"
- adaptive · "A blow taken was not a fight. A blow returned was."
- adaptive · "Five reasons on one side. On the other, four words on a cover."

## Engine

Every scene built on `foundation/CANON_ENGINE.md` (rule 71, gate 46, M-46). Each quote stands verbatim in its scene.

- A Hypocrite · cause: "A man who could change faces that fast meant none of either face." · stakes: "Ten days of hard pushing might bring him the ninth." · answer: "Five days, senior sister," · inference: "It might also bring him the hollow level that Lin Zixiao had accused him of." · account: "Qin Yan was at level eight with a Yellow eighth rank soul."
- Old Shan · cause: "Qin Nan's foot stopped for half a step." · stakes: "The sect had put ten thousand martial skills behind this old man's chair." · answer: "Three things. Qin Yan bowed lower than he had bowed to anyone that day." · inference: "At level eight, a strong man's cultivation was beyond his eyes." · account: "Pills did not leave levels like that."
- Ten Thousand Ultimate Skills · cause: "His father again. Lin Zixiao had put Qin Shou's name in his mouth again, after Qin Yan's warning on the plaza, in front of more than ten disciples." · stakes: "The elder had said that anyone who fought in these ten days would be expelled." · answer: "He put his shoulder in front of the young master, and his hands stayed empty." · inference: "The spear did not lose its force at the turn. Why should his saber?" · account: "He had no answer yet. He knew where to look for it, and that was half of it."
- The Blue Sea Crescent Stone · cause: "He meant to take both of them out of the hall at once." · stakes: "Whoever loses never sets foot in the Technique Hall again in this life!" · answer: "No, senior brother." · inference: "Lin Zixiao wanted this contest badly, and a man did not want a contest that badly unless he knew his own answer." · account: "He had never touched a Blue Sea Crescent Stone, and he could not count what it would say."
- Purple · cause: "Red light rose inside it." · stakes: "This contest goes to Qin Nan," · answer: "Keep laughing," · inference: "A stone that called that hand red had not finished reading it." · account: "At sixteen, before his soul had even awakened, Qin Nan had made a saber skill of his own, and the family had ranked it middle grade."
- No Stake · cause: "The stone's out already. Do you want to try it? No stake." · stakes: "Lin Zixiao needed a Yellow ninth rank soul to reach blue!" · answer: "Thank you, Old Shan." · inference: "Old Shan wanted to see that one first." · account: "That was why his hand alone lit blue."
- The Purple Dragon Red Fang Token · cause: "I like disciples with high martial talent, that's all." · stakes: "Nobody has reached it in a hundred years." · answer: "Old Shan, may I try once more?" · inference: "Qin Nan's talent had gone past what the stone could bear." · account: "He knew his War God Soul could lift his martial talent."
- The Last Shelf · cause: "There was still no saber skill." · stakes: "Second, the book had to be begun inside the realm, and he stood at level eight of ten." · answer: "Qin Yan closed the book and stood up." · inference: "The gap to him was body and realm, not moves." · account: "He had made two martial skills of his own already."
- Forty Years · cause: "Someone in the line read the title over his shoulder." · stakes: "A purple talent, and he spent his one choice on that? Ten days before the tournament?" · answer: "I know it." · inference: "He had judged it by what it asked and what it gave." · account: "In three hundred years, everyone who had taken that book down had failed one of its three conditions, or two."
- Golden Skin · cause: "The method said to turn the fire inward." · stakes: "At level eight, half a night's drawing was half a night's climb." · answer: "It burned the whole night, from the soles of his feet to his scalp, and he did not stop." · inference: "His body had been tempered completely at every level, and still there had been this much left in the flesh." · account: "The gift hidden in his body kept every thread of it."
- Prairie Fire · cause: "The saber reversed, and the force went back to nothing." · stakes: "Six days to the tournament." · answer: "It turned with the edge." · inference: "And Mountain-Bearing Step stood under every sweep, so the force had somewhere to come from." · account: "Many things had done it."

## Retired lines

New chapter, message 85. Nothing retired yet.

## Design notes (why each new thing happens)

- **Canon hand (message 77, rule 77, M-55).** Built line by line against novel ch.41–45 re-read in full: the narrator states each reason, the crowd speaks in short quoted lines, the colours and ranks are named every time, and Old Shan's asides stand in the novel's words.
- **Opening (messages 22–23).** Opens as canon's ch.41 does, on the plaza after the elder: Huang Long, Lin Zixiao's crowd, "hypocrite". Qin Yan enters after Qin Nan's five days.
- **Floor one, not floor two (rule 69).** The donghua says a new disciple chooses from the bottom floor only (121:28), and the novel's red token is a gift because it opens floors one and two. The volume moved to the last case of floor one; `GOLDEN_BODY.md` §1, `TECHNIQUES.md`, `PREWRITE_BOARD.md`, O082 and HISTORY were corrected with it.
- **Xiao Qingxue on her own logic.** She tells Qin Nan to raise his level; the level eight's danger is the other way, a level forced before the tournament. She gives both five days.
- **Old Shan read without Qin Nan's eyes (rule 75).** Qin Nan sees through the old man; Qin Yan counts three signs and bows lower. Old Shan, in turn, notices that the level eight's levels sit firm, which fits his own strength and breaks Lin Zixiao's reading.
- **The fist and the shoulder.** Loyal and adaptive at once: under the ten-day rule a blow taken is no fight. Old Shan stops the fist before it lands, as in canon.
- **The stake declined (rule 71).** He has never touched the stone and cannot count its reading; Lin Zixiao wants the contest too badly not to know his own answer; his one choice is unmade. Bold is not a bad trade. His line puts Lin Zixiao's loss in the crowd's ear before the stone is out.
- **The stone (O089, USER message 86, rule 76).** Purple, true on day 29, not a future sign. Blue by the hand, purple with the soul, so it is his own path and not Qin Nan's red-to-purple by the bare hand (no echo, rule 75). Causes named: the saber gift alone would light green; comprehension, raised three times by the hidden gift, carries the hand to blue; the soul, being himself, gives the same talent a second time. Below Qin Nan, no eighth level, no shattering. Old Shan, a canon character on his own logic, wants to see the bare-hand purple first and leaves this one for the door.
- **The red token (O093).** Old Shan's canon reason (he likes disciples with high martial talent) applies to two purples, so Qin Yan gets one too, on day 30, after he has chosen the golden body believing it his only choice. He takes no floor-two saber skill yet, and says why.
- **Lin Zixiao's vow** names both youths, so the tournament carries two debts.
- **The choice (O082, O087, O090).** The five reasons of `GOLDEN_BODY.md` §1 in his own count; the laughter; Old Shan's "forty years" and the last who stopped on the ninth night; Huang Long does not laugh. The pure-yang condition is stated once, as the volume states it; the only joke about it is his own. Lin Zixiao's misreading waits for the tournament, since he is barred from the hall.
- **Golden Skin and Prairie Fire (O091, O092).** Nothing golden shown. The draw is shared and the number is given. Prairie Fire Saber's high grade comes from what floor one showed him, and every cause is named.
- **Held for Chapter 14.** Qin Nan's floor three (Jiang Liu's notes, Gong Yang, Flying Sky Saber), the keeper's closing, Lin Zixiao and Mo Li at the door, Xiao Qingxue on day 34, and the Qin Nan pure-yang scene (O087), which comes when the two meet after Golden Skin is lit.
- **Not followed.** The pagoda's colour (manhua red, donghua green); the keeper's grey beard (manhua) and silver mask (donghua); the donghua's "Hall of Cultivation" and "Battle of Nature".
- **Length.** About 5,790 words.

## Footer
### State
- Location: the Technique Hall of the Xuanling Sect (floor one) and Qin Yan's lodgings
- Time: day 29 late morning to the morning and night of day 33; six days to the tournament (day 39)
- Qin Nan realm: 5; the contest won (purple), the stone shattered, the Purple Dragon Red Fang Token; on floor three since the night of day 29
- Qin Yan realm: 8 (since the night of day 28, O068; no pills); half of each night's draw to the refining since day 30, so level nine waits past the tournament (O091); Prairie Fire Saber at high grade since the morning of day 33, wholly his (O092); man and saber as one at great success, with saber intent (O100); Mountain-Bearing Step, middle grade, wholly his (O071); his own saber martial skill, middle grade, wholly his (O048); the Pure Yang Golden Body chosen on day 30, Golden Skin lit that night, four nights from complete on day 33 (O082, O091)
- Qin Yan soul: True Self Martial Spirit, Yellow eighth rank since day 13 (O043); released once at the stone (blue by hand to purple, O089); the red token, floors one and two (O093); its flame turned inward each night for the refining
- Wounds: none
### Butterflies shown
- B61 the steward's son (D59) and the ten-day rule (D60) -> Lin Zixiao's second insult; two teeth; the shoulder in front of Qin Nan; the stake declined; the vow names both youths [D62]
- B62 comprehension raised by the hidden gift (O078) and the soul as himself (O008) -> blue by hand, purple with the soul; two purples in one day; Old Shan sees his levels sit firm; the red token at the door [D63]
- B63 the golden-body design (O082, O087) and the bottom-floor rule (C137) -> the ungraded book at the end of floor one; the laughter; "forty years"; Huang Long silent [D64]
- B64 the choice (D64) and floor one's methods -> Golden Skin lit, the draw shared, level nine past the tournament; Prairie Fire Saber at high grade [D65]
### Wires
SPENT: none | ALIVE: W-GOLDEN-BODY, W-SEVEN-RAYS, W-TALLY-38, W-EIGHTH | RESTED: none
### Panels
- U1 Qin Yan — home | AU: D60, D62 / C137, O088
- U2 Qin Yan — home | AU: D62, D63 / C137, O088, O090
- U3 Qin Yan — home | AU: D62, D65 / C135, C137, O088, O092
- U4 Qin Yan — home | AU: D62 / C137, O088
- U5 Qin Yan — home | AU: D62 / C137, O088
- U6 Qin Yan — home | AU: D63 / C137, O089, O090
- U7 Qin Nan — canon | AU: none / C137
- U8 Qin Yan — home | AU: D64 / O082, O084, O087
- U9 Qin Yan — home | AU: D63, D64 / O087, O090, O093
- U10 Qin Yan — home | AU: D65 / O091
- U11 Qin Yan — home | AU: D63, D65, D69 / O091, O092, O093, O100
### Discoveries
- O089 Qin Yan's stone reading, blue and purple: KNOWN by Old Shan, Qin Nan and the new disciples on floor one (not by Lin Zixiao, gone before it)
- O093 the red token: KNOWN by Old Shan and Qin Yan
- O090 his levels sit firm: KNOWN by Old Shan alone
- O082 the Pure Yang Golden Body chosen: KNOWN by Old Shan, the new disciples in the line and Huang Long; its condition: KNOWN by Old Shan and Qin Yan
- O092 Prairie Fire Saber at high grade: KNOWN by Qin Yan alone
- C137 Qin Nan's purple light: KNOWN by the floor; the shattered stone and the Purple Dragon Red Fang Token: KNOWN by Old Shan, Qin Nan and the floor-three keeper, not by Qin Yan
- S-09 and the Talent: kept; the stone reads the talent the gift built, and no one learns of the gift
SPECTATOR TEST: PASS
