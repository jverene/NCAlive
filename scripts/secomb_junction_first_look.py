#!/usr/bin/env python3
"""First look at junction exponents in the Secomb mesentery networks, from diameters alone.

At each junction of three segments the widest segment is taken as the trunk, and the exponent
solved for is the one for which the trunk's diameter to that power equals the sum for the other
two. This is Proposition 6 of Notes 02 with a guess at the flow directions, which the loops in
these networks leave open. No flow solution is used.

Nothing here is a result. The numbers show what is in the files: the spread of per-junction
exponents by trunk size, the pooled least-squares exponent, and how many junctions fit a given
exponent to within 5%. Only the junction counts are asserted.

A junction whose two widest segments have the same diameter has no exponent under this rule and
is left out. The 913-segment file rounds diameters to 0.5 microns, so it has many of those.

Run:  python3 -I scripts/secomb_junction_first_look.py
"""
import collections
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NETWORKS = os.path.join(ROOT, "data", "secomb-networks")
TOP = 30.0                                   # exponents are searched up to here
CLASSES = ((25.0, float("inf"), "25 and over"), (15.0, 25.0, "15 to 25"),
           (10.0, 15.0, "10 to 15"), (0.0, 10.0, "under 10"))


def diameters(name):
    """Mesentery format. One row per segment: its number, the two end nodes and the diameter."""
    segments = []
    with open(os.path.join(NETWORKS, name), encoding="utf-8", errors="replace") as f:
        for line in f:
            t = line.split()
            if len(t) == 4 and all(x.replace(".", "", 1).isdigit() for x in t):
                segments.append((int(t[1]), int(t[2]), float(t[3])))
    return segments


def junctions(segments):
    """The diameters of the three segments at every node where three segments meet, largest first."""
    at = collections.defaultdict(list)
    for a, b, d in segments:
        at[a].append(d)
        at[b].append(d)
    return [sorted(ds, reverse=True) for ds in at.values() if len(ds) == 3]


def exponent(d1, d2, d3):
    """The exponent a with (d1/d2)^a = 1 + (d3/d2)^a, d1 the largest."""
    lo, hi = 1e-3, TOP
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if (d1 / d2) ** mid > 1.0 + (d3 / d2) ** mid:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def pooled(rows):
    """Least squares over the same junctions, on the residual divided by the second diameter's power."""
    grid = [0.2 + 0.02 * i for i in range(1491)]
    return min(grid, key=lambda a: sum(((d1 / d2) ** a - 1.0 - (d3 / d2) ** a) ** 2 for d1, d2, d3 in rows))


def within(rows, a, tol=0.05):
    """How many junctions fit a given exponent to within a relative tolerance."""
    return sum(1 for d1, d2, d3 in rows
               if abs((d1 / d2) ** a - 1.0 - (d3 / d2) ** a) < tol * (1.0 + (d3 / d2) ** a))


def median(values):
    values = sorted(values)
    return values[len(values) // 2]


def main():
    counts = []
    for name in ("913-segment-network-5326404ccfb63684.txt", "546-segment-network-92a4a277645feabe.txt"):
        js = junctions(diameters(name))
        rows = [j for j in js if j[0] > j[1]]
        counts.append((len(js), len(rows)))
        print("%s: %d junctions, %d with one widest segment, %d with two tied widest" % (name, len(js), len(rows), len(js) - len(rows)))
        for low, high, label in CLASSES:
            sel = [j for j in rows if low <= j[0] < high]
            if sel:
                print("  trunk %s microns: n = %3d | median exponent %.2f | pooled %.2f | within 5%% of exponent 2: %d, of 2.5: %d, of 3: %d"
                      % (label, len(sel), median([exponent(*j) for j in sel]), pooled(sel),
                         within(sel, 2.0), within(sel, 2.5), within(sel, 3.0)))
    expected = [(587, 429), (352, 350)]       # junctions, and those with one widest segment; read 2026-12-22
    if counts != expected:
        raise SystemExit("junction counts %s differ from %s" % (counts, expected))
    print("First look only. Flow directions are guessed, so these are not results.")


if __name__ == "__main__":
    main()
