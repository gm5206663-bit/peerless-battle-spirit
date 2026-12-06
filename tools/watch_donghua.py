#!/usr/bin/env python3
"""watch_donghua.py — how Sara "watches" the donghua.

Owns: the donghua viewing method (canon/CANON_ACCESS.md §2) as one runnable tool.

Sara cannot play video or hear audio. She sees it as still images:
  1. yt-dlp downloads ONLY the needed span (--download-sections), 360p (format 243).
  2. ffmpeg cuts frames (default one per second).
  3. Pillow builds two kinds of sheets:
       - contact sheets: a grid of frames with timestamps (staging, looks, colours)
       - subtitle strips: the bottom band of every frame stacked, so every
         burned-in subtitle line can be read in order
  4. Sara opens the sheets as images and writes what she sees to
     canon/DONGHUA_COVERAGE_S1.md. The video and frames are scratch: delete after.

Usage:
  python3 tools/watch_donghua.py START END [--fps 1] [--video zbnNw5pRAn8] [--out /tmp/dh]
  START/END as MM:SS or HH:MM:SS, e.g.  python3 tools/watch_donghua.py 140:00 145:00
"""
import argparse, glob, os, shutil, subprocess, sys
from PIL import Image, ImageDraw

FFMPEG = "/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
if not os.path.exists(FFMPEG):
    FFMPEG = shutil.which("ffmpeg") or FFMPEG


def secs(t):
    s = 0
    for p in t.split(":"):
        s = s * 60 + float(p)
    return s


def stamp(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def download(video, start, end, out):
    path = os.path.join(out, "clip.webm")
    if os.path.exists(path):
        return path
    cmd = ["yt-dlp", "-f", "243/244/best[height<=480]", "--ffmpeg-location", FFMPEG,
           "--download-sections", f"*{start}-{end}", "-o", path,
           f"https://www.youtube.com/watch?v={video}"]
    subprocess.run(cmd, check=True)
    if not os.path.exists(path):  # yt-dlp may pick another extension
        found = glob.glob(os.path.join(out, "clip.*"))
        path = found[0]
    return path


def cut_frames(clip, out, fps):
    fdir = os.path.join(out, "frames")
    os.makedirs(fdir, exist_ok=True)
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", clip, "-vf", f"fps={fps}",
                    os.path.join(fdir, "f%05d.jpg")], check=True)
    return sorted(glob.glob(os.path.join(fdir, "f*.jpg")))


def contact_sheets(frames, out, t0, fps, cols=5, rows=4, w=320):
    paths, per = [], cols * rows
    for k in range(0, len(frames), per):
        batch = frames[k:k + per]
        im0 = Image.open(batch[0]); h = int(im0.height * w / im0.width)
        sheet = Image.new("RGB", (cols * w, rows * (h + 18)), "white")
        d = ImageDraw.Draw(sheet)
        for i, f in enumerate(batch):
            x, y = (i % cols) * w, (i // cols) * (h + 18)
            sheet.paste(Image.open(f).resize((w, h)), (x, y + 18))
            d.text((x + 4, y + 2), stamp(t0 + (k + i) / fps), fill="black")
        p = os.path.join(out, f"sheet_{k // per + 1:03d}.jpg"); sheet.save(p, quality=85); paths.append(p)
    return paths


def subtitle_strips(frames, out, t0, fps, per=30, band=0.20):
    paths = []
    for k in range(0, len(frames), per):
        batch = frames[k:k + per]
        im0 = Image.open(batch[0]); W, H = im0.size; bh = int(H * band)
        sheet = Image.new("RGB", (W + 60, len(batch) * bh), "white")
        d = ImageDraw.Draw(sheet)
        for i, f in enumerate(batch):
            sheet.paste(Image.open(f).crop((0, H - bh, W, H)), (60, i * bh))
            d.text((4, i * bh + bh // 2 - 6), stamp(t0 + (k + i) / fps), fill="black")
        p = os.path.join(out, f"subs_{k // per + 1:03d}.jpg"); sheet.save(p, quality=85); paths.append(p)
    return paths


def main():
    a = argparse.ArgumentParser()
    a.add_argument("start"); a.add_argument("end")
    a.add_argument("--fps", type=float, default=1.0)
    a.add_argument("--video", default="zbnNw5pRAn8")
    a.add_argument("--out", default="/tmp/dh")
    o = a.parse_args()
    os.makedirs(o.out, exist_ok=True)
    clip = download(o.video, o.start, o.end, o.out)
    frames = cut_frames(clip, o.out, o.fps)
    t0 = secs(o.start)
    sheets = contact_sheets(frames, o.out, t0, o.fps)
    subs = subtitle_strips(frames, o.out, t0, o.fps)
    print(f"{len(frames)} frames · {len(sheets)} contact sheets · {len(subs)} subtitle strips in {o.out}")
    print("Open the sheets as images; delete the folder when done (rule 10).")


if __name__ == "__main__":
    sys.exit(main())
