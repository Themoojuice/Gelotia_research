"""Burn scale bars into the five pictures that have a ruler in them. Pixels per centimetre were read off the ruler's own divisions."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FIG = Path(__file__).resolve().parent.parent / "drafts/v8.0/fig"
PLAIN = FIG.parent.parent / "v7.2/fig"
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
#        file: (px per cm, bar cm, label)
BARS = {"tape_t3": (190, 1, "1 cm"), "tape_t4a": (161, 1, "1 cm"), "tape_t4b": (161, 1, "1 cm"), "d28_low": (206, 1, "1 cm"), "home_face": (575, .5, "5 mm")}
for name, (px, cm, label) in BARS.items():
    im = Image.open(PLAIN / f"{name}.jpg").convert("RGB")
    d = ImageDraw.Draw(im, "RGBA")
    w, (W, H) = round(px * cm), im.size
    x, y = W - w - 50, H - 110  # clear of the crop the page makes at 4:3 and 16:9
    d.rectangle((x - 16, y - 52, x + w + 16, y + 24), fill=(0, 0, 0, 150))
    d.rectangle((x, y, x + w, y + 10), fill="white")
    d.text((x + w / 2, y - 6), label, font=FONT, fill="white", anchor="mb")
    im.save(FIG / f"{name}_bar.jpg", quality=90)
