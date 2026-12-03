# Chapter 01 — Thirty-Seven to Nothing · workshop notes

**Owns: the workshop record of `chapters/Chapter_01_Thirty_Seven_to_Nothing.md`: its card, its canon claims and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.1–2 (read in full); manhua ch.1 staging (C053); donghua ep.1 recaps only (W-09)
EVIDENCE: I
WITNESS: W-01, W-10
STAGING: O009, O010, O028, O016, O018, O019, O020, O021, O022, O025, DF-20 (WORKING; ceremony staging foundation/MARTIAL_SOUL.md §7.1; his life foundation/OC_HISTORY.md); U4 a borrowed canon panel, Qin Nan's courtyard (novel ch.2, WRITING §6.3)
OC PRESENT: yes (Qin Yan)
```

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C003 · "person draw in the spiritual energy of heaven and earth and cultivate."
- U1 · fact=C004 · "Luohe Kingdom, the Qin family was holding its martial soul awakening ceremony."
- U1 · fact=C053 · "Anyone who disturbed an awakening would be punished by house law."
- U1 · fact=C005 · "This is a Yellow fifth 品 martial soul! A Yellow fifth beast soul!"
- U2 · fact=C007 · "technique of his own, and it was ranked a middle-grade martial skill."
- U2 · fact=C011 · "called the first genius of Linshui City before he had even awakened."
- U2 · fact=C009 · "This was the Red Flame Blade."
- U2 · fact=C040 · "Most people got a Yellow second or higher."
- U3 · fact=C033 · "He has broken through to 淬体一重. On the altar!"
- U3 · fact=C027 · "He looked at Qin Yan for a long time without any expression."
- U4 · fact=C033 · "flesh first, then sinew and bone, then the organs, then the blood."
- U4 · fact=C024 · "Even his father did not know it."
- U4 · fact=C023 · "It needed no spiritual energy and asked no price."
- U4 · fact=C086 · "To break it was the same as breaking your own body."

## Looks

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source: `novel ch.N` with the novel's words, `manhua chN pM` (a page in `canon/MANHUA_COVERAGE_CH1-5.md`), a `V-###` row, a design file (`foundation/<FILE>.md §`), or `reaction` (a face or eyes changing colour with feeling). `visual_desk.py` TRACE fails any sentence with a colour or size word that no line here covers, and any line whose words are not in the chapter.

