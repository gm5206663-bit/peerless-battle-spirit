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
| official uploads elsewhere | full episodes, subtitles | 2026-12-03 (message 46) | **worked**: iQIYI Anime Asia's official YouTube upload of the full Season One, `zbnNw5pRAn8` (72,805 s, subtitles burned in). Fetched with yt-dlp at 360p (format 243) as a background process; frames cut with ffmpeg from the partial file and viewed as contact sheets. Viewed 0:00–67:15 (episodes 1–8; `canon/DONGHUA_COVERAGE_S1.md`), then 67:00–115:00 (messages 48, 61, 70). Message 70: `yt-dlp -f 243 --download-sections "*START-END"` fetches only the span needed (18 minutes in about 9 minutes); frames cut one per 15 s. Stills, one per 15 s, kept on Drive in "Episode Frames (donghua S1)" (the Naagin 7 house pattern), never in the workshop. Other full uploads: `inRAvjF1jAo` (ep.1–180), `8om7V9xxZwI`, `elsW3VrcyIo`, `xBOPdX7eXdo`, `6ecwS8Z31yw`, `Hitd3nfpJVo` |

## 3 · The manhua

| Route | What it gives | Last tested | Result |
|---|---|---|---|
| kanman `https://www.kanman.com/107271/{n}.html` (index to ch.768) | page images | 2026-12-03 (message 34) | **worked** (W-10): fetch the page with a browser user agent, take the `hw-chapter2…jpg` image links, download them in parallel with the kanman referer; view as contact sheets; delete the images after reading (rule 10). Ch.1 came from a mirror of the same release (CDN 403 then) |
| mkzhan | — | 2026-12-03 | an empty shell; dead end |

Read: ch.1–5 page by page, 164 pages, and ch.7–10 (`canon/MANHUA_COVERAGE_CH1-5.md`); ch.6 pages 28–38 (message 34: Qin Tian, C087, V-021); ch.11–32 page by page (message 46; `canon/MANHUA_COVERAGE_CH11-30.md`, C111). Ch.45–48 as contact sheets (message 70; `canon/MANHUA_COVERAGE_CH45-48.md`, C130); ch.49–50 as contact sheets, own pages ch.49 pp1–29 and ch.50 pp1–27, each file repeating the chapter before after its own pages (message 74; `canon/MANHUA_COVERAGE_CH49-50.md`, C132); ch.51–52 as contact sheets, own pages ch.51 pp1–27 and ch.52 pp1–23, each page listing image folders for ch.50–53 of which only the chapter's own were taken (message 80; `canon/MANHUA_COVERAGE_CH51-52.md`, C134): the desktop route served ch.45 but returned 403 on ch.46–49 images; the mobile route worked. The mobile page `m.kanman.com/107271/{n}.html` gives the image links; fetch with an Android Chrome user agent and the referer `https://m.kanman.com/`. Page lists often repeat the last pages of the chapter before: compare before recording. Ch.6 pages 1–27 not viewed. Ch.53–55 and ch.57 page by page (message 85; `canon/MANHUA_COVERAGE_CH53-57.md`, C137): on the mobile site (`m.kanman.com/107271/{n}.html`, Android user agent, referer the mobile root) page n's main set (F) is episode n+1, and pages 53 and 54 also carry a second set (F1) that is episode 53.

## 4 · What is held

| Range | Held | How read |
|---|---|---|
| novel ch.1–60 | Arc 1 whole: the ceremony to the Xuanling selection and after | on the page, in full (hetushu; ch.3–5 again on abook) |
| novel ch.165–200, 228–240 | the soul chapters and later family scenes | on the page, in full (hetushu) |
| novel, elsewhere | nothing | — |
| manhua ch.1–5, ch.7–32; ch.6 pages 28–38 | staging and looks, through the Fang arena (novel ch.20) | page by page (kanman) |
| manhua ch.51–55, ch.57 | Lin Zixiao and Huang Long to the floor-three keeper (novel ch.39–45) | page by page (kanman; C134, C137) |
| donghua Season One 0:00–67:15 (episodes 1–8) | staging and looks through the selection arena | viewed as frames (YouTube zbnNw5pRAn8; C110) |
| donghua Season One 67:15–104:30 | the selection to the road | viewed as frames (C131) |
| donghua Season One 104:30–116:30 | Tianfeng Mountain, the plaza, Mo Li, Lin Zixiao, Huang Long, the tournament opened, the technique hall | **watched densely** (message 75): one section downloaded with yt-dlp (format 243, `--download-sections`, `--ffmpeg-location`), one frame a second, every burned-in subtitle read through subtitle strip sheets (C133; `canon/DONGHUA_COVERAGE_S1.md`) |
| (tool) | the whole method in one command | `python3 tools/watch_donghua.py START END` (message 93): download span, one frame a second, contact sheets and subtitle strips; tested 140:00–140:30 |
| donghua Season One 116:30–125:00 | the Technique Hall: Old Shan, the stone, the bottom-floor rule (121:28), the token, the floor-three keeper | **watched densely** (message 85): one frame a second with subtitle strips (C137) |

## 5 · NEXT

1. Before Chapter 07: novel ch.21 on (abook), manhua ch.33 on (kanman), donghua from 67:15 on (zbnNw5pRAn8): all three for every chapter (rule 63, gate 42).
2. Manhua ch.6 pages 1–27 (a gap only; Chapter 02 is covered by ch.3–6's other pages).

## 6 · Dead ends and cautions

- Hetushu needs the order decode; abook does not: use abook first.
- Episode numbering is continuous across seasons (LESSONS L4); a mirror's "S2E1" is episode 181.
- A mirror's town name ("Shuicheng") contradicted the novel (M-02). Mirrors are never a place-name witness.
- Nothing is copied into the workshop beyond the short excerpts `canon/excerpts/` allows; heavy media lives on Drive (rule 10).
