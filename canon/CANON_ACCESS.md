# CANON ACCESS — how the source is reached, and what is held

**Owns: the verified state of every route to the canon text and video: which sources work from this environment, how to fetch and title-verify, what has been read, and the next thing to fetch. A route is "working" only on the date it was last tested.**

The Soul Land kit's hardest lessons all live in this kind of file: a site died overnight; an aggregator's ID numbers didn't match chapter numbers; the official site served 150-word teasers and a chapter was nearly built on one. So: **test a route before trusting it, title-verify every fetch, and never build on a teaser or a blurb.**

---

## 1 · The novel Peerless Battle Spirit (Jipin Yaonie)

| Route | What it gives | Last tested | Result |
|---|---|---|---|
| Qidian mobile, book `1024404668` | chapter text | 2026-12-03 | **worked** for Ch.1 opening (the ceremony to the Red Flame Blade) — W-01 |
| Shuqi | chapter text | 2026-12-03 | named as a second copy of W-01; not separately fetched |
| QQ Reading encyclopaedia | summaries, world tiers, realms | 2026-12-03 | worked; S-class only (W-03) |
| Baidu Baike Peerless Battle Spirit | summary, character list | 2026-12-03 | worked; E-class only (W-02) |
| hetushu (book page, order-decoded) | full chapter text | 2026-12-03 (message 12) | **worked**, but the text is served scrambled: a cookie jar plus the `r{cid}.json` order decode. Read: ch.1–60, 165–200, 228–240 |
| QQ abook `https://abook.qq.com/read/1034404667/{n}` (n = chapter number) | full chapter text, no decoding | 2026-12-03 (message 34) | **worked**; easiest route. Read: ch.3–5 (Chapter 02), agreeing with hetushu |
| rzlib, diziwang, ttkan, twkan, lizhip, m.xklxsw, jszh.tianshigame | — | 2026-12-03 | denied or blocked from here; do not retry |

Fetch rule: read the chapter on the page; record the chapter number **and its title**; quote no more than a scene needs; a summary may point to a chapter but never replaces it.

## 2 · The donghua (iQIYI; Sanjie / Zhonghui)

| Route | What it gives | Last tested | Result |
|---|---|---|---|
| iQIYI official | episodes, official synopsis | not tested from here | W-04 not yet viewed |
| streaming index pages (mirrors) | synopsis, episode dates | 2026-12-03 | worked; S / P-R class (W-05, W-06); dates provisional until checked on iQIYI |
| official uploads elsewhere | full episodes, subtitles | not searched | owed; see `canon/SOURCE_DOSSIER.md` |

## 3 · The manhua

| Route | What it gives | Last tested | Result |
|---|---|---|---|
| kanman `https://www.kanman.com/107271/{n}.html` (index to ch.768) | page images | 2026-12-03 (message 34) | **worked** (W-10): fetch the page with a browser user agent, take the `hw-chapter2…jpg` image links, download them in parallel with the kanman referer; view as contact sheets; delete the images after reading (rule 10). Ch.1 came from a mirror of the same release (CDN 403 then) |
| mkzhan | — | 2026-12-03 | an empty shell; dead end |

Read: ch.1–5 page by page, 164 pages (`canon/MANHUA_COVERAGE_CH1-5.md`); ch.6 pages 28–38 (message 34: Qin Tian, C087, V-021); ch.6 pages 1–27 not viewed.

## 4 · What is held

| Range | Held | How read |
|---|---|---|
| novel ch.1–60 | Arc 1 whole: the ceremony to the Xuanling selection and after | on the page, in full (hetushu; ch.3–5 again on abook) |
| novel ch.165–200, 228–240 | the soul chapters and later family scenes | on the page, in full (hetushu) |
| novel, elsewhere | nothing | — |
| manhua ch.1–5; ch.6 pages 28–38 | staging and looks | page by page (kanman) |
| donghua episodes | nothing viewed | recaps, synopses and listings only (C054; P-003) |

## 5 · NEXT

1. Novel ch.6–11 again on abook before Chapter 03 (the meeting and the five hundred, then the Longhu); manhua ch.6 pages 1–27 and ch.7–9 for the looks.
2. Donghua episodes 1–3 (P-003): a frame for every look now sourced from the manhua.

## 6 · Dead ends and cautions

- Hetushu needs the order decode; abook does not: use abook first.
- Episode numbering is continuous across seasons (LESSONS L4); a mirror's "S2E1" is episode 181.
- A mirror's town name ("Shuicheng") contradicted the novel (M-02). Mirrors are never a place-name witness.
- Nothing is copied into the workshop beyond the short excerpts `canon/excerpts/` allows; heavy media lives on Drive (rule 10).