- "tall hall of several storeys, red and gold, with a dark green tiled roof" · manhua ch1 p2 (multi-tier red-and-gold hall, dark green tiled roof, 秦府)
- "pitch-black altar" · novel ch.1 漆黑的祭坛
- "pale blue robes with black sashes" · manhua ch2 p7, p15 (youths in pale blue, black sash, cloth-ribbon topknots)
- "pink or lilac dresses" · manhua ch2 p14; ch1 p21
- "grey hair in a topknot held by a hairpin and wore a dark grey robe" · manhua ch2 p11
- "long white hair and a long white beard, and wore a white robe trimmed with gold" · manhua ch1 p3; ch2 p11
- "long purple hair and purple eyes" · manhua ch1 p6, p7
- "white robe with a crossed collar, tied with a black cord, under a dark open over-coat, with a red gem at the collar" · manhua ch1 p6
- "The black altar began to work" · novel ch.1 那漆黑的祭坛运转了起来
- "Wisps of white light came out of it, like something in a dream" · novel ch.1 一缕缕的白光，散发而出，如梦如幻
- "his purple eyes narrowed with effort" · manhua ch1 p7 (purple eyes, a scowl of effort)
- "When the fifth yellow light rose, a huge white tiger leaped up" · novel ch.1 足足五道黄光…巨大白虎虚影
- "Its fur was white with black stripes, and its eyes were green" · manhua ch1 p8
- "It leaped inside rings of gold light, and Changkong, sitting under it, looked small" · manhua ch1 p8 (leaping inside gold rings; Changkong small below it)
- "felt a huge pressure" · novel ch.1 感受到了一股巨大的压迫感
- "Five yellow lights!" · novel ch.1 五道黄光
- "white tiger over his head" · manhua ch1 p8
- "gathered around his body as a thin white mist" · novel ch.3 天地灵气，滚滚而来…凝聚出了淡淡白雾 (the canon's picture of a soul drawing energy); foundation/ADAPTATION_TALENT.md §2.7
- "a tall boy watched the tiger" · foundation/OC.md Appearance (tall for sixteen)
- "taller than the boys around him and broad in the shoulder" · foundation/OC.md Appearance
- "sun-browned and strikingly handsome, with straight dark brows, a small bump on his nose" · foundation/QIN_YAN_COMPLETE_DESIGN.md §14.1
- "His black hair was tied up high with a plain cloth tie" · foundation/OC.md Appearance
- "pale blue robe washed to grey-blue, with a darned patch below the left shoulder blade and a brown leather belt instead of a black sash" · foundation/QIN_YAN_COMPLETE_DESIGN.md §14
- "big, square and plain, with cropped hair and forearms flecked with forge burns" · foundation/CAST.md §9.4
- "a thin, sharp-featured girl with ink on her left cuff" · foundation/CAST.md §9.4
- "long, thin face that nobody remembered, mild eyes, a steward's plain grey robe" · foundation/CAST.md §9.1
- "He wore a long black robe" · novel ch.1 穿着一身漆黑长袍
- "long black hair was tied up high with a small silver crown piece" · V-006 (donghua key art), V-016 (donghua still)
- "His face was plain and his body was a little thin" · novel ch.1 相貌平平; 略带瘦弱的体内
- "His skin was slightly pale" · novel ch.1 略微苍白的皮肤…像是大病初愈不久
- "middle of the black stone" · novel ch.1 漆黑的祭坛
- "Wisps of white light floated up from under the altar" · novel ch.1 从那祭坛的下方，立刻飘出了一缕缕的白光
- "a knot of youths in pale blue robes" · manhua ch1 p20
- "his ears are red" · reaction
- "More and more white light floated out of the altar" · novel ch.1 从祭坛上方飘荡出来的白光，越来越多
- "Qin Nan's face turned a little red, and rings of golden light burst out around him" · novel ch.1 脸色微微涨红; manhua ch1 p23 (a burst of golden light rings)
- "from inside his thin body" · novel ch.1 略带瘦弱的体内
- "One yellow light rose up out of Qin Nan's body, and a pillar of light went straight up over the roofs of the hall into the red clouds" · novel ch.1 一道黄光突兀的升腾了起来; manhua ch1 p25
- "a big saber wrapped in flame slowly appeared, floating above his head" · novel ch.1 一把浑身缠绕火焰的大刀…缓缓浮现; manhua ch1 p27
- "a broad, curved, single-edged blade of dark red, with a gold ring at the end of its hilt and a gold guard worked with clouds" · manhua ch1 p27; ch2 p25–27, p41
- "One yellow light?" · novel ch.1 一道黄光？
- "white-bearded Second Elder" · manhua ch2 p11–12
- "walked away with long strides" · novel ch.2 直接大步离开而去
- "bald, heavy youth in a black robe over white" · manhua ch2 p16
- "the black robe walking away" · novel ch.1 漆黑长袍
- "shouted at the black robe" · novel ch.1 漆黑长袍
- "his white beard shaking" · manhua ch2 p11
- "three yellow lights and an Iron Hammer" · foundation/CAST.md §9.4
- "a square-headed iron hammer as long as he was tall" · foundation/CAST.md §9.4
- "two yellow lights and an Ink Brush, a Yellow second: a long writing brush with a black tip" · foundation/CAST.md §9.4
- "cold black stone" · novel ch.1 漆黑的祭坛
- "The white light came into his body and gathered at his hands" · foundation/MARTIAL_SOUL.md §7.1
- "A ring of yellow light rose behind Qin Yan" · foundation/MARTIAL_SOUL.md §7.1
- "among seven separate yellow lights, stood a figure made of yellow light" · foundation/OC.md Appearance (his spirit); V-018
- "broad in the shoulder, with roughly tied hair and the sleeves of a robe tied back for practice" · foundation/MARTIAL_SOUL.md §1 (Form); V-018
- "It was much bigger than he was, and he looked small sitting under it" · foundation/MARTIAL_SOUL.md §1 (Size); manhua ch1 p8
- "The blade was scarlet and wrapped in flame" · foundation/MARTIAL_SOUL.md §3.2; V-018
- "Seven yellow lights" · foundation/MARTIAL_SOUL.md §1
- "Changkong's face had gone white" · reaction
- "an old man with a ruddy face, dressed in a robe of gold silk" · novel ch.6 (老者, ruddy, gold robe); foundation/CAST.md §4
- "sleek, well-fed man of fifty with a trimmed beard, a jade ring and a plum silk robe" · foundation/CAST.md §9.5
- "the seven yellow lights were gone" · foundation/MARTIAL_SOUL.md §1
- "courtyard paved with grey brick" · manhua ch2 p24, p50
- "A red-pillared pavilion with lattice panels and a grey tiled roof stood under a green tree, with low halls behind it" · manhua ch2 p23–24
- "His pale face turned red, like the face of a man who had drunk wine" · novel ch.2 略带苍白的脸色红润起来，就像是喝醉了酒一般
- "a ball of red thunder the size of a fist" · novel ch.2 一团拳头大小的红色雷霆
- "a bolt of red lightning" · novel ch.2 一道红色雷霆; manhua ch2 p31
- "a ball of red thunder had appeared in his body" · novel ch.2 体内，多出了一团红色雷霆
- "this red thunder is a martial soul without a master" · novel ch.2 这团红色雷霆，是一道无主武魂
- "like a pool of black water pressing in on itself" · novel ch.2 黑光变得粘稠…就好像是一摊水液，互相不断挤压
- "Lines of blue script appeared in the air around him" · manhua ch2 p45
- "exploded into burning pieces, and then into a sky full of red points of light, like wisps of flame" · manhua ch2 p43–44; novel ch.2 化作了漫天红色光点，如同一缕缕的火焰
- "Qin Nan's face went white at once" · novel ch.2 脸色霎时一白
- "The black water on his palm" · novel ch.2 手掌上的那黑色水液
- "The red points of light were swept in" · novel ch.2 无数红点，立刻被卷入而来
- "a flash of purple-white light at his belly" · manhua ch2 p46
- "The red thunder swallowed them all" · novel ch.2 红色雷霆，将这些红点全部吞入其中
- "Then the red thunder exploded" · novel ch.2 那团红色雷霆，骤然爆开
- "filled with red veins" · novel ch.2 满眼血丝
- "spread through the whole Qin family" · novel ch.2 传遍了整个秦家和临水城
- "a banner with the character 茶 hung outside a teahouse under a string of red lanterns" · manhua ch2 p18
- "men in plain blue and khaki robes sat round a table with their teacups" · manhua ch2 p19–22
- "his ink-stained hands" · foundation/CAST.md §9.1
- "His eyes were red" · reaction
- "a square paved with stone, cracked in places" · manhua ch1 p20 (cracked stone paving)
- "an ancient, mysterious and terrifying aura" · novel ch.2 玄妙、恐怖的古老气息
- "chant an old incantation" · novel ch.2 念出了一句句古老的咒语
- "An ancient, overbearing voice roared through his head like a thousand thunderclaps" · novel ch.2 古老霸气的声音，仿佛无数雷霆同时汹涌而过
- "a wooden post scarred by eight years of saber cuts" · foundation/OC_HISTORY.md §3 (the Shou yard)
- "Qin Nan's gatehouse had a painted beam and red pillars" · manhua ch5 p17 (Qin Nan's gatehouse)

## Footer
### State
- Location: the Qin compound, Linshui City (the altar court; Qin Nan's courtyard; the Shou yard; Qin Nan's gate)
- Time: day 0, the awakening ceremony, morning to late night
- Qin Nan realm: 0 (awakened, no 重 yet; the hall saw the Red Flame Blade, Yellow first; that night he sacrificed it with the 献魂术, woke the God of War Soul and lies unconscious in his courtyard)
- Qin Yan realm: 1 (淬体一重, broken through on the altar the moment his soul awoke; O028, ADAPTATION_TALENT §2.7)
- Qin Yan soul: True Self Martial Spirit 真我武魂, Yellow seventh 品, seven yellow lights read aloud in the altar court; the Scarlet Flame Saber in the figure's hand
- Wounds: none
### Butterflies shown
- B1 Qin Yan calls the Tally aloud as Qin Nan walks out alone -> the court hears one voice that is neither sycophant nor scorner; Qin Nan's step hitches; Changkong marks him by name [D01]
- B2 seven yellow lights from a branch boy after Qin Nan's one -> the court's verdict flips; Changkong is no longer the day's peak; Qin Lu bows to Qin Shou [D02]
- B4 the soul draws heaven-and-earth energy the moment it wakes, and Qin Yan breaks through to 淬体一重 on the altar -> a Yellow fifth who has not broken through stands below a branch boy in grade and realm; the elders' runners come to the Shou yard; the hall has a thing it has never seen [D04]
- B3 Lin Su's tea for "the boy who got my grade" -> a jar on Qin Nan's step on the night of his sacrifice [D03]
### Wires
SPENT: — | ALIVE: W-QN-JOY, W-FORECAST, W-ELDER-LINE, W-FATHER-BOW, W-SEVEN-RAYS, W-TALLY-38, W-TEA-JAR, W-QIN-LU-BOW | RESTED: W-SECT-CLOCK, W-SABER-HAND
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
