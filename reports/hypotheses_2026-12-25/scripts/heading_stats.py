"""Circular statistics for the nest headings (one heading per date; up the trunk = 90 degrees)."""
import csv, sys
import numpy as np
rng = np.random.default_rng(1)
rows = [r for r in csv.DictReader(open(sys.argv[1])) if r["use"] == "date"]
def R(a): return np.abs(np.mean(np.exp(1j * np.radians(a))))
def report(name, a):
    a = np.array(a, float)
    null = np.abs(np.exp(2j * np.pi * rng.random((200000, len(a)))).mean(1))
    ax = R(2 * a)
    print(f"{name}: n={len(a)} dates, mean {np.degrees(np.angle(np.exp(1j*np.radians(a)).mean()))%360:.0f} deg, "
          f"R={R(a):.2f} p={np.mean(null >= R(a)-1e-9):.4f}; axial R={ax:.2f} p={np.mean(null >= ax-1e-9):.3f}; "
          f"within 45 deg of straight up {np.sum(np.abs((a-90+180)%360-180)<=45)}/{len(a)}")
g = {}
for r in rows:
    n = r["nest"]
    if n.startswith("Sally"): n += " 2024-25" if r["date"] < "2025-06" else " 2025-26"
    g.setdefault(n, []).append(float(r["heading_deg_up90"]))
for n, a in g.items(): report(n, a)
report("All dates pooled", sum(g.values(), []))
report("All except Sally 2025-26", sum((a for n, a in g.items() if "2025-26" not in n), []))
