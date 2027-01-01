"""Crops for the two new figures in v7.1, from the 29 and 30 December 2026 stills. usage: images_v7.1.py STILLS_DIR COMPOSITE.jpg"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

D, OUT = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "drafts/v7.1/fig"


def save(name, src, box, dots=()):
    im = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(im)
    for x, y in dots:
        r = (box[2] - box[0]) // 52
        d.ellipse((x - r, y - r, x + r, y + r), fill="#ffd400", outline="black", width=3)
    im = im.crop(box)
    im.thumbnail((1300, 1300))
    im.save(OUT / f"{name}.jpg", quality=88)
    print(name, im.size)


save("home_wreck", sys.argv[2], (34, 0, 866, 640))
save("home_face", D / "tree3_hollow_wide_29dec_20261229_175848_17.2s.jpg", (150, 60, 1450, 1060))
save("home_legs", D / "tree3_legs_29dec_20261229_175749_2.8s.jpg", (420, 20, 1850, 1120), [(1480, 890), (1340, 1000), (1122, 985)])
save("home_mat", D / "tree3_hollow_wide_30dec_20261230_175429_6.1s.jpg", (538, 0, 2000, 1125))
save("home_legs30", D / "tree3_legs_30dec_20261230_175429_55.1s.jpg", (0, 0, 1462, 1125), [(1030, 285), (880, 165), (830, 32)])
save("home_eggs", D / "tree3_domes_under_mat_30dec_20261230_175429_10.1s.jpg", (150, 330, 1000, 984))
save("t42_out", D / "tree4_second_nest_female_beside_sheet_29dec_20261229_180250_3.9s.jpg", (500, 0, 2000, 1126))
save("t42_young", D / "tree4_second_nest_young_30dec_20261230_175842_37s.jpg", (500, 900, 2000, 2026))
