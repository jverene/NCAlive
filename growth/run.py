"""Grow a network by the designed rule of Notes 04, and write the run.

    python3 -m growth.run SETTING LAYOUT SEED [--step 0.5] [--diagonals] [--run NAME] [--max-steps 5000]

The settings are plain and tube-like. The layouts are those of growth.lattice. The run goes to
results/growth/SETTING/LAYOUT/RUN, with its tag, its summary, its three tables and its cloud. If the cost
rose along the run beyond the tolerance of the tag, the run is not written. In the settings of rule.NUDGES
the rest state is then nudged and the rule taken on from there, and what each nudge came to is in the summary.

Example:  python3 -m growth.run tube-like twelve-drains 1
"""
import argparse
import os
import sys
import time

from growth import cloud, lattice, origin, rule

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def grow(name, layout_name, seed, diagonals=False, step=0.5, max_steps=5000):
    """Take the rule from a random start to a rest state. Returns the run, its trace, and the seconds taken."""
    setting = rule.Setting.named(name)
    lat = lattice.layout(layout_name, diagonals)
    growth = rule.Growth(lat, setting, rule.initial(lat, seed), step=step)
    rows = []
    started = time.time()
    growth.run(max_steps, 1e-8, rows)
    return growth, rows, time.time() - started


def nudge(growth, count, size, max_steps=5000):
    """Take the rule on from the rest state of a run after a nudge, count times. Returns, for each, the cost it
    came to, why it stopped, whether it came back to the same live segments, and whether its cost rose along
    the way beyond the tolerance of the run."""
    out = []
    for k in range(count):
        rows = []
        again = rule.Growth(growth.lattice, growth.setting, rule.nudged(growth.widths, growth.setting, size, rule.NUDGE_SEED + k),
                            step=growth.step_max)
        again.run(max_steps, 1e-8, rows)
        rows.append(again.row())
        out.append(dict(cost=again.cost, steps=again.steps, stopped_because=again.stopped,
                        same_segments=[u > growth.setting.floor for u in again.widths] == [u > growth.setting.floor for u in growth.widths],
                        rose=rose(rows, growth.rise_tol)))
    return out


def rose(rows, tolerance):
    """By how much the cost rose from one state to the next, beyond the tolerance. Nought when the run is sound."""
    return max([b[1] - a[1] - tolerance * max(1.0, abs(a[1])) for a, b in zip(rows, rows[1:])] + [0.0])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("setting", choices=sorted(rule.SETTINGS))
    parser.add_argument("layout", choices=sorted(lattice.LAYOUTS))
    parser.add_argument("seed", type=int)
    parser.add_argument("--step", type=float, default=0.5, help="the fraction of the way to the width each segment wants")
    parser.add_argument("--diagonals", action="store_true", help="join diagonal neighbours as well")
    parser.add_argument("--run", help="the name of the run, which is seed-N unless given")
    parser.add_argument("--max-steps", type=int, default=5000)
    args = parser.parse_args(argv)
    run = args.run or "seed-%d" % args.seed
    tag = origin.tag(args.setting, rule.Setting.named(args.setting), args.layout, args.seed, step=args.step,
                     max_steps=args.max_steps, diagonals=args.diagonals)
    growth, rows, seconds = grow(args.setting, args.layout, args.seed, args.diagonals, args.step, args.max_steps)
    rows.append(growth.row())
    if rose(rows, tag["rule"]["step halved while it would raise the cost by more than"]) > 0.0:
        print("the cost rose along the run, beyond the tolerance of its tag: the run is not written", file=sys.stderr)
        return 2
    plan = rule.NUDGES.get(args.setting)
    nudges = nudge(growth, plan["count"], plan["size"], args.max_steps) if plan else []
    try:
        path = origin.place(ROOT, args.setting, args.layout, run)
        summary = origin.write(path, tag, growth, rows, seconds, nudges)
    except ValueError as refused:
        print(refused, file=sys.stderr)
        return 2
    setting, name = growth.setting, "%s setting, %s, %s" % (args.setting, args.layout, run)
    with open(os.path.join(path, "cloud.svg"), "w", encoding="utf-8") as f:
        f.write(cloud.svg(summary["cloud"], setting.alpha, name, [
            "%d junctions; %d segments inside the box, %d at the floor, %d at the cap" % (
                summary["junctions"], summary["inside"], summary["at_floor"], summary["at_cap"]),
            "the simulated cloud, the predicted curve" + (", which is Murray's" if setting.alpha == cloud.MURRAY else ", and Murray's"),
            "grown by the designed rule of Notes 04, Proposition 13; seed %d" % args.seed]))
    print(os.path.relpath(path, ROOT))
    print("  stopped because %s, after %d steps and %.2f s" % (summary["stopped_because"], growth.steps, seconds))
    print("  cost %.6f at the start, %.6f at rest" % (summary["cost_at_start"], summary["cost"]))
    print("  %d segments inside the box, %d at the floor, %d at the cap" % (summary["inside"], summary["at_floor"], summary["at_cap"]))
    print("  kappa from %.9f to %.9f on the segments inside the box; predicted %.9f" % (
        summary["kappa_least"], summary["kappa_greatest"], summary["kappa"]))
    print("  %d junctions, %d ties, %d with a segment other than the widest as trunk by flows; largest residual %.2g" % (
        summary["junctions"], summary["ties"], summary["wrong_trunk"], summary["residual_worst"]))
    if nudges:
        print("  nudged %d times by %g: costs from %.6f to %.6f, against %.6f at rest; back to the same segments in %d of %d; the greatest fall below the cost at rest %.2g" % (
            len(nudges), plan["size"], min(n["cost"] for n in nudges), max(n["cost"] for n in nudges), summary["cost"],
            sum(n["same_segments"] for n in nudges), len(nudges), summary["nudge_fell"]))
    return 0 if summary["stopped_because"] == "every segment inside the box is on the curve" else 1


if __name__ == "__main__":
    raise SystemExit(main())
