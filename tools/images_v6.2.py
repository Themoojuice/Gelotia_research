"""Crop and size the pictures for the v6.2 trial rewrite.

Usage: python3 tools/images_v6.2.py FRAMES_DIR
FRAMES_DIR holds stills taken from the Boxing Day clips (h5.jpg from 154739 at 5 s,
cNN.jpg from 163333 at NN s, w3.jpg from 155611) and the figures of the chronology
branch (climb.jpg, waving.jpg, rush.jpg, dash.jpg).
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
V6 = ROOT / "drafts/v6.0/fig"
OUT = ROOT / "drafts/v6.2/fig"
FR = Path(sys.argv[1])


def save(im, name, width=1200, q=82):
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(OUT / name, quality=q, progressive=True)


def crop(src, box, name, width=1200):
    """box is in fractions of the source picture: left, top, right, bottom."""
    im = Image.open(src)
    w, h = im.size
    save(im.crop(tuple(round(v) for v in (box[0] * w, box[1] * h, box[2] * w, box[3] * h))), name, width)


def square(src, cx, cy, side, name, width=420):
    """Square centred at fractions cx, cy; side is a fraction of the picture's width."""
    im = Image.open(src)
    w, h = im.size
    s = min(side * w, w, h)
    x = min(max(cx * w - s / 2, 0), w - s)
    y = min(max(cy * h - s / 2, 0), h - s)
    save(im.crop((round(x), round(y), round(x + s), round(y + s))), name, width)


# Opening picture
save(Image.open(FR / "h5.jpg"), "hero.jpg", 2200, 78)

square(FR / "h5.jpg", .18, .275, .18, "hero_him.jpg", 460)
square(FR / "h5.jpg", .717, .79, .18, "hero_her.jpg", 460)

# Cast
square(V6 / "f01a.jpg", .55, .5, .75, "cast_sally.jpg")
square(V6 / "f09.jpg", .175, .27, .2, "cast_minty.jpg")
square(V6 / "f13a.jpg", .65, .48, .6, "cast_molly.jpg")
square(V6 / "f09.jpg", .84, .76, .2, "cast_sally2.jpg")
square(V6 / "f08.jpg", .375, .78, .17, "cast_low.jpg")
square(V6 / "f15a.jpg", .57, .47, .42, "cast_high.jpg")
square(V6 / "f26a.jpg", .42, .5, .6, "cast_knob.jpg")
square(V6 / "f16d.jpg", .55, .53, .55, "cast_orange.jpg")
square(FR / "c21.5.jpg", .42, .5, .5, "cast_dash.jpg")
square(V6 / "f06a.jpg", .45, .5, .75, "cast_harry.jpg")

# Two spiders that can be recognised
crop(V6 / "fs3_seven_legs.jpg", (.032, .505, .33, 1), "marks_orange.jpg", 900)
crop(FR / "dash.jpg", (.5, .054, .745, .497), "marks_dash.jpg", 900)

# Christmas 2024, four panels under a heading strip
for i in range(4):
    crop(V6 / "f17.jpg", (i * .2525 + .002, .25, i * .2525 + .243, .985), f"xmas_{i}.jpg", 700)
# Sally, December 2025: top row of the composite
for i in range(4):
    crop(V6 / "f08.jpg", (i * .2515 + .002, .085, i * .2515 + .243, .49), f"sally_{i}.jpg", 700)

for src, name in [("f15a", "nest_sheet"), ("f16h", "lay_before"), ("f16i", "lay_after"), ("f15b", "nest_eggs"),
                  ("f12c", "m_7"), ("f12f", "m_9"), ("f12g", "m_11"), ("f12k", "m_14"),
                  ("f12l", "m_21"), ("f15d", "loss_ants"), ("f16k", "loss_torn"),
                  ("f26b", "loss_knob"), ("f05e", "prey_face"), ("f05f", "prey_strike"),
                  ("f05a", "prey_hopper"), ("f06a", "harry_palps"), ("f07c", "harry_mating"), ("f06d", "wild_v"),
                  ("f06f", "wild_palps"),]:
    save(Image.open(V6 / f"{src}.jpg"), f"{name}.jpg", 1000)
square(V6 / "f12b.jpg", .55, .5, .75, "m_5.jpg", 700)
crop(V6 / "f08.jpg", (.757, .58, .998, .985), "loss_gecko.jpg", 700)
crop(V6 / "f26d.jpg", (.507, 0, 1, 1), "loss_knob_after.jpg", 900)

# The night of 23 December: cut off the burned-in letters, the captions give the times
for k, name in dict(a="t1802", b="t1806", f="t1822", h="t1832", k="t1844", l="t1846").items():
    crop(V6 / f"f27{k}.jpg", (0, 0, 1, .885), f"{name}.jpg", 900)
crop(V6 / "fs4_nestY_before_after.jpg", (0, 0, .496, .92), "wreck_before.jpg", 900)
crop(V6 / "fs4_nestY_before_after.jpg", (.504, 0, 1, .92), "wreck_after.jpg", 900)

# Boxing Day
save(Image.open(FR / "rush.jpg"), "rush.jpg", 2000, 80)
save(Image.open(FR / "climb.jpg"), "climb.jpg", 1500, 80)
crop(FR / "waving.jpg", (0, .035, .3295, .497), "wave_1.jpg", 700)
crop(FR / "waving.jpg", (.67, .035, 1, .497), "wave_2.jpg", 700)
crop(FR / "waving.jpg", (.335, .539, .665, 1), "wave_3.jpg", 700)
for t, name in [("21.5", "palps_up"), ("35", "v"), ("127.3", "run"), ("128.6", "turn"), ("137.5", "hold"), ("150", "hold2")]:
    save(Image.open(FR / f"c{t}.jpg"), f"{name}.jpg", 1800, 82)
print(sum(p.stat().st_size for p in OUT.iterdir()) // 1024, "KB,", len(list(OUT.iterdir())), "files")
