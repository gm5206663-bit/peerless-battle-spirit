# Chapter 11 — The Life-and-Death Hall · workshop notes

**Owns: the workshop record of `chapters/Chapter_11_The_Life_and_Death_Hall.md`: its card, its canon claims, its looks and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.37–38 (read in full on fun8.us 30600037–30600038, message 70, re-read message 74; C129) and ch.39 for what follows (30600039, message 75); manhua ch.49–50 viewed as contact sheets (C132; `canon/MANHUA_COVERAGE_CH49-50.md`); donghua zbnNw5pRAn8 104:30–116:30 watched densely, every burned-in subtitle read (C133; `canon/DONGHUA_COVERAGE_S1.md`, message 75)
EVIDENCE: I
WITNESS: W-01
STAGING: O043, O048, O058, O068, O071, O072, O073, O074, O075, O076, O077, D52, D53, D54, D55, D56 (WORKING; BUTTERFLY_REGISTRY); every panel Qin Yan's, with Qin Nan's canon beats carried through his eyes (STORY_LAWS L1)
OC PRESENT: yes (Qin Yan)
QIN YAN DRIVES: want="Which hand is between him and me, at the thirty-eighth bout." · against="And his martial soul is one rank higher." · choice="Qin Yan met the yellow eyes and gave him nothing." · deed="You're the man Beauty Xiao calls a lingering ghost."
```

## Canon span and how it was carried

Novel ch.37 (the sect on Tianfeng Mountain; the arch, the stone path, the vermilion palace; outer, inner and true disciples; the six halls; the Life-and-Death Hall; the ten rules; the white jade plaza over an array; several hundred new disciples at Body Tempering four to ten; Bai Heng leaves; Xiao Qingxue's "start no quarrels"; the gossip; forty-three dangerous; the heckle) and ch.38 (Mo Li; "never seen a man so shameless"; "do you know who I am" and the outer-disciple trick; the threat; Xiao Qingxue's Martial King pressure; the genius who will greet them; the black mist; the Third Elder's son; "the Life-and-Death Hall"; "knowing you is a good thing"; the killing flute). The donghua's span for the same chapters (C133) adds what the novel leaves out and does not contradict: Xiao Qingxue's talk of the tournament and the envoy's face at the gate, Bai Heng's "the hall master is an old monster; don't be impulsive", "remember what I told you in the Qin family", the meditating disciples, "I can't see through her cultivation", Qin Nan's "Who did I offend?", the bet and its first place, "the bet is my business", Qin Nan's reading of Ouyang. Where the media differ, the novel stands (W-01): the outer-disciple trick stays (the donghua drops it); the flute stays (the manhua's fire blast is not followed); Mo Li's look is the manhua's (C132). Ch.39 (Lin Zixiao, Huang Long) opens Chapter 12; Mo Li's "one rank higher" and the flute set it up.

**Time.** Day 29, morning: the foot of Tianfeng Mountain to the white jade plaza, before the elder opens the tournament.

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C129 · "The Xuanling Sect stood in the north of the Luohe Kingdom."
- U1 · fact=C129 · "stood a great vermilion palace"
- U1 · fact=C129 · "one of the four great sects of the Luohe Kingdom"
- U1 · fact=C132 · "So this is the Xuanling Sect? How imposing!"
- U1 · fact=C133 · "If a new disciple takes a good place, the envoy who found him gains face in the sect."
- U1 · fact=C133 · "Senior sister," Qin Nan said, "I won't let you down."
- U1 · fact=O058 · "In Linshui she had been asked which of them was first, and she had answered that the sect would see."
- U1 · fact=O073 · "He would not make that mistake a third time."
- U1 · fact=O073 · "Now the brat could earn him face."
- U1 · fact=C129 · "The Xuanling Sect is divided into outer disciples, inner disciples and true disciples."
- U1 · fact=C129 · "At the Martial King realm and above, you are an inner disciple."
- U2 · fact=C129 · "the Sect Master Hall, the Merit Hall, the Punishment Hall, the Technique Hall, the Treasure Hall, and the Life-and-Death Hall"
- U2 · fact=C129 · "The fight ends only when one of them is completely dead."
- U2 · fact=C132 · "Life and death not counted, and one of them has to die?"
- U2 · fact=C133 · "And they say the master of that hall is an old monster,"
- U2 · fact=O076 · "The answer that protected the man who was called was the one Bai Heng gave first."
- U2 · fact=O076 · "The first road is honest, at least. Nobody walks out of it pretending to concede."
- U2 · fact=O076 · "You're asking what the other man is allowed to do."
- U2 · fact=C129 · "There are also the ten rules of the Xuanling Sect,"
- U3 · fact=C129 · "It was paved entirely with white jade."
- U3 · fact=C133 · "a faint yellow light rose round them as they breathed"
- U3 · fact=C129 · "The weakest of them were at Body Tempering level four. The strongest were at level ten."
- U3 · fact=O073 · "Then he turned, and after a breath, bowed to Qin Yan as well, just as deeply."
- U3 · fact=C129 · "don't start a quarrel with anyone. If anything happens, leave it to me."
- U3 · fact=C133 · "And remember what I told you in the Qin family."
- U3 · fact=C133 · "I can't even see through her cultivation."
- U3 · fact=C132 · "They call her the first beauty of the Xuanling Sect, and she has a Yellow eighth rank martial soul!"
- U3 · fact=O074 · "I'd say he's the guard, and the level five is some rich young master she was sent to fetch."
- U3 · fact=C133 · "Who did I offend?"
- U3 · fact=O074 · "For thirty-seven bouts. The plaza is only catching up."
- U3 · fact=C129 · "Forty-three."
- U3 · fact=O074 · "Fourteen for me."
- U4 · fact=C132 · "Not keeping young master Ouyang company today?"
- U4 · fact=C129 · "It was the Martial King realm."
- U4 · fact=C132 · "Mo Li. You lingering ghost. Don't talk nonsense to me."
- U4 · fact=C133 · "Our bet has only just started, and you say nothing?"
- U4 · fact=O075 · "Qin Yan's right hand went to Old Notch's hilt."
- U4 · fact=O075 · "A hand closed on his wrist."
- U4 · fact=C129 · "I've never seen a man as shameless as you."
- U4 · fact=O075 · "Qin Yan met the yellow eyes and gave him nothing."
- U4 · fact=C132 · "An outer disciple of the Xuanling Sect."
- U4 · fact=O075 · "You're the man Beauty Xiao calls a lingering ghost."
- U4 · fact=C129 · "Otherwise you won't even know how you died…"
- U4 · fact=C129 · "This time the pressure of the Martial King realm burst out of her in full and swept the plaza."
- U4 · fact=O075 · "He was a careful man, and a careful man counted again."
- U4 · fact=C133 · "As it happens, I found a newcomer for young master Ouyang too."
- U4 · fact=O075 · "And his martial soul is one rank higher."
- U4 · fact=C132 · "his body became a wisp of black mist"
- U5 · fact=C129 · "That Mo Li is the son of the Third Elder of the Xuanling Sect."
- U5 · fact=O077 · "If it had come out of the sheath, nothing I could say would have kept you in the sect."
- U5 · fact=C129 · "I'd settle it with him in the Life-and-Death Hall."
- U5 · fact=C129 · "I think now that knowing you is a very good thing."
- U5 · fact=C133 · "No wonder senior sister has been troubled all the way here. It's that Ouyang."
- U5 · fact=O077 · "Either way it stays in your hand."
- U5 · fact=C129 · "And with it came the sound of a flute, sharp and murderous"
- U1 · fact=O100 · "on the seventh his man and saber as one had reached great success, with saber intent"

## Looks

- "In seven mornings he had taken Prairie Fire Saber from small success to perfection" · foundation/TECHNIQUES.md (canon mastery words, not a look; O071)

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source.

- "At the foot of the mountain stood a huge archway of white stone, many times the height of a man" · novel ch.37 text (the great arch at the foot of Tianfeng Mountain; C129)
- "row after row of green stone slabs wound up the slope to the peak" · novel ch.37 text (the green stone path; C129)
- "stood a great vermilion palace, and a man looking up at it felt small" · novel ch.37 text (C129)
- "They went in through the arch and up the green stone path" · novel ch.37 text (C129)
- "the master of that hall is an old monster" · V-047 (donghua zbnNw5pRAn8 106:16, C133: Bai Heng's own words, not a look)
- "A huge plaza opened in front of them" · novel ch.37 text (C129)
- "It was paved entirely with white jade" · novel ch.37 text (the white jade plaza over an array; C129)
- "felt it on his skin the moment he stepped onto the jade" · novel ch.37 text (the white jade plaza; C129)
- "a faint yellow light rose round them as they breathed" · V-047 (donghua zbnNw5pRAn8 106:50, C133: new disciples sitting cross-legged on the plaza in yellow light)
- "and she has a Yellow eighth rank martial soul" · novel ch.37 text (canon grade words, not a look)
- "A Yellow eighth rank martial soul." · novel ch.37 text (canon grade words, not a look)
- "a Yellow eighth rank was something to talk about" · novel ch.37 text (canon grade words, not a look)
- "cultivating on spiritual energy as thick as the air over this jade" · novel ch.37 text (the array under the white jade plaza; C129)
- "Level four, with a Yellow sixth rank soul" · novel ch.28 text (C067: Fang Rulong's Yellow sixth rank; canon grade words, not a look)
- "A level ten with a Yellow fifth rank martial soul" · novel ch.37 text (the plaza's levels four to ten, C129; canon grade words, not a look)
- "He was in black, and so thin that the robe hung loose on him" · novel ch.38 text (Mo Li thin and black-clad; C129) and manhua ch50 p2–3 (C132)
- "His long red-brown hair fell past his shoulders, there was a purple mark on his brow, and his eyes were yellow" · manhua ch50 p2–3 (C132: long red-brown hair, a purple diamond mark, yellow eyes)
- "felt something else coming off that thin body" · novel ch.38 text (C129)
- "Qin Yan's right hand went to Old Notch's hilt" · foundation/TECHNIQUES.md (his saber, named since Ch09)
- "The red ribbon in Qin Nan's high ponytail hung still" · V-007 (Qin Nan, manhua arc-1 costume: high ponytail tied with a red ribbon; manhua ch50 p12–14, C132)
- "his yellow eyes went from Qin Nan's face to the hand on the hilt behind him" · manhua ch50 p2–3 (C132)
- "What Mo Li saw was a youth tall and broad for sixteen, sun-browned, with his black hair tied high with a plain cloth tie and strands of it loose from the climb" · V-017 (Qin Yan: tall and broad for sixteen, sun-browned, black hair tied high with a plain cloth tie, strands loose)
- "Qin Yan met the yellow eyes and gave him nothing" · manhua ch50 p2–3 (C132)
- "Mo Li's yellow eyes narrowed" · manhua ch50 p2–3 (C132)
- "A Yellow ninth rank martial soul at level eight" · novel ch.39 text (canon grade words for Mo Li's genius, not a look)
- "his body became a wisp of black mist" · novel ch.38 text and manhua ch50 p21 (C132: black mist)
- "It drifted off across the white jade plaza" · novel ch.37 text (the white jade plaza; C129)
- "His martial soul is only a Yellow seventh rank" · novel ch.38 text (canon grade words, not a look)
- "the thing Mo Li had left lying on the jade" · novel ch.37 text (the white jade plaza; C129)
- "His own soul, the figure in his own shape with the Scarlet Flame Saber in its hands, was a Yellow eighth rank" · V-018 (True Self Martial Spirit: his likeness holding the Scarlet Flame Saber)
- "And Mo Li had found a Yellow ninth rank at level eight" · novel ch.39 text (canon grade words, not a look)
- "A powerful aura surged up somewhere on the white jade plaza" · novel ch.38 text (C129)
- "The Scarlet Flame Saber woke in Qin Yan's saber sense before his hand reached Old Notch's hilt" · foundation/MARTIAL_SOUL.md (Engine card: the soul holds the Scarlet Flame Saber; saber sense, NATURAL_TALENTS) and foundation/TECHNIQUES.md (Old Notch)

## Butterfly pass

Scene by scene: the canon premise each scene inherits, and what the butterflies have made of it on this page (gate 45, rule 70, M-42).

- Tianfeng Mountain · canon: Xiao Qingxue's tournament talk and Qin Nan's "I won't let you down" are one youth's answer · now: "Senior sister will have her face from both of us,"
- Tianfeng Mountain · canon: Bai Heng explains the sect to Qin Nan, the one youth he cannot offend · now: "Junior brother Qin Nan. Junior brother Qin Yan,"
- Tianfeng Mountain · canon: one youth arrives at Body Tempering 5 · now: "He was walking in at level eight with nothing in his bundle but his mother's salve, and all of it was in his bones."
- The Life-and-Death Hall · canon: Bai Heng's "don't be impulsive" is general advice · now: "He said it to both of them, but his eyes rested on Qin Yan."
- The Life-and-Death Hall · canon: the hall is news, and Qin Nan alone answers it · now: "If a man is called to that hall, can he refuse?"
- The Life-and-Death Hall · kept · the halls, the hall's rule and the ten rules stand in canon words; nothing Qin Yan did makes them false
- The White Jade Plaza · canon: Bai Heng bows to Qin Nan alone · now: "Then he turned, and after a breath, bowed to Qin Yan as well, just as deeply."
- The White Jade Plaza · canon: the crowd calls the youth with Xiao Qingxue "Body Tempering 5 trash" · now: "I'd say he's the guard, and the level five is some rich young master she was sent to fetch."
- The White Jade Plaza · canon: Qin Nan's "Who did I offend?" goes unanswered · now: "For thirty-seven bouts. The plaza is only catching up."
- The White Jade Plaza · canon: the youth with her stands below the forty-three · now: "Fourteen at level eight or higher. Three at level ten."
- Mo Li · canon: Mo Li's heckle names one pretty boy · now: "How did you end up here with two little pretty boys?"
- Mo Li · canon: Qin Nan steps forward on his own anger · now: "So Qin Nan stepped forward himself, half a pace in front of Qin Yan, and his grip on the wrist did not loosen."
- Mo Li · canon: Mo Li is careful because a new disciple dares stand up to him · now: "He looked at the one who was not talking."
- Mo Li · kept · the outer-disciple trick lands once, in canon words, given to Qin Nan; Qin Yan does not repeat it
- Mo Li · canon: Mo Li's judgment is "Body Tempering 5, a bit trashy" · now: "Or is it this one. Level eight. So that's why you were so calm about the bet."
- Mo Li · canon: Mo Li's genius is "a genius" · now: "And his martial soul is one rank higher."
- Killing Intent · canon: Xiao Qingxue's "too rash" goes to Qin Nan · now: "You were rash just now. Both of you."
- Killing Intent · kept · Qin Nan's answer, his vow of the Life-and-Death Hall and Xiao Qingxue's "knowing you is a good thing" stand in canon words, given to Qin Nan; nothing Qin Yan did makes them false
- Killing Intent · canon: the bet is Xiao Qingxue's alone and rides on one youth · now: "And the first place is either mine or the young master's."
- Killing Intent · canon: the flute's killing intent falls on Qin Nan's ears · now: "The Scarlet Flame Saber woke in Qin Yan's saber sense before his hand reached Old Notch's hilt."

## Integration

How each scene is born from a world that has always held Qin Yan, not canon with him pasted in (rule 75, gate 48, M-52). premise: the scene's starting point as this world makes it · logic: a canon character acting on his own logic on that premise · interplay: Qin Yan and Qin Nan as two people with eight years and thirty-seven bouts between them, never one copying the other · ripple: what carries forward.

- Tianfeng Mountain · premise: "And the envoys who brought you are watched through you." · logic: "A man who held grudges could still count." · interplay: "Then it can keep waiting a little longer." · ripple: "In Linshui she had been asked which of them was first, and she had answered that the sect would see."
- The Life-and-Death Hall · premise: "He said it to both of them, but his eyes rested on Qin Yan." · logic: "He knew the boy's grudge better than anyone." · interplay: "You're asking what the other man is allowed to do." · ripple: "Bai Heng's warm face stayed warm, but it held a little stiffly after that."
- The White Jade Plaza · premise: "Only after a while did the crowd notice the two youths beside her, and they sorted them at once." · logic: "Level eight, a guard? Brother Lei over there is at ten." · interplay: "and the guard hasn't won one." · ripple: "Qin Yan looked over the fourteen again, one by one, and fixed their faces."
- Mo Li · premise: "Qin Yan's right hand went to Old Notch's hilt." · logic: "But he was not a fool, and he did what a careful man does." · interplay: "The other half was whoever stood beside him not laughing." · ripple: "And his martial soul is one rank higher."
- Killing Intent · premise: "And you put your hand on your saber in front of a Martial King." · logic: "Both of you, just cultivate, and do your best in the tournament." · interplay: "We'll see, young master." · ripple: "Mo Li had not gone far, and neither had his genius."
- echo kept · "do you know who i am" · why: canon ch.38 (C129, C132): Mo Li asks it and Qin Nan turns the same question back on him; the turn is the trick itself. Qin Yan does not repeat it; his answer to Mo Li is his own.

## Soul

What True Self Martial Spirit did in this chapter (gate 44, rule 66, M-38; codes: `foundation/QIN_YAN_MASTER_DESIGN.md` 3.7).

- held · "Qin Yan stood in it and breathed." · the sect's first rule forbids fighting among disciples; a soul released before Mo Li is a fight begun (C129)
- shown · draw · "the eighth rank in him stirred toward it before he had called it"
- shown · A2 · "The Scarlet Flame Saber woke in Qin Yan's saber sense before his hand reached Old Notch's hilt."

## Voice

His own words (message 6, O010): playful, bold, ruthless when angered and pushed, adaptive, extremely loyal. Each line quotes him being it (rule 64, gate 43; `foundation/STYLE_CANON.md` §9 as corrected by `foundation/CANON_ENGINE.md` §3: playful is the enemy's own words turned back in public, bold is a declaration with its reason).

- playful · "You're the man Beauty Xiao calls a lingering ghost."
- playful · "For thirty-seven bouts. The plaza is only catching up."
- playful · "The guard is patient, young master."
- bold · "Senior brother, that's the first good news anyone has given me since the gate."
- bold · "Which hand is between him and me, at the thirty-eighth bout."
- loyal · "Qin Yan's right hand went to Old Notch's hilt."
- loyal · "Either way it stays in your hand."
- ruthless · push=Mo Li shamed Xiao Qingxue before four hundred people and threatened both youths with death; asked what he would have done had the saber come out, Qin Yan names it · "Then I'd have found out how far a level eight gets against a Martial King. Not far. He'd have found out too."
- adaptive · "The first road is honest, at least. Nobody walks out of it pretending to concede."
- adaptive · "Qin Yan met the yellow eyes and gave him nothing."
- adaptive · "The second breath came easier than the first."

## Engine

Every scene built on `foundation/CANON_ENGINE.md` (rule 71, gate 46, M-46). Each quote stands verbatim in its scene.

- Tianfeng Mountain · cause: "The aura coming off Qin Yan was not the seventh level any more." · stakes: "Body Tempering level eight!" · answer: "He would not make that mistake a third time." · inference: "Whatever place these two took in the tournament, a little of it would be written beside his name too." · account: "Then the whole of the Innate realm, where Bai Heng had stood at the peak for who knew how many years."
- The Life-and-Death Hall · cause: "In the Xuanling Sect, fighting among disciples is forbidden." · stakes: "The fight ends only when one of them is completely dead." · answer: "The answer that protected the man who was called was the one Bai Heng gave first." · inference: "On the Linshui arena, before Bai Heng's own eyes, he had cut Fang Dahai's throat after a false concession." · account: "The first road is honest, at least."
- The White Jade Plaza · cause: "every new outer disciple since the last tournament would stand in this one" · stakes: "Fourteen at level eight or higher. Three at level ten." · answer: "I'd say he's the guard, and the level five is some rich young master she was sent to fetch." · inference: "Every one of these men had been the first genius of some city." · account: "A level ten with a Yellow fifth rank martial soul would be passed by a Yellow eighth rank in a year, if the Yellow eighth rank lived through the year."
- Mo Li · cause: "This was aimed at her, in front of four hundred people, by a man as strong as she was, and she could not even hit him without breaking the sect's first rule." · stakes: "A level eight drawing on a Martial King, on the sect's own plaza, on the first morning, would be expelled if he lived, and he would not live." · answer: "So Qin Nan stepped forward himself, half a pace in front of Qin Yan, and his grip on the wrist did not loosen." · inference: "He looked at the one who was not talking." · account: "A face that gave away nothing was half of it."
- Mo Li · cause: "However great his background, if he broke the sect's rule here, before four hundred witnesses, even he could not bear what came after." · stakes: "Nor was it as heavy as the whole peak of the Innate realm falling on his back on purpose" · answer: "Level eight, the same as your guard." · inference: "He was a careful man, and a careful man counted again." · account: "One rank above an eighth rank was a ninth."
- Killing Intent · cause: "Anyone who offends him usually meets his revenge sooner or later…" · stakes: "If it had come out of the sheath, nothing I could say would have kept you in the sect." · answer: "Both of you, just cultivate, and do your best in the tournament." · inference: "So the bet was the first place in the Myriad Phenomena Tournament, made against Ouyang, with Mo Li to carry it for him." · account: "Between this morning and the tournament he would find out what all of it was worth against a ninth rank."

## Retired lines

Rebuilt message 75 for integration (rule 75, M-52). Each spoken line of the message-74 draft that no longer stands, with its reason. No user correction is undone (rule 73): the message-74 draft was the first draft; message 75 is the user's own correction of it.

- "Can a man refuse to go into the Life-and-Death Hall?" · why: ECHO under gate 48 with Qin Yan's own "into the Life-and-Death Hall" line; reworded to "If a man is called to that hall, can he refuse?", same question, now aimed past Bai Heng (message 75)
- "What? That woman has a Yellow eighth rank martial soul?" · why: ECHO under gate 48 (shared "has a Yellow eighth rank martial" with the line before); the wonder is kept as "Beautiful, and a soul of the eighth rank as well?" (message 75)
- "Heavens, beautiful and gifted like that. No wonder she's the first beauty of the sect!" · why: folded into "Heavens! No wonder she's the first beauty of the sect!" after the line before it changed (message 75)
- "That one's only at Body Tempering level five. Trash. How did he get senior sister Xiao's favour?" · why: the crowd now sorts both youths at once (O074, rule 75): "The one in front is only at Body Tempering level five. Trash."; the favour question is kept word for word in the new line
- "Look at the other one. Level eight." · why: replaced by the crowd's own reading of the level eight as her guard (O074, rule 75)
- "Level eight. Not bad. Brother Lei over there is at ten." · why: replaced by "Level eight, a guard? Brother Lei over there is at ten." (the same comparison inside the guard misreading; O074)
- "Lingering ghost?" · why: Mo Li's answer now opens on Xiao Qingxue's "nothing to do with Ouyang" and the bet (C133): "Nothing?"
- "I am a lingering ghost. Who told you to refuse me back then? If I had young master Ouyang's talent and background, would you still have refused me? Xiao Qingxue, ah, Xiao Qingxue. Today I, Mo Li, tell you this. If you're willing to keep me company, I'll stop pestering you. If you're not willing…" · why: Mo Li's canon demand is kept; it now opens on the bet (C133): "Our bet has only just started, and you say nothing?"
- "What nerve. A pair of new disciples, daring to stand against me? Boy, do you know who I am?" · why: Mo Li now reacts to the hand on the hilt first (O075): "One of you puts his hand on his blade in front of me, and the other runs his mouth."; the canon question stands
- "Same kingdom as him. Same city. Same family. Brought in by the same senior sister." · why: M-52: Qin Yan copying Qin Nan's outer-disciple trick; retired by the user's message 75
- "Also an outer disciple. Senior brother can save himself the trouble of asking a third time." · why: M-52: the second fooling, a move copied, not lived; retired by the user's message 75
- "Tsk, tsk. Truly ignorant of how high heaven is. Qin Nan, is it? Qin Yan? Do you two think that becoming disciples of the Xuanling Sect makes you invincible? Let me tell you. Everything has only just begun. You had better keep your heads down. Otherwise you won't even know how you died…" · why: Mo Li now names one youth and "the guard" (the plaza's own word, O074): "Qin Nan, is it? And the guard?"
- "Heh, heh. I'm not threatening him. Or him. These are the new disciples you brought?" · why: Mo Li's turn now carries the bet (C133): "Heh, heh. I'm not threatening anyone."
- "Body Tempering level five. A bit trashy, isn't it?" · why: Mo Li's canon judgment now names the first place and the bet (C133): "Body Tempering level five, and he's meant to take first place..."
- "Level eight is a little better." · why: replaced by Mo Li's recount (O075): "Or is it this one. Level eight. So that's why you were so calm about the bet."
- "As it happens, I've found a genius of my own this time. I'll have a word with him. When the Myriad Phenomena Tournament comes, I'll have him greet the two of you properly." · why: Mo Li's canon threat in the donghua's words (C133) with his recount: "As it happens, I found a newcomer for young master Ouyang too. Level eight... one rank higher."
- "Then tell him to greet me first, senior brother," · why: rebuilt on the new premise: Qin Yan answers the grade he has just been told, "One rank above mine, at my own level" (O075)
- "The young master and I have a bout of our own to fight in that tournament. It's been waiting thirty-seven bouts. I'd hate for your genius to be standing in the way of it when we get there." · why: the thirty-eighth bout now carries the bet (O077) in Killing Intent: "Which hand is between him and me, at the thirty-eighth bout."
- "Senior sister, he said that to you in front of four hundred people. In Linshui, I broke noses for less than that. Here there's a rule against it, so I spent words on him instead. Elder Bai told us on the path what this sect allows. Outside the Life-and-Death Hall, nothing. Inside it, everything, until one man is dead." · why: the hall vow echoed Qin Nan's canon vow beside it (M-52); his loyalty now stands in the hand on the hilt and "Either way it stays in your hand."
- "Words are all he's getting from me until then. When I can walk into that hall and walk out again, I'll spend the rest." · why: echo of Qin Nan's canon Life-and-Death Hall vow (M-52); the honest road stays in Qin Yan's own scene, The Life-and-Death Hall
- "A Martial King," · why: Xiao Qingxue's question now goes to the hand on the hilt (O077): "And if he hadn't?"
- "Today he's a Martial King, senior sister. Today I'm at level eight." · why: replaced by his honest cost: "Then I'd have found out how far a level eight gets against a Martial King."
- "Yesterday I was at seven." · why: moved into narration with its accounting against a ninth rank: "Today Qin Yan was at level eight. Yesterday he had been at seven."
- "And the tournament?" · why: Qin Nan's question replaced by the bet: Qin Nan's own reading, "It's that Ouyang." (C133)
- "His genius greets me first. Then I come for you." · why: replaced by the bet's accounting (O077): "Whoever takes the first place has to go through Mo Li's genius first."
- "That makes it more of a road. Not less of one." · why: replaced by Qin Nan's answer and Qin Yan's "We'll see, young master." (interplay, rule 75)

## Design notes (why each new thing happens)

- **Every cause (message 76, M-54, rule 76).** The first draft of the Bai Heng paragraph gave his aura as the whole of the boy's level eight ("every bit of that weight had gone into his bones"), and three more lines leaned the same way (the whetstone; "eight days learning" under Xiao's pressure; a ninth rank drawing faster than his eighth, against O072). Rewritten: Bai Heng counts the pills, the Innate Pill with nothing wasted, the soul drawing no less than the God of War Soul, his comprehension ("Such comprehension!"), and his own aura among them; Qin Yan's accounting names a soul that loses nothing it draws, his comprehension (O078), two skills of his own and the sect's thick spiritual energy.

- **Integration, not addition (message 75, rule 75, M-52).** The message-74 draft kept every canon scene as it was and set Qin Yan beside it; twice it gave him Qin Nan's own move (stepping forward on the same breath; the outer-disciple trick a second time). This rebuild starts each scene from the world as it is with Qin Yan in it, and lets each canon character act by his own reason on that world: Bai Heng's warmth is fear and the envoy's face; his warning is aimed at the throat-cutter; the plaza sorts two youths by the levels it can read and gets them wrong; Qin Nan steps forward to stop Qin Yan's hand, not beside him; Mo Li, careful by canon, reads the silent one, and his recount after the pressure is why he names his genius's grade; Xiao Qingxue's reproof has a new object; the bet has two pieces. The ripples are carried: the Tally becomes the bet's question, and "one rank higher" sets up novel ch.39.
- **The donghua watched (message 75).** 104:30–116:30 read at one frame a second with every subtitle (C133). What it adds without contradicting the novel is used; where it differs (no outer-disciple trick; Mo Li's purple hair), the novel and manhua stand.
- **Opening (messages 22–23).** The chapter opens as canon's ch.37 does, on the sect and Tianfeng Mountain; Qin Yan enters in the sixth paragraph.
- **Bai Heng (O073, O076, D52, D55).** Two stated causes for his warmth; his elder brother's standing (C130) is why the grudge goes under courtesy; his first answer on refusal protects the man called because he knows the grudge is on him.
- **Mo Li (O075, D54).** Qin Yan's hand on the hilt has its cause stated (the order was for trouble aimed at the youths; this was aimed at her; her debts to him). Qin Nan's stop is caused by what he has seen of that hand. The trick lands once, as in canon, with Qin Yan's straight face as the reason a careful man believes it. Qin Yan's own answer is the playful law: the enemy's words, the plaza's words, turned back in public.
- **The bet (O077, D56).** From the donghua (C133). Qin Yan's accounting closes it in numbers: first place, two Qin, one bout, one Yellow ninth rank in the way.
- **His power (M-50, rule 74).** Level eight above the crowd's middle, below its top three; he stands in Martial King pressure better than Qin Nan for every cause together (blood tempered last night, a body that takes weight firmly and pays less the second time, a hundred steps under a peak Innate aura); Bai Heng counts his level eight to all its causes (the thirty pills, the Innate Pill with nothing wasted, a soul drawing no less than the God of War Soul, his comprehension, and the aura as one among them; M-54, rule 76); he has no pills left, and his accounting against a ninth rank names everything he has (a soul that loses nothing it draws, his comprehension, two skills of his own, the sect's thick spiritual energy). No breakthrough is due in a single morning.
- **Not followed.** The manhua's fire blast for the flute; the donghua's purple-haired Mo Li; the donghua's dropping of the outer-disciple trick.
- **Length.** About 5,500 words, inside the band.

## Footer
### State
- Location: Tianfeng Mountain: the arch, the green stone path; the white jade plaza of the Xuanling Sect
- Time: day 29, morning (arrival; Mo Li; the flute before the tournament opens)
- Qin Nan realm: 5 (since day 18; Hundred Mystic Eight Steps at its highest state; an outer disciple of the Xuanling Sect)
- Qin Yan realm: 8 (since the night of day 28, O068; no pills left); Prairie Fire Saber at perfection (middle grade, O071); man and saber as one at great success, with saber intent (O100); Mountain-Bearing Step, middle grade, wholly his (O071); his own saber martial skill, middle grade, wholly his (O048); an outer disciple of the Xuanling Sect
- Qin Yan soul: True Self Martial Spirit, Yellow eighth rank since day 13 (O043); held on the plaza under the first rule; drawing at the plaza's array
- Wounds: none fresh; Qin Yan's rib whole; Qin Nan unhurt
### Butterflies shown
- B52 the arena charge and the road's bet (D39, D47, D48), level eight (D49) and the envoy's face (C133) -> Bai Heng's warmth and his bow to Qin Yan [D52]
- B53 level eight (D49) -> the plaza calls the level five trash and the level eight a guard; "Who did I offend?" answered with the Tally; fourteen at the eighth or above [D53]
- B54 Xiao Qingxue's shield (D39, D48) and bout seventeen (D34) -> Qin Yan's hand on the hilt, Qin Nan's grip on his wrist; the straight face that sells the trick; "lingering ghost"; Mo Li's recount and his newcomer one rank higher [D54]
- B55 bout seventeen (D34) and the road (D47) -> Bai Heng's warning aimed at Qin Yan; the honest road [D55]
- B56 the thirty-eighth bout (D50) and the bet (C133) -> the first place is one of two Qin, through Mo Li's genius [D56]
### Wires
SPENT: none | ALIVE: W-SEVEN-RAYS, W-TALLY-38, W-EIGHTH | RESTED: none
### Panels
- U1 Qin Yan — home | AU: D52, D56, D69 / C129, C132, C133, O058, O073, O100
- U2 Qin Yan — home | AU: D55 / C129, C132, C133, O076
- U3 Qin Yan — home | AU: D52, D53 / C129, C132, C133, O073, O074
- U4 Qin Yan — home | AU: D54 / C129, C132, C133, O075
- U5 Qin Yan — home | AU: D56 / C129, C133, O077
### Discoveries
- O068 level eight: KNOWN by Qin Yan, Bai Heng (felt at first light of day 29), Xiao Qingxue, Qin Nan, Mo Li and the plaza
- O074 the fourteen: KNOWN by Qin Yan and Qin Nan
- O075 Mo Li's grudge on both youths: KNOWN by the plaza; Mo Li's newcomer (level eight, one rank higher): KNOWN by Qin Yan, Qin Nan, Xiao Qingxue and the plaza, name unknown
- O076 Qin Yan's reading of the Life-and-Death Hall: KNOWN by Bai Heng and Qin Nan
- O077 the bet on the first place: KNOWN by Xiao Qingxue, Qin Nan, Qin Yan and the plaza (Mo Li said it aloud); its stake: Xiao Qingxue's business
- S-09 and the Talent: kept; Qin Yan names only what he has lived
SPECTATOR TEST: PASS
