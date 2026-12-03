# GITHUB_PUSH — putting the workshop on GitHub

**Owns: the exact steps to put this project on GitHub, and what goes there.**

<!-- SYNC: Chapter 00 -->

## Why this file exists

He asked for GitHub and Drive (message 15, rule 44). Drive is mirrored by Sara directly. Arena has **no GitHub connector** and the sandbox holds no GitHub credential, so Sara cannot push. Instead she left a commit-ready repository on Drive: `pbs-fanfic_github-ready.zip` in "Peerless Battle Spirit — Project (Current)". **Message 16:** public, and Sara pushes. The repository is **`peerless-battle-spirit`** (public; his `against-the-gods` pattern), pushed by Sara with a one-repository token he gives once and revokes after.

**Pushed (message 18):** https://github.com/gm5206663-bit/peerless-battle-spirit, public, branch `main`. Later pushes: Sara keeps his key privately, outside this project, and pushes after `publish_check` passes. The steps below stay for any push he makes himself.

## What goes to GitHub

Everything in the tree **except** what `.gitignore` keeps out:
- `Sara/`: Sara's private workshop (LESSONS I1–I2). It is on Drive in `Sara (private)`, never on GitHub.
- `__pycache__/`, `*.pyc`: generated.
- pictures and video (`*.png`, `*.jpg`, `*.mp4`...): pictures stay off the workshop (rule 34, M-13).

`tools/publish_check.py` (layer 16) scans the public files on every run.

## Steps (superseded)

The manual zip steps of message 15 are retired: the repository exists and Sara pushes it herself (rule 46). The zip `pbs-fanfic_github-ready.zip` was trashed from Drive in message 18. If he ever wants to push by hand:

```
git clone https://github.com/gm5206663-bit/peerless-battle-spirit.git
```

then commit and push from his own machine with his own login. `Sara/` stays out (`.gitignore`).

## Afterwards

Sara mirrors Drive at the end of each session and pushes GitHub through the vault script (`publish_check` first, `Sara/` dropped; rule 46). No zip is made any more.
