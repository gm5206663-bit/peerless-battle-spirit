# Chapter 03 — Five Hundred and Twelve · workshop notes

**Owns: the workshop record of `chapters/Chapter_03_Five_Hundred_and_Twelve.md`: its card, its canon claims, its looks and its footer.** The chapter file holds the reader's text only (rule 50). The tools read both files as one chapter.

```card
STATUS: draft
CANON BASE: novel ch.6–8 (read in full, QQ abook, messages 36–37); manhua ch.7–10 staging and looks (kanman, message 37; C094–C096, V-022–V-027); donghua ep.4 recaps only (C054)
EVIDENCE: I
WITNESS: W-01, W-10
STAGING: O029, O032, O033, O034, O036, D11, D12, D13, D14, D15 (WORKING; MARTIAL_SOUL.md §5.5–§5.8; CAST §9.1 the pill jar S-08, §9.5 Qin Lu; BUTTERFLY_REGISTRY A1, A6; PB-11, PB-15); U1, U2, U5, U6, U7, U8 borrowed canon panels in Qin Nan's courtyard, the council hall and the Longhu Mountains (novel ch.6–8, WRITING §6.3)
OC PRESENT: yes (Qin Yan)
```

## Canon span and how it was carried

Novel ch.6 (three days at doubled speed to level two; the council hall: one thousand, five hundred, the tea, "Have you lost your mind?", five months, the fifteen given up, the Innate shout; skin and flesh, sinew and bone, organs, blood; level three three days later; "cultivation alone is not enough"; the Longhu Mountains and their name), ch.7 (the black iron saber and five days of rations; the waterfall; two days cutting water; the God of War Soul comes out by itself; the flash; three double-hours; the cut that stays open; the Striped Tiger halved; small success; two days of fighting, the demon ape, badly wounded; the spirit pool; the brothers' voices) and ch.8 (Qin Xiao killed by one Collapsing Fist; the ice arrow broken with half his strength; seven yellow lights; "once in fifty years"; Qin Yu kneels and is killed; "remember this when you are born again"). Every beat is on the page in canon order (`canon/SCENE_COVERAGE_003.md`). The manhua's staging is used where the novel only summarises: the ape fight (manhua ch.9, ch.10 p25–32) and the rock below the waterfall (manhua ch.8).

**Time.** Day 2 to about day 11. Qin Nan: level two on day 4, the council hall the same day, level three on day 7, out to the Longhu that day (two double-hours), two days at the waterfall (to day 9), the tiger, two days of fighting, the spirit pool and the brothers about day 11. `canon/CULTIVATION_PACE.md` and `MARTIAL_SOUL.md` §5.5 had "about day 9" for the pool; counted from the text it is about day 11, and both files are corrected in this pass.

## Claims

Each line: the unit (scene), the fact row, and the exact words in that scene that spend it. `claim_gate.py` ANCHOR checks the words stand in that scene.

- U1 · fact=C089 · "his cultivation speed was a full double what it had been before"
- U1 · fact=C089 · "it took him three full days to raise his cultivation to the second level of Body Tempering"
- U2 · fact=C094 · "Qin Tiebao was so shocked that he sprayed out his mouthful of tea"
- U2 · fact=C094 · "The family meeting should still have been some time off."
- U2 · fact=C028 · "Five hundred Body Tempering Pills are five months of cultivation resources for every disciple in the Qin family"
- U2 · fact=C028 · "From now on, I, Qin Tian, will not take my monthly allotment."
- U2 · fact=C076 · "Even my own son gets only ten pills a month!"
- U2 · fact=C027 · "its only cultivator of the Innate realm"
- U3 · fact=C033 · "The fourth tempered the organs, and it needed far more than the third."
- U3 · fact=C028 · "The storeroom is five months short now"
- U4 · fact=C033 · "This was the wall his grandfather had died at."
- U4 · fact=C091 · "Dull, drum-like bursts sounded deep inside him, one after another."
- U5 · fact=C033 · "Skin and flesh, sinew and bone, organs, blood."
- U5 · fact=C032 · "The Longhu Mountains lay to the north of Linshui City."
- U5 · fact=C024 · "That was where the lightning had struck him, and how he had come by the God of War Soul."
- U5 · fact=C095 · "He chose a big saber forged of black iron stone from the family's stores, took five days of rations and set out."
- U6 · fact=C095 · "It stayed open for three or four breaths before it closed."
- U6 · fact=C095 · "The God of War Soul had come out by itself."
- U7 · fact=C077 · "This tiger was a Striped Tiger, a third-tier demon beast."
- U7 · fact=C095 · "But Startling Thunder Saber is only at small success."
- U7 · fact=C095 · "It isn't third tier. It's fourth tier!"
- U8 · fact=C091 · "it was worth about fifty Body Tempering Pills"
- U8 · fact=C030 · "I saw it on an old map."
- U8 · fact=C096 · "Autumn Water Sword was a middle-grade martial skill"
- U8 · fact=C096 · "I only used half my strength in that cut."
- U8 · fact=C090 · "In all of Linshui City, a Yellow seventh rank martial soul appeared once in fifty years."
- U8 · fact=C090 · "A Yellow first rank reaching the first level of Body Tempering within days already defied heaven."

## Looks

Every look in the chapter and where it comes from (rule 52, M-20: "describe what is"). Each line gives the exact words in the chapter and their source.

- "Yellow seventh rank" · novel ch.6 after the God of War Soul rose to Yellow seventh rank; novel ch.8 a Yellow seventh rank martial soul
- "Yellow fifth rank" · novel ch.1 Changkong's Yellow fifth rank martial soul (C005)
- "Yellow first" · novel ch.8 a waste with a Yellow first rank martial soul
- "Yellow fourth rank" · novel ch.8 Qin Yu's martial soul, Yellow fourth rank
- "seven yellow lights" · novel ch.8 seven yellow lights blazed out behind him; V-018 (Qin Yan's seven yellow lights)
- "Seven yellow lights blazed out" · novel ch.8 seven yellow lights blazed out behind him
- "three yellow lights" · novel ch.8 three yellow lights shone out behind Qin Xiao
- "Four yellow lights" · novel ch.8 four yellow lights rose behind Qin Yu
- "red carpet worked with gold dragon roundels" · manhua ch7 p1–38; V-022
- "dark wooden tables topped with stone" · manhua ch7 p1–38; V-022
- "long blue over-robe with gold borders" · V-021; manhua ch7 p1–38 (blue robe with gold trim)
- "long silver-white hair hung loose behind him" · V-021
- "He was a tall man" · novel ch.6 his tall stature
- "Three old men" · novel ch.6 three old men sat below
- "stiff red hair that stood up from his head, and a white beard" · manhua ch7 p1–38; V-023
- "red and black robe worked with gold" · manhua ch7 p1–38; V-023
- "long white hair hung over a blue-violet robe" · manhua ch7 p1–38; V-023
- "bald and wore a brown-orange robe with a white patterned collar" · manhua ch7 p1–38; V-023
- "seven yellow lights on the same day" · foundation/MARTIAL_SOUL.md §7.2 (the seventh on ceremony day)
- "face went pale" · novel ch.6 his angry face went pale in an instant
- "jade ring on one finger" · foundation/CAST.md §9.5 (a jade ring)
- "plum silk" · foundation/CAST.md §9.5 (plum silk, better than a steward should wear)
- "the Scarlet Flame Saber in its right hand" · V-018; foundation/MARTIAL_SOUL.md §5.6 (the figure sits as he sits)
- "thin white mist" · novel ch.3 gathered into a faint white mist; foundation/MARTIAL_SOUL.md §5.8
- "no small thing" · novel ch.6 a Yellow seventh rank martial soul was truly no small thing
- "big saber forged of black iron stone" · novel ch.7 a big saber forged of black iron stone
- "small silver crown piece" · V-016
- "tall and broad in the shoulder" · V-017
- "crooked grin" · V-017
- "broad marks the sweeps had left" · foundation/TECHNIQUES.md (wide sweeping cuts)
- "tall old trees" · novel ch.7 tall ancient trees
- "height of about thirty feet" · novel ch.7 about ten metres long, given in feet (rule 53)
- "small lake about sixty feet across" · novel ch.7 a small lake about twenty metres across, given in feet
- "huge sprays of water" · novel ch.7 huge sprays of water
- "black iron saber" · novel ch.7 the black iron saber
- "small gap" · novel ch.7 only cut a small gap in the water
- "tall human-shaped phantom" · novel ch.7 a tall human-shaped phantom
- "old trees all around" · novel ch.7 the ancient trees all around
- "more than six feet tall" · novel ch.7 two metres tall, given in feet
- "white with blue stripes" · manhua ch8 p1–41; V-024
- "enormous force" · novel ch.7 huge springing force; novel ch.8 crushing enormous force
- "only at small success" · novel ch.7 only small success
- "black, with purple flames burning around its body and red eyes" · manhua ch8 p1–41; V-025
- "small pool ringed with grey stones" · manhua ch10 p33–40; V-026
- "Gold wisps of spiritual energy" · manhua ch9 p1–41; V-026
- "Big brother" · novel ch.7 big brother
- "an old map" · novel ch.7 an old map
- "silver hair, and both wore dark green robes with cream collars" · manhua ch10 p1–8; V-027
- "old humiliation" · novel ch.8 his old humiliation
- "eyes went red" · reaction
- "glowed blue in his hand" · manhua ch10 p9–16; V-027
- "one big step" · novel ch.8 one big step

## Design notes (why each new thing happens)

- **The council hall weighs the seventh against the five hundred (D11; message 35, F33).** In canon the Great Elder's argument is his son's ten a month. In this story the head gave a branch boy twenty in one day three days earlier (Ch02 D05), and the Great Elder's men counted them. So his anger names both, and the Second Elder asks where the seventh's share would come from once five months are gone. The head answers in one line that the share waits for the family meeting (A5 stays owed for the monthly meeting of ch.12–13), and every canon beat of the hall runs whole. The narrator gives the measure on the same page: twenty for a seventh had the elders talking three days; five hundred for a first is two years of the seventh's share at twenty a month. The elders' tension line adds the seventh: both lines want to know where he stands (O036).
- **The offer (D12; registry A1 paid).** Qin Lu has had an offer ready since bout thirty-seven (PB-11) and bowed across the court on day 0 (D02). The hall's five hundred empties the storeroom for five months that afternoon, so the Great Elder's line moves the same evening: ten pills a month from his own house (his son's own rate), training with his son, and a girl of his house (PB-14's sweetener; no pairing in Arc 1). Qin Yan answers with the counted twenty and the Ledger Winter bow (S-04), which is his voice (bold, playful, loyal; O010) and his wound (W-FATHER-BOW). Qin Lu's last line is the threat of the meeting, which is what moves his father.
- **The jar, and level four (D13; S-08; O034; rule 57; F34).** The head's twenty were spent on day 1. From day 2 he draws every night at a seventh's rate with nothing lost (§5.5); by day 4 sinew and bone are full and the organ wall is close. His share waits for the meeting, so no pill is in his hands: that is the cause on the page for the three days, and he is climbing all of them. When the Great Elder's line threatens the share, Qin Shou opens the jar he saved "for the boy's first month" (CAST §9.1) and gives the twelve, with the death of Qin Mu at this wall (L10). Qin Yan takes them alone behind a shut door (message 36), each refined before the next, and passes through before dawn of day 5, with canon's own sign (the drum-like bursts, C091) and the best foundation (O033). **Measure (rule 56):** Qin Nan's level three in days would make "countless people spit blood" (ch.6); Qin Yan's level four five days after awakening gets the same weight in the stewards who stopped at level three all their lives. **Pace check against canon:** Qin Nan took three days of doubled drawing alone for level two to three; level three to four is harder. Qin Yan gives it three days and nights of drawing at no loss plus twelve whole pills. The pool's fifty pills' worth also healed Qin Nan's heavy wounds (ch.7, "more than enough to heal"). He is ahead of Qin Nan's day 11 because his pills go to his body (C025, O032), not by accident; Qin Nan's five hundred and the Yellow eighth (ch.12–18) are still his.
- **Prairie Fire Saber reaches entry (D14; registry A6 paid).** Mornings from day 2 at the yard, the chain breaking after the second sweep; on day 7 four sweeps roll with no reset of the feet, which is the entry this AU skill was designed to show (`TECHNIQUES.md`: wide, chained sweeps). Saber talent and comprehension (O029) make it a week, Qin Nan's own Startling Thunder took two days and a flash, and each skill keeps its owner's pace. No flame on the practice saber: the Scarlet Flame Saber is still in the figure's hand (W-SABER-HAND rests).
- **The two meet on the practice ground (D14).** Qin Nan passes on his way to the north gate with the saber and rations (ch.7). Qin Yan offers to come; Qin Nan says "Alone" because the God of War Soul is his secret (C024), and the canon reason he trains alone stays. "Thirty-eight is still owed" keeps W-TALLY-38. A main-line youth names the choice of fire over thunder (A6's condition). PB-15 holds: Qin Yan is not in the Longhu, so the brothers die as canon has it, with no witness.
- **Qin Yu's last thought (D15).** Canon's measure stays verbatim ("once in fifty years in all Linshui City", C090). In this story the city saw a Yellow seventh rise behind the Shou boy on ceremony day (Ch01), and Qin Yu was in the crowd (CAST: he awakened at that ceremony). So the line counts two in one year, and the second is the one he called a waste. This is the seventh's butterfly in a canon scene with no canon beat moved.
- **Looks.** The manhua comes before the novel where the donghua is not held (rule 51): Qin Tian's blue robe (not the novel's purple sable), the Great Elder's red hair and red-and-black robe (Chapter 01 used the novel's gold robe on ceremony day, a different day's dress), the Striped Tiger white with blue stripes, the spirit pool ringed with stone and gold-wisped. The novel's versions are kept as contests in V-023, V-024, V-026, never averaged.
- **What Qin Yan does not get.** No spirit pool, no beast kills, no witness of the God of War Soul (S-01). The God of War Soul's speed and the five hundred stay Qin Nan's.

## Footer
### State
- Location: the Qin compound, Linshui City (Qin Nan's courtyard; the council hall; the Shou yard; the practice ground); the Longhu Mountains (the waterfall; the forest; the spirit pool)
- Time: day 2 to about day 11 (council hall day 4; the jar the night of day 4; Qin Nan out on day 7; the spirit pool about day 11)
- Qin Nan realm: 3 (Body Tempering level two on day 4, level three on day 7; Startling Thunder Saber first taken shape at the waterfall, small success after the Striped Tiger; badly wounded by the demon ape, partly eased; Qin Xiao and Qin Yu dead at the spirit pool; the pool not yet drawn; the God of War Soul Yellow seventh rank, secret; five hundred pills pledged by his father in the council hall)
- Qin Yan realm: 4 (three days and nights of drawing at a seventh's rate with nothing lost, then his father's twelve saved pills on the night of day 4, through the organ wall to Body Tempering level four before dawn of day 5; every pill fused whole; settled at once; O032, O033, O034)
- Qin Yan soul: True Self Martial Spirit, Yellow seventh rank, seven yellow lights; unchanged by the pills; the Scarlet Flame Saber in the figure's hand
- Wounds: Qin Nan badly wounded by the demon ape, partly eased; Qin Yan none
### Butterflies shown
- B11 the head's twenty on day 1 -> the Great Elder throws them against the five hundred in the council hall; the Second Elder asks where the seventh's share would come from; the head holds it for the family meeting [D11]
- B12 Qin Lu's bow on day 0 and an emptied storeroom -> the Great Elder's offer to the Shou yard the same evening, refused: "The Shou house doesn't bow twice" [D12]
- B13 the refusal and the meeting's threat -> Qin Shou opens the jar; twelve pills; level four alone before dawn of day 5 [D13]
- B14 Prairie Fire chosen on day 1 -> four sweeps roll on day 7; Qin Nan passes, says "Alone"; thirty-eight still owed [D14]
- B15 a seventh rose behind the Shou boy on ceremony day -> Qin Yu's "once in fifty years" counts two in one year as he dies [D15]
### Wires
SPENT: W-QIN-LU-BOW | ALIVE: W-QN-JOY, W-FORECAST, W-ELDER-LINE, W-FATHER-BOW, W-SEVEN-RAYS, W-TALLY-38, W-PILL-POOL, W-GREAT-ELDER-NO | RESTED: W-SECT-CLOCK, W-SABER-HAND
### Panels
- U1 Qin Nan — canon: novel ch.6 / C089
- U2 Qin Nan — canon: novel ch.6 / C094, C028, C027; AU: D11
- U3 Qin Yan — home | AU: D12 / O034, O036
- U4 Qin Yan — home | AU: D13 / O032, O033, O034
- U5 Qin Nan — canon: novel ch.6–7 / C033, C032, C095; AU: D14
- U6 Qin Nan — canon: novel ch.7 / C095
- U7 Qin Nan — canon: novel ch.7 / C077, C095
- U8 Qin Nan — canon: novel ch.7–8 / C091, C096, C090; AU: D15
### Discoveries
- S-08 the pill jar: Qin Yan learns of it from his father and spends it (KNOWN by Qin Yan and Qin Shou; Lin Su KNOWN PARTLY; the Great Elder's line does not know)
SPECTATOR TEST: PASS
