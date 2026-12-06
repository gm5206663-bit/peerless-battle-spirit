# STORY_LAWS — the writing laws the house learned the hard way, made PBS-specific

**Owns: the ten standing laws on how Qin Yan, the protagonist, lives inside canon: integration, scene ownership, presence, ensemble, the realm gap, the receiver law, gains, the symmetry clause, the correction rule and drive. Each law gives its house origin, its Peerless Battle Spirit form and its check. The divergence types and the ledger stay in `ADAPTATION_MODULE.md` and `ADAPTATION_LOG.md`. Power placement is in `ADVANTAGE_LEDGER.md`.**

Why this file exists: each of these laws cost one of his earlier stories a correction (SL3 codex laws oo, pp, the Ensemble, Realm Gap, Receiver and Advantage laws; the StoryOS OC-integration rule; the Naagin ripple fix). PBS starts with them in place, so they do not have to cost it anything (rule 33, M-12).

---

## L1 · Integration: Qin Yan's story, lived inside canon's world

Source: StoryOS §OC integration; SL3 codex "OC Integration into Canon"; corrected by his message 39 ("Yan literally feel like complete side character", M-31) back to his messages 3 and 6 (the OC is the protagonist; "Completely not watcher not even once").

**Qin Yan is the protagonist. The story follows him.** Arc 1 is his rise in Linshui from the branch yard, inside the canon world: Qin Nan's fall and rise, the Qin family's quarrel, the Longhu, the selection. Canon events are the world's weather. They keep their causes and their owners (L2), and they press on him the way weather presses on a man walking through it. His presence changes them only through causes the page has paid for.

**How a canon beat reaches the page (in this order):**
1. **Through Qin Yan**, wherever a cause can put him there without taking what is Qin Nan's (L2).
2. **As a short Qin Nan panel** when it is a big canon moment he cannot be at (the God of War Soul, the five hundred asked for, a canon win or kill). Short means the beat's key actions and lines, not every paragraph of the chapter it comes from.
3. **As news or consequence in Qin Yan's line**: what the family says, what the storeroom loses, what his father hears.

**Test before each chapter:** whose chapter is this? If the answer is not "Qin Yan's", stop. Then: is any canon beat missing or bent without a cause? If yes, stop.

## L2 · Scene ownership: what is Qin Nan's stays Qin Nan's

Source: StoryOS canon scene ownership; SL3 codex.

Each canon scene has an owner: who acts, who finds, who wins, who speaks the line, who chooses, who turns. Qin Yan may **witness, influence, help, complicate, prevent, delay or transform** a scene only when an earlier cause justifies it. He never casually takes it.

