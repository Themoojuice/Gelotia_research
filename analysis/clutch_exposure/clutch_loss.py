#!/usr/bin/env python3
"""Exploratory daily loss rate of wild Gelotia clutches (Mayfield method).

Rate = losses / days of exposure, assuming a constant daily hazard. Input:
clutch_exposure.csv, from Table 4 of draft v6.0, to 25 December 2026. Run: python3 clutch_loss.py

low/mid/high_days run from laying; seen_* run from the first sight of the clutch
and are blank where it was never seen intact. The headline figure uses wild
clutches only; the stress tests below it vary one assumption at a time.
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


def interval_mle(rows):
    """Daily hazard when each loss is known only to fall between low and high days.

    Returns the estimate and its 95% likelihood interval.
    """
    def loglik(h):
        total = 0.0
        for r in rows:
            low, high = float(r["low_days"]), float(r["high_days"])
            if int(r["lost"]):
                if high > low:
                    total += math.log(math.exp(-h * low) - math.exp(-h * high))
                else:
                    total += math.log(h) - h * low
            else:
                total -= h * float(r["mid_days"])
        return total

    grid = [i / 10000 for i in range(20, 4000)]
    values = [loglik(h) for h in grid]
    best = max(values)
    inside = [h for h, v in zip(grid, values) if v >= best - 1.921]
    return grid[values.index(best)], inside[0], inside[-1]


def quantiles(values, points=(0.025, 0.5, 0.975)):
    values = sorted(values)
    return tuple(values[int(q * (len(values) - 1))] for q in points)


def random_dates(rows, runs=20000, seed=1):
    """Rate when every clutch's days are drawn evenly between its low and high."""
    rng = random.Random(seed)
    lost = sum(int(r["lost"]) for r in rows)
    spans = [(float(r["low_days"]), float(r["high_days"])) for r in rows]
    return quantiles([lost / sum(rng.uniform(*s) for s in spans) for _ in range(runs)])


def resample_females(rows, runs=20000, seed=1):
    """Bootstrap over females, not clutches, since clutches of one female are linked."""
    rng = random.Random(seed)
    totals = {}
    for r in rows:
        lost, days = totals.get(r["name"], (0, 0.0))
        totals[r["name"]] = (lost + int(r["lost"]), days + float(r["mid_days"]))
    females = list(totals.values())
    rates = []
    for _ in range(runs):
        pick = [rng.choice(females) for _ in females]
        days = sum(d for _, d in pick)
        if days:
            rates.append(sum(n for n, _ in pick) / days)
    return quantiles(rates)


def show(name, lost, days):
    low = solve_mean(lost - 1, 0.975) / days if lost else 0.0
    high = solve_mean(lost, 0.025) / days
    h = lost / days
    print(f"  {name:58} {lost:2} / {days:5.1f} d = {h:6.1%}  ({low:.1%}-{high:.1%})"
          f"  21 d: {math.exp(-21 * h):.0%}")


def stress_tests(rows, indoor):
    lost, days = rate(rows, "mid_days")[:2]
    print("\nStress tests (middle dates unless stated)")
    show("headline", lost, days)
    show("shortest dates", lost, rate(rows, "low_days")[1])
    show("longest dates", lost, rate(rows, "high_days")[1])

    def without(label, test):
        kept = [r for r in rows if not test(r)]
        show(label, *rate(kept, "mid_days")[:2])

    show("low tree 1 brood of Nov 2026 taken as finished, not lost", lost - 1, days)
    without("without knob girl (eggs never seen)", lambda r: r["draft_letter"] == "K")
    without("without knob girl and the two notes-only clutches",
            lambda r: r["draft_letter"] == "K" or r["clutch"].startswith(("4", "5")))
    without("without the high female of tree 1 (deserted)", lambda r: r["draft_letter"] == "E")
    seen = [r for r in rows if r["seen_mid"] != ""]
    show("counted only from first sight, seen clutches only", *rate(seen, "seen_mid")[:2])
    show("  same, shortest dates", *rate(seen, "seen_low")[:2])
    show("  same, longest dates", *rate(seen, "seen_high")[:2])
    show("with indoor clutches", lost, days + rate_days(indoor))
    show("indoor clutches alone", 0, rate_days(indoor))
    for k in (2, 4, 8):
        show(f"plus {k} unseen clutches lost after 1 day each", lost + k, days + k)
    for k in (1, 2, 4):
        show(f"plus {k} unseen clutches that lasted 36 days", lost, days + 36 * k)
    singles = []
    for name in sorted({r["name"] for r in rows}):
        n, d = rate([r for r in rows if r["name"] != name], "mid_days")[:2]
        singles.append((n / d, name))
    print("  leaving out one female: lowest %.1f%% (%s), highest %.1f%% (%s)" % (
        100 * min(singles)[0], min(singles)[1], 100 * max(singles)[0], max(singles)[1]))
    print("  loss dates treated as intervals: %.1f%% (%.1f-%.1f)" % tuple(
        100 * x for x in interval_mle(rows)))
    print("  random dates, 95%% of draws: %.1f-%.1f%% (median %.1f)" % tuple(
        100 * random_dates(rows)[i] for i in (0, 2, 1)))
    print("  resampling females: %.1f-%.1f%% (median %.1f)" % tuple(
        100 * resample_females(rows)[i] for i in (0, 2, 1)))
    print("  chance of no indoor loss at the wild rate: %.1f%%" % (
        100 * math.exp(-lost / days * rate_days(indoor))))


def rate_days(rows):
    return sum(float(r["mid_days"]) for r in rows)


def main():
    everything = list(csv.DictReader((HERE.parent.parent / "data" / "clutch_exposure.csv").open()))
    rows = [r for r in everything if r["indoors"] == "0"]
    indoor = [r for r in everything if r["indoors"] == "1"]
    sets = {
        "all wild clutches": rows,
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
    print("\nChance of at least one brood, by number of clutches (all wild clutches, mid)")
    for need in STAGES:
        s = math.exp(-h * need)
        print(f"  needs {need} d:", ", ".join(f"{k}: {1 - (1 - s)**k:.2f}" for k in range(1, 6)))
    print("\nSame, in a 90-day season, by days from a loss to the next laying")
    for need in STAGES:
        print(f"  needs {need} d:", ", ".join(
            f"{g} d: {season(h, g, need):.2f}" for g in (7, 14, 28, 90)))
    stress_tests(rows, indoor)


if __name__ == "__main__":
    main()
