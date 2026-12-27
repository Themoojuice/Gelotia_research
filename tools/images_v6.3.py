"""Remake the courtship cut with a running clock, and cut the stills that stand in for the films on paper.

usage: images_v6.3.py COPY_OF_20261226_163333.mp4     (writes into drafts/v6.3; needs ffmpeg)
"""
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "drafts/v6.3"
SEGMENTS = [(66, 77), (122, 140), (170, 177)]
WORDS = {"palps raised": "palps up", "V": "legs in a V", "run and turn": "he runs past her and turns", "mounted": "on her", "apart": "they break apart"}


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def courtship(src):
    states = [(float(r["start_s"]), float(r["end_s"]), WORDS[r["state"]])
              for r in csv.DictReader((ROOT / "analysis/courtship_2026-12-26/posture_163333.csv").open())]
    parts, inputs = [], []
    for n, (a, b) in enumerate(SEGMENTS):
        inputs += ["-ss", a, "-t", b - a, "-i", src]
        style = "x=24:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=10"
        text = [f"drawtext=text='%{{eif\\:trunc(({a}+t)/60)\\:d}}\\:%{{eif\\:trunc(mod({a}+t\\,60))\\:d\\:2}}':y=24:{style}"]
        text += [f"drawtext=text='{w}':y=76:{style}:enable='gte(t,{s - a:.2f})*lt(t,{e - a:.2f})'" for s, e, w in states if e > a and s < b]
        parts.append(f"[{n}:v]scale=1280:-2,{','.join(text)}[v{n}]")
    joined = "".join(f"[v{n}]" for n in range(len(SEGMENTS)))
    run(*inputs, "-filter_complex", ";".join(parts) + f";{joined}concat=n={len(SEGMENTS)}[v]", "-map", "[v]", "-an",
        "-c:v", "libx264", "-crf", 24, "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT / "vid/courtship.mp4")
    run("-ss", 128.6 - 122 + 11, "-i", OUT / "vid/courtship.mp4", "-frames:v", 1, "-q:v", 3, OUT / "vid/courtship.jpg")
    for i, t in enumerate((68, 75, 127.4, 136), 1):
        run("-ss", t, "-i", src, "-frames:v", 1, "-vf", "scale=720:-2", "-q:v", 3, OUT / f"fig/s_courtship_{i}.jpg")


STILLS = {"harry": (1, 4, 8, 12), "prey": (1, 4, 9, 11), "molly_young": (1, 3, 9, 11), "takeover": (5, 19, 37, 45)}

if __name__ == "__main__":
    courtship(sys.argv[1])
    for name, times in STILLS.items():
        for i, t in enumerate(times, 1):
            run("-ss", t, "-i", OUT / f"vid/{name}.mp4", "-frames:v", 1, "-vf", "scale=720:-2", "-q:v", 3, OUT / f"fig/s_{name}_{i}.jpg")
