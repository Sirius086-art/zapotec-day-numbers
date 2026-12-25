"""Are the numbers 1-13 equally common in Zapotec calendar names?
Reads counts_by_site.csv (each name counted once per site code). Standard library only,
matplotlib is needed only for the chart. Run: python3 analysis.py"""
import csv, math, random
from collections import Counter

NUMS = range(1, 14)
with open("counts_by_site.csv", newline="") as f:
    SITES = {r["site_code"]: [int(r[str(i)]) for i in NUMS] for r in csv.DictReader(f)}

def total(rows):
    return [sum(c) for c in zip(*rows)]

def chi2(counts):
    e = sum(counts) / 13
    return sum((c - e) ** 2 / e for c in counts)

def p_uniform(counts, runs=20000, seed=1):
    """Share of random draws at least as uneven as the counts (never reported as 0)."""
    rng, n, obs, hit = random.Random(seed), sum(counts), chi2(counts), 0
    for _ in range(runs):
        k = Counter(rng.choices(range(13), k=n))
        hit += chi2([k[i] for i in range(13)]) >= obs
    return (hit + 1) / (runs + 1)

def site_bootstrap(runs=5000, seed=4):
    """Resample whole sites, so that one site with many names cannot drive the result."""
    rng, rows, out = random.Random(seed), list(SITES.values()), []
    for _ in range(runs):
        t = total(rng.choices(rows, k=len(rows)))
        out.append([13 * x / sum(t) for x in t])
    return [(sorted(r[i] for r in out)[int(.025 * runs)], sorted(r[i] for r in out)[int(.975 * runs) - 1]) for i in range(13)]

def erosion(q):
    """Expected shares if all numbers were equal and every dot is lost with probability q."""
    r = [0] * 14
    for v in NUMS:
        dots = v % 5
        for lost in range(dots + 1):
            if v - lost > 0:
                r[v - lost] += math.comb(dots, lost) * q ** lost * (1 - q) ** (dots - lost)
    return [x / sum(r) for x in r[1:]]

def chi2_model(counts, shares):
    n = sum(counts)
    return sum((c - n * s) ** 2 / (n * s) for c, s in zip(counts, shares))

if __name__ == "__main__":
    ALL = total(SITES.values()); MA = SITES["MA"]; REST = [a - b for a, b in zip(ALL, MA)]
    print("number        ", *("%4d" % i for i in NUMS))
    for name, c in (("all", ALL), ("Monte Alban", MA), ("other codes", REST)):
        print("%-14s" % name, *("%4d" % x for x in c), "  n=%d chi2=%.1f p=%.5f" % (sum(c), chi2(c), p_uniform(c)))
    print("\nratio to an equal share, 95% range when whole sites are resampled")
    ci = site_bootstrap()
    for i, c, (lo, hi) in zip(NUMS, ALL, ci):
        print("%3d  %.2f  (%.2f-%.2f)%s" % (i, 13 * c / sum(ALL), lo, hi, "  *" if hi < 1 or lo > 1 else ""))
    q = min((x / 100 for x in range(41)), key=lambda x: chi2_model(ALL, erosion(x)))
    print("\nlost-dots model: best dot loss %.0f%%, chi2 %.1f (equal numbers: %.1f)" % (100 * q, chi2_model(ALL, erosion(q)), chi2(ALL)))
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    except ImportError:
        raise SystemExit("matplotlib not installed, chart skipped")
    e = sum(ALL) / 13
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=160)
    col = ["#b5472f" if hi < .95 else "#2f6f8f" if lo > 1.05 else "#b9bcc0" for lo, hi in ci]
    ax.bar(list(NUMS), ALL, color=col, width=.72)
    ax.errorbar(list(NUMS), ALL, yerr=[[c - lo * e for c, (lo, _) in zip(ALL, ci)], [hi * e - c for c, (_, hi) in zip(ALL, ci)]], fmt="none", ecolor="#444", elinewidth=1, capsize=3)
    ax.axhline(e, color="#222", lw=1, ls="--")
    ax.text(15.15, e + 1, "equal share: %.1f" % e, va="bottom", ha="right", fontsize=8)
    ax.set_xticks(list(NUMS)); ax.set_xlim(.4, 15.2); ax.set_xlabel("Number in the calendar name"); ax.set_ylabel("Names (once per site)")
    ax.set_title("4, 9, 11 and 12 are rare in Zapotec calendar names, 5 is common", fontsize=11, loc="left")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    fig.text(.01, .01, "%d names. Lines: 95%% range when whole sites are resampled. Source of the names: Urcid 2001, Appendix 1." % sum(ALL), fontsize=7)
    fig.tight_layout(rect=(0, .03, 1, 1)); fig.savefig("chart.png")
