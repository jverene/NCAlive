"""Every tagged run under results/growth, in one table, read from its summary and its trace.

    python3 -m growth.table [PATTERN ...]

One row for each run whose path holds every pattern given. Then, for each setting and layout, the costs at
rest and the junctions. Then what held over all the runs listed. A folder without a tag is passed over and
named. Nothing is read from anywhere but tagged runs.
"""
import os
import sys

from growth import origin, run

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def collect(root, patterns=()):
    """The tagged runs under a root, in the order of their folders, and the folders passed over."""
    base = os.path.join(root, "results", "growth")
    found, passed = [], []
    settings = sorted(os.listdir(base)) if os.path.isdir(base) else []
    for setting in settings:
        for layout in sorted(os.listdir(os.path.join(base, setting))):
            folder = os.path.join(base, setting, layout)
            for name in sorted(os.listdir(folder), key=lambda n: (len(n), n)):
                path = os.path.join(folder, name)
                if not os.path.isdir(path) or not all(p in path for p in patterns):
                    continue
                try:
                    tag, summary = origin.read(path)
                except ValueError:
                    passed.append(os.path.relpath(path, root))
                    continue
                trace = [(int(r["step"]), float(r["cost"])) for r in origin.table(path, "trace.csv")]
                found.append(dict(setting=setting, layout=layout, run=name, tag=tag, summary=summary, cycles=cycles(origin.table(path, "edges.csv")),
                                  rose=run.rose(trace, tag["rule"]["step halved while it would raise the cost by more than"])))
    return found, passed


