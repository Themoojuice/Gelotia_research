#!/usr/bin/env python3
"""How far off could a raised palp be seen? Geometry only.

A feature is taken as resolvable while it subtends at least one acuity angle.
Feature sizes are ASSUMED (no Gelotia palp was measured); the acuity of
Gelotia is unmeasured, so two other spartaeines bracket it.
"""
import math

ACUITY = {"Portia (2.4 arcmin)": 2.4, "Cyrba algerina (12.4 arcmin)": 12.4}
FEATURES = {"palp width, 0.3 mm": 0.3, "palp length, 1.5 mm": 1.5, "leg-span outline, 8 mm": 8.0}

for eye, arcmin in ACUITY.items():
    angle = math.tan(math.radians(arcmin / 60))
    print(eye)
    print("  smallest detail:", ", ".join(f"{d} mm: {d * angle:.2f} mm" for d in (50, 100, 300, 600)))
    for name, size in FEATURES.items():
        print(f"  {name}: to {size / angle / 10:.0f} cm")
