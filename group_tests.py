"""Version 2: which numbers are rare on which material?
Reads counts_by_group.csv. Standard library only; matplotlib only for the chart.
Run: python3 group_tests.py"""
import csv
import math

LABELS = {
    "stone_and_other": "Stone and other",
    "painted": "Painted (tomb walls, lintels)",
    "ceramic": "Ceramic (urns, vases)",
    "painted_ceramic_distinct_names": "Painted + ceramic, each name once",
    "year_dates": "Year dates",
    "mixtec_rulers": "Mixtec rulers (partial list)",
    "stone_and_wall": "Stone and wall",
    "stone_and_wall_distinct_names": "Stone and wall, each name once",
    "catalogue_vessels": "Vessel catalogue, all",
    "catalogue_vessels_new": "Vessel catalogue, new only",
}
# (title, numbers counted, numbers they are compared with)
TESTS = (
    ("4, 9, 11, 12 among all numbers", (4, 9, 11, 12), range(1, 14)),
    ("8 to 13 among all numbers", range(8, 14), range(1, 14)),
    ("9, 11, 12 among 8 to 13", (9, 11, 12), range(8, 14)),
    ("4 among 1 to 7", (4,), range(1, 8)),
)

def p_at_most(k, n, p):
    """Chance of k or fewer hits among n names if the compared numbers were equally common."""
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))

def test(counts, some, base):
    n, k, share = sum(counts[i - 1] for i in base), sum(counts[i - 1] for i in some), len(some) / len(base)
    return k, n, n * share, p_at_most(k, n, share)

if __name__ == "__main__":
    with open("counts_by_group.csv", newline="") as f:
        GROUPS = {r["group"]: [int(r[str(i)]) for i in range(1, 14)] for r in csv.DictReader(f)}
    for title, some, base in TESTS:
        print("\n%-36s %5s %5s %9s %8s" % (title, "hits", "of", "expected", "p"))
        for key, counts in GROUPS.items():
            print("%-36s %5d %5d %9.1f %8.1g" % ((LABELS[key],) + test(counts, some, base)))
    stone = GROUPS["stone_and_other"]
    print("\nrarest four numbers on stone alone:", sorted(sorted(range(1, 14), key=lambda i: stone[i - 1])[:4]))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        raise SystemExit("matplotlib not installed, chart skipped")
    keys = ["stone_and_wall", "stone_and_wall_distinct_names", "catalogue_vessels"]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4), dpi=160, sharey=True)
    for ax, (title, some, base) in zip(axes, (TESTS[1], TESTS[2])):
        equal = 100 * len(some) / len(base)
        for y, key in enumerate(reversed(keys)):
            k, n, _, _ = test(GROUPS[key], some, base)
            ax.barh(y, 100 * k / n, color="#2f6f8f", height=.55)
            ax.text(100 * k / n + 1, y, "%d of %d" % (k, n), va="center", fontsize=8.5,
                    bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
        ax.axvline(equal, color="#222", lw=1, ls="--", zorder=0)
        ax.text(equal + 1, len(keys) - .5, "equal share: %.0f%%" % equal, fontsize=8, va="center")
        ax.set_xlim(0, 75)
        ax.set_ylim(-.5, len(keys) - .3)
        ax.set_yticks(range(len(keys)), [LABELS[k] for k in reversed(keys)])
        ax.set_xlabel("Share (%)")
        ax.set_title(title, fontsize=10, loc="left")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig("chart_groups.png")
