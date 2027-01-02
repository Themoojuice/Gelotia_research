"""Crops for the New Year's Day figure in v7.2. usage: images_v7.2.py STILLS_DIR"""
import sys
from pathlib import Path

from PIL import Image

D, OUT = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "drafts/v7.2/fig"
for name, src, box in [
    ("ny_home", "orange_girl_1jan_162146_10s7.jpg", (0, 0, 2880, 2160)),
    ("ny_t4_before", "tree4_first_nest_30dec_175626_6s3.jpg", (600, 0, 3480, 2160)),
    ("ny_t4_after", "tree4_first_nest_skins_163109_16s.jpg", (900, 0, 3780, 2160)),
    ("ny_skins", "tree4_first_nest_skins_162634_15s.jpg", (1180, 330, 2540, 1350)),
]:
    im = Image.open(D / src).convert("RGB").crop(box)
    im.thumbnail((1300, 1300))
    im.save(OUT / f"{name}.jpg", quality=88)