| Arc 1 scene (row) | Owner | What Qin Yan may do | What he may never take |
|---|---|---|---|
| The reading that falls: one ray, Yellow first rank (C009) | Qin Nan | be in the hall, see it, and (by ceremony order, O016) awaken after it | the fall itself, the hidden joy, the walk-out (C023) |
| Soul Offering Art that night (C023, C024) | Qin Nan, alone | nothing. The gate is dark to him (PB design); he never learns of it in Arc 1 (KNOWLEDGE S-01) | any witness, help or knowledge |
| Qin Xiao at the gate; Collapsing Fist breaks the blade (C030) | Qin Nan | be near, or arrive late, if a cause puts him there | the win, the blow, the line |
| The pavilion; Elder Ying; choosing Startling Thunder Saber (C029, C031) | Qin Nan | be on another floor on his own business (first-floor rights) | the choice of the skill, Ying's regard |
| The 500 pills; Qin Tian gives up his 15 (C028) | Qin Nan and Qin Tian | be outside the hall; hear it as gossip; his father may be in the room as a steward (O021) | the demand, the father's sacrifice |
| Longhu: waterfall, ape, spirit pool (C032, C033) | Qin Nan | his own Longhu journey, by his own causes (S-05, Lin Bai's slopes): his own beasts, his own fights, his own crossing with the brothers before the pool, as long as he leaves them as canon needs them | the pool, the brothers' deaths, the breakthroughs |
| Fang Xue's guards (C035) | Qin Nan | nothing unless a paid cause puts him on the road | the kill |
| The selection; Qin Hai crushed by saber intent (C036) | Qin Nan | fight his own draw; meet his own opponents | Qin Nan's bout and its line |

This table grows with each arc map (`ARC_01.md`). The `chapters/` card names the owner of every canon scene it uses.

## L3 · Presence: a person, never a device

Source: SL3 LAW oo; his message 6: "Completely not watcher not even once".

In every chapter Qin Yan:
- speaks in his own voice (playful, bold, ruthless when pushed, adaptive, extremely loyal), on the page and never pacified into peace or balance (rule 64, M-37; gate 43);
- does physical things;
- wants something small and immediate as well as the large things;
- is treated by the cast as a fact of life. They call him by name, give him errands, argue with him and tease him.

The failure state is the ghost at the seam who watches canon go past word for word. **Banned from Chapter 01.** Natural butterflies show on small surfaces too: who stands where, who laughs, who gets an errand, a joke that lands differently. Each has a visible cause and is listed in the footer. There is one floor and no other quota: Qin Yan's panels carry at least 60% of a chapter (L10, his message 39); beyond that, a scene shows what its causes produce.

**Check:** `tools/presence_audit.py` (layer) and `tools/voice_check.py`.

## L4 · Ensemble: Qin Yan is the centre; Qin Nan and the canon cast move at real density

Source: SL3 Ensemble Law; corrected by his message 39 (M-31). The old first line ("PBS is Qin Nan's story with an OC added") made Qin Yan a guest in his own book and is withdrawn.

PBS here is **Qin Yan's story in Qin Nan's world**. Qin Nan is the other great force of the book: the rival who is always ahead, the friend Qin Yan will not admit to, the canon hero whose wins stay his. The canon cast carries real density, meaning scenes and not mentions:
- **Qin Nan:** no two consecutive chapters without him on the page, in person, and his canon arc moves at canon pace.
- **Qin Tian, Qin Changkong, Qin Xiao and Qin Yu, Elder Ying, the Great Elder's line:** each has an arc in Arc 1 and each must move. Where they act on Qin Yan, they are his opposition.
- **Qin Yan's own people** (Qin Shou, Lin Su, Qin Shi and Qin Wan, Lin Bai) are his ensemble. They do not vanish once he awakens.

**Check:** `tools/presence_audit.py` NAMED (every `config.json` ensemble member returns inside its window).

## L5 · The realm gap is a force, not a ban

Source: SL3 Realm Gap Law (v2.91, corrected after an absolute rule proved wrong).

Each level of Body Tempering is a step. Body Tempering → Innate and Innate → Martial King are walls, qualitative changes (C033, POWER_MODEL). A lower-realm fighter who wins **must pay for it on the page**: a soul grade, a rising God of War Soul, saber intent, a skill out of its class, terrain, a trick held back. Canon does this constantly: Qin Nan at Body Tempering level one breaks a Yellow third rank boy's blade (C030), and at Body Tempering level four he kills three Body Tempering level three guards who are working together (C035). **What is never allowed:** a win for no reason, or rank read off like a scoreboard. Qin Yan is held to the same law in both directions. When he wins up, the cost and the cause are on the page. When he loses, the loss is real.

## L6 · The receiver law: romance comes from causes, never copied or swapped

Source: SL3 Receiver Law v2; his ruling of no pairing in Arc 1 (★ accepted).

Qin Nan's canon relationships (Jiang Bilan, Xue Mengyao, Miaomiao, C021; the maid Xiao Qin/Xiao Qing, C038) belong to Qin Nan and to canon's later arcs. When canon brings a romance beat:
- do not copy it;
- do not swap Qin Yan into it;
- ask what these people, given our causes, would actually do, and write that.

Qin Yan has no pairing in Arc 1. Any later pairing grows from a scene, never from a decree, and goes to him before it is fixed (his property, B4).

## L7 · Gains: every gain changes something later

Source: SL3 Adaptation Talent refinements; house Master Foundation.

Every consolidated gain must change later perception, difficulty, speed, cost or tactics on the page. A gain that changes nothing afterwards was never real. This applies to the Talent's results (`ADAPTATION_TALENT_LOG.md`), each level, each new skill row (`TECHNIQUES.md`) and each change in standing. Overload needs a traceable excess (an incompatible change, too few resources, damaged channels). It is never a convenient dramatic weakness.

## L8 · The symmetry clause: forcing divergence is the same disease as forcing canon

Source: SL3 LAW pp clause 6; the Naagin ripple fix (canon pasted without its ripple).

Two failures, one root:
- **Forcing canon** means pasting a canon beat after its cause is gone, or "canon's beat respected" when our state says otherwise.
- **Forcing divergence** means changing a beat because a change seems owed when our causes honestly produce canon's outcome.

When our state and causes honestly imply canon's outcome, taking it is derivation, and it stands. The card says so in one line ("canon outcome, derived: <cause>"). When they imply something else, ours wins, and a dead canon event never returns (ADAPTATION_MODULE §2 break). Divergence compounds: each D-row presses on every thread it touches, not only the chapter where it was born. Paying a row may spawn child rows.

## L9 · A correction is a fix, not a new centre of gravity

Source: SL3 Ensemble Law, "why this happened"; StoryOS Recalibration.

When he corrects something, the correction is applied everywhere it belongs (the sync ritual, RULES §5). It does not become the subject of every chapter afterwards. The story keeps its spine and its ensemble. After a big fix, the next chapter's card checks L4 by name.

## L10 · Drive and share: the protagonist drives every chapter

Source: his message 39 (M-31, F36). Gates passed while Qin Yan faded to 17% of a chapter, because nothing measured whose chapter it was.

In every chapter, on the page:
- **WANT:** Qin Yan chases a goal of his own, small and immediate, tied to his large wants (a Xuanling place; no one bends his people again).
- **AGAINST:** someone or something acts against him in a scene (the Great Elder's line, Qin Xiao and Qin Yu, a beast, the organ wall, the family's arithmetic).
- **CHOICE:** he makes a choice that changes what happens next. Being given things is not a choice; what he does with them can be.
- **DEED:** his body does it: a fight, a hunt, a breakthrough he forces, a trade, a cut.
- **SHARE:** his panels carry at least 60% of the chapter's words. A Qin Nan panel is short (900 words at most). The rest of canon reaches the page through him or as news (L1). **Never met by summarising canon or by piling invented scenes on (rule 79, M-58, message 89):** a canon scene he is present in is his panel and is rendered whole, in the novel's words and thoughts; a canon scene he cannot enter keeps the novel's details within its 900 words.

**Check:** `tools/presence_audit.py` SHARE (panel words from the footer's `### Panels`) and DRIVE (the card line `QIN YAN DRIVES: want=… · against=… · choice=… · deed=…`, each part quoted from the prose).

---

## Where each law is enforced

| Law | Enforced by |
|---|---|
| L1, L2 | chapter card fields CANON SPAN and STAGING; `tools/coverage_check.py`; the cold read |
| L3 | `tools/presence_audit.py`, `tools/voice_check.py` |
| L4 | `tools/presence_audit.py` NAMED windows (`tools/config.json` ensemble) |
| L5 | `tools/claim_gate.py` on power claims; `canon/POWER_MODEL.md` |
| L6 | `foundation/RELATIONSHIPS.md`; OPEN or B4 before any pairing |
| L7 | `tools/technique_ledger.py`; ADAPTATION_TALENT_LOG Status Deltas |
| L8 | `tools/divergence_engine.py`; footer `### Butterflies shown` |
| L9 | RULES §5a carry audit |
| L10 | `tools/presence_audit.py` SHARE and DRIVE; RULES gate 38 |
