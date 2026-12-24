#!/usr/bin/env python3
"""Exploratory daily loss rate of wild Gelotia clutches (Mayfield method).

Rate = losses / days of exposure, assuming a constant daily hazard. Input:
clutch_exposure.csv, from Table 4 of draft v5.9. Run: python3 clutch_loss.py
"""
import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).parent
STAGES = (21, 36)  # days: first free spiderling (Molly); emergence (Minty)


def poisson_cdf(k, mean):
    return sum(math.exp(-mean) * mean**i / math.factorial(i) for i in range(k + 1))


def solve_mean(k, target):
    """Poisson mean at which P(X <= k) equals target."""
    lo, hi = 0.0, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if poisson_cdf(k, mid) > target else (lo, mid)
    return lo


def rate(rows, column):
    days = sum(float(r[column]) for r in rows)
    lost = sum(int(r["lost"]) for r in rows)
    low = solve_mean(lost - 1, 0.975) / days
    high = solve_mean(lost, 0.025) / days
    return lost, days, lost / days, low, high


def season(hazard, relay, need=21, length=90, runs=20000, seed=1):
    """Chance of at least one brood when a female re-lays `relay` days after a loss."""
    rng = random.Random(seed)
    wins = 0
    for _ in range(runs):
        start = 0.0
        while start + need <= length:
            survived = rng.expovariate(hazard)
            if survived >= need:
                wins += 1
                break
            start += survived + relay
    return wins / runs


def main():
    rows = list(csv.DictReader((HERE / "clutch_exposure.csv").open()))
    sets = {
        "all clutches": rows,
        "without Sally": [r for r in rows if r["draft_letter"] != "A"],
        "without notes-only clutches (Sally 4 and 5)": [
            r for r in rows if not r["clutch"].startswith(("4", "5"))],
        "without Sally's 2024 brood": [
            r for r in rows if r["clutch"] != "1 (2024)"],
    }
    for name, subset in sets.items():
        print(name)
        for column in ("low_days", "mid_days", "high_days"):
            lost, days, h, lo, hi = rate(subset, column)
            surv = "  ".join(
                f"{d} d: {math.exp(-h * d):.2f} ({math.exp(-hi * d):.2f}-{math.exp(-lo * d):.2f})"
                for d in STAGES)
            print(f"  {column:9} {lost} lost / {days:5.1f} d = {h:.3f} ({lo:.3f}-{hi:.3f})  survive {surv}")
    h = rate(rows, "mid_days")[2]
    print("\nChance of at least one brood, by number of clutches (all clutches, mid)")
    for need in STAGES:
        s = math.exp(-h * need)
        print(f"  needs {need} d:", ", ".join(f"{k}: {1 - (1 - s)**k:.2f}" for k in range(1, 6)))
    print("\nSame, in a 90-day season, by days from a loss to the next laying")
    for need in STAGES:
        print(f"  needs {need} d:", ", ".join(
            f"{g} d: {season(h, g, need):.2f}" for g in (7, 14, 28, 90)))


if __name__ == "__main__":
    main()
