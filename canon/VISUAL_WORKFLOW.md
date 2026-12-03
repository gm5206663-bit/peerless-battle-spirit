# VISUAL WORKFLOW — from donghua frame to prose

**Owns: the method for turning observed donghua visuals into prose without storing media and without passing off an original design as a frame.**

The registry is `canon/visual_registry.json`; the tool is `tools/visual_desk.py`; the generated report is `canon/VISUAL_REVIEW.md`.

## 1 · Observe before describing

For each person, place, object or effect a scene needs: find the episode and the moment. Record the source (url and locator: episode and time), what is visible, whether identity is corroborated, whether the era is corroborated (a promo costume is not the episode-1 costume), and what is **not** established. A thumbnail is not identity. A still is not choreography. A transcript can't verify a face.

Use `donghua_sequence` with a locator for a watched sequence, `donghua_still` for a single frame, and `manhua_panel` for the manhua. Never invent a timestamp.

## 2 · Design originals separately

The OC has no canon character sheet. Their look is designed from what made them (`foundation/OC.md`) and recorded as `original_au`, with **no** source url. The same goes for any AU room or effect. An original is never presented as an observed frame.

## 3 · Build a short visual sequence for each scene

Answer only what the scene needs (`WRITING.md` §7): first sight; who stands where; what moves; what the focal character perceives; the gesture or consequence that completes the beat. For a change, make the before, the transition and the after readable.

## 4 · Review the prose against the registry

Add a review entry with the exact quotation from the chapter, the reference it answers to, and a verdict: pending, met or missed. The tool fails a review whose quote is no longer in the chapter, so every edit re-opens its review.

## 5 · No media on the desk

If an image tool downloads a file for inspection, record the observation and delete the file in the same step. Confirm the deletion. `tools/visual_desk.py` fails if any image or video sits in the project tree.

## Pictures never live in the workshop (USER rule 36, M-13)

On 2026-12-03 Sara kept a generated design picture in `visuals/` and changed this desk to allow it. He ruled it out: "picture don't allowed in your workshop". His own projects already say so. The Hmm workflow keeps no reference media, and the Naruto project keeps its pictures in a Drive folder, "02 — Pictures & Character Designs", "moved from the Arena workspace". The exception has been removed, and V-001 is retired (its id is not reused). Any picture, whether reference or generated, is inspected and then deleted from the workshop in the same work unit. If a picture is ever wanted, it goes to the PBS Drive project (once OPEN-06 is ruled), and only after the donghua and manhua style study in `canon/VISUAL_STYLE.md`.