def cycles(edges):
    """The cycles among the live segments of a run, read from its table of segments: a live segment joins its two
    ends, and a live segment whose ends are joined already closes a cycle. Nought for a tree."""
    parent = {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    loops = 0
    for r in edges:
        if r["state"] == "floor":
            continue
        a, b = (r["ax"], r["ay"]), (r["bx"], r["by"])
        for x in (a, b):
            parent.setdefault(x, x)
        if find(a) == find(b):
            loops += 1
        else:
            parent[find(a)] = find(b)
    return loops


def least_greatest(values, digits=6):
    low, high = min(values), max(values)
    return ("%.{0}f".format(digits) % low) if low == high else "from %.{0}f to %.{0}f".format(digits) % (low, high)


def main(argv=None):
    found, passed = collect(ROOT, sys.argv[1:] if argv is None else argv)
    print("%-9s %-19s %-24s %6s %5s %5s %5s  %12s  %-27s  %9s  %9s  %5s  %3s  %6s" % (
        "setting", "layout", "run", "inside", "floor", "junc", "four", "cost at rest", "kappa, least to greatest",
        "residual", "off curve", "steps", "hlv", "seconds"))
    for r in found:
        s = r["summary"]
        print("%-9s %-19s %-24s %6d %5d %5d %5d  %12.6f  %.9f to %.9f  %9.1e  %9.1e  %5d %3d  %6.2f" % (
            r["setting"], r["layout"], r["run"], s["inside"], s["at_floor"], s["junctions"], s["fourfold"], s["cost"],
            s["kappa_least"], s["kappa_greatest"], s["residual_worst"], s["off_curve"], s["steps"], s["halvings"], s["seconds"]))
    groups = sorted(set((r["setting"], r["layout"]) for r in found))
    print()
    for setting, layout in groups:
        mine = [r for r in found if (r["setting"], r["layout"]) == (setting, layout)]
        costs = sorted(set(round(r["summary"]["cost"], 9) for r in mine))
        junctions = sorted(set(r["summary"]["junctions"] for r in mine))
        print("%-9s %-19s %d runs. Costs at rest: %s. Junctions: %s. Segments inside the box: %s." % (
            setting, layout, len(mine), ", ".join("%.6f" % c for c in costs) if len(costs) <= 6 else "%d distinct, %s" % (len(costs), least_greatest(costs)),
            ", ".join(map(str, junctions)) if len(junctions) <= 8 else "%d to %d" % (junctions[0], junctions[-1]),
            least_greatest([r["summary"]["inside"] for r in mine], 0)))
        print("%-9s %-19s cycles among the live segments: %s. Dead ends, segments at the floor that want to grow but would carry nothing: %s." % (
            setting, layout, least_greatest([r["cycles"] for r in mine], 0), least_greatest([r["summary"]["dead_ends"] for r in mine], 0)))
    print()
    for setting in sorted(set(r["setting"] for r in found)):
        mine = [r for r in found if r["setting"] == setting]
        clouds = [p for r in mine for p in r["summary"]["cloud"]]
        print("%s, %d runs:" % (setting, len(mine)))
        print("  predicted kappa %.9f; kappa over every segment inside the box, least %.9f and greatest %.9f" % (
            mine[0]["summary"]["kappa"], min(r["summary"]["kappa_least"] for r in mine), max(r["summary"]["kappa_greatest"] for r in mine)))
        if min(r["summary"]["least_cost"] for r in mine) > 0.0:
            print("  the least cost there could be, kappa times each drain's share times its least segment count from the feed (Notes 04, Proposition 15): "
                  "the costs at rest are above it by at most %.1e" % max(r["summary"]["cost"] - r["summary"]["least_cost"] for r in mine))
        print("  largest deviation from the curve %.1e; largest junction residual %.1e; ties %d; another segment than the widest as trunk %d" % (
            max(r["summary"]["off_curve"] for r in mine), max(r["summary"]["residual_worst"] for r in mine),
            sum(r["summary"]["ties"] for r in mine), sum(r["summary"]["wrong_trunk"] for r in mine)))
        print("  rises of the cost beyond the tolerance: %d, the largest %.1e; within it %d, the largest %.1e on costs of %.0f and more; steps halved %d" % (
            sum(r["rose"] > 0.0 for r in mine), max(r["rose"] for r in mine), sum(r["summary"]["rises_within_tolerance"] for r in mine),
            max(r["summary"]["largest_rise"] for r in mine), min(r["summary"]["cost"] for r in mine), sum(r["summary"]["halvings"] for r in mine)))
        nudged = [n for r in mine for n in r["summary"]["nudges"]]
        if nudged:
            print("  rest states nudged, %d times in each of %d runs: the rule settled again in %d of %d, back to the same live segments in %d; "
                  "the costs after a nudge from %.6f to %.6f, against %.6f to %.6f at rest; the greatest fall below the cost at rest %.1e" % (
                      len(mine[0]["summary"]["nudges"]), len(mine), sum(n["stopped_because"] == "every segment inside the box is on the curve" for n in nudged),
                      len(nudged), sum(n["same_segments"] for n in nudged), min(n["cost"] for n in nudged), max(n["cost"] for n in nudged),
                      min(r["summary"]["cost"] for r in mine), max(r["summary"]["cost"] for r in mine), max(r["summary"]["nudge_fell"] for r in mine)))
        print("  runs stopped because every segment was on the curve: %d of %d; a segment at the floor wanting to grow, at most %.1e; at the cap wanting to shrink, at most %.1e" % (
            sum(r["summary"]["stopped_because"] == "every segment inside the box is on the curve" for r in mine), len(mine),
            max(r["summary"]["floor_wants_to_grow"] for r in mine), max(r["summary"]["cap_wants_to_shrink"] for r in mine)))
        print("  widths inside the box: least %.3f over all runs; the medians of the runs from %.3f to %.3f; greatest %.3f" % (
            min(r["summary"]["width_least"] for r in mine), min(r["summary"]["width_median"] for r in mine),
            max(r["summary"]["width_median"] for r in mine), max(r["summary"]["width_greatest"] for r in mine)))
        if clouds:
            print("  cloud: %d junctions, x from %.3f to %.3f and y from %.3f to %.3f" % (
                len(clouds), min(p[0] for p in clouds), max(p[0] for p in clouds), min(p[1] for p in clouds), max(p[1] for p in clouds)))
        print("  steps from %d to %d, seconds from %.2f to %.2f; one commit for all: %s" % (
            min(r["summary"]["steps"] for r in mine), max(r["summary"]["steps"] for r in mine),
            min(r["summary"]["seconds"] for r in mine), max(r["summary"]["seconds"] for r in mine),
            len(set(r["tag"]["code"]["commit"] for r in mine)) == 1))
    if passed:
        print()
        print("passed over, no tag: " + ", ".join(passed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
