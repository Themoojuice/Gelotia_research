"""Draw drafts/v7.1/fig/map.svg-style PNG: where Gelotia is recorded near this study. usage: map_v7.1.py ne_50m_land.geojson
Site 1 is not plotted: its point is Cairns itself."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path as P

OUT = Path(__file__).resolve().parent.parent / "drafts/v7.1/fig/map.jpg"
SPOTS = [  # lon, lat, name, note, text offset, colour
    (145.77, -16.92, "Cairns", "this study, and one pair\nof $\\it{G. robusta}$, 2013", (12, -12), "#a9481a"),
    (145.64, -16.82, "Kuranda", "the unnamed\n“$\\it{Mintonia}$ sp.”", (-12, 14), "#3f6b3a"),
    (152.03, -4.35, "Keravat, New Britain", "first specimen of $\\it{G. robusta}$, 1979", (-14, 40), "#3f6b3a"),
    (146.8, -7.25, "Mt Missim", "$\\it{G. korowai}$, 2026", (-12, 0), "#3f6b3a"),
]
land = json.load(open(sys.argv[1]))
fig, ax = plt.subplots(figsize=(8, 6.6), dpi=200)
fig.patch.set_facecolor("#e7ebdf")
ax.set_facecolor("#cfdcd9")
for f in land["features"]:
    g = f["geometry"]
    for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
        v, c = [], []
        for ring in poly:
            v += ring
            c += [P.MOVETO] + [P.LINETO] * (len(ring) - 2) + [P.CLOSEPOLY]
        ax.add_patch(PathPatch(P(v, c), fc="#b9bf9f", ec="#6d7059", lw=.6))
for x, y, name, note, off, col in SPOTS:
    ha = "left" if off[0] > 0 else "center" if off[1] > 30 else "right"
    ax.plot(x, y, "o", ms=8, mfc=col, mec="white", mew=1.2, zorder=5)
    ax.annotate(f"{name}\n{note}", (x, y), xytext=off, textcoords="offset points", ha=ha, va="center", fontsize=10.5, color="#211910", linespacing=1.3, zorder=6)
ax.text(143.2, -20.6, "Queensland", fontsize=13, color="#4d5040", style="italic", ha="center")
ax.text(140.9, -4.6, "New Guinea", fontsize=13, color="#4d5040", style="italic", ha="center")
ax.plot([150.8, 150.8 + 500 / (111.32 * .95)], [-21.3] * 2, color="#211910", lw=2)
ax.text(150.8 + 250 / (111.32 * .95), -21.0, "500 km", ha="center", fontsize=10)
ax.set(xlim=(136, 157), ylim=(-22, -1), xticks=[], yticks=[], aspect=1.02)
fig.savefig(OUT, bbox_inches="tight", pad_inches=.03, facecolor=fig.get_facecolor(), pil_kwargs={"quality": 90})
