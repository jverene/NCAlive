#!/usr/bin/env python3
"""What the Secomb mesentery network files hold, read from the files rather than the web pages.

Run after `scripts/download.py secomb-networks`. The files are read as text only.
The assertions guard the facts that any later analysis relies on. The exit code is non-zero if one fails.

Run:  python3 -I scripts/inspect_secomb.py
"""
import collections
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NETWORKS = os.path.join(ROOT, "data", "secomb-networks")

NINE = "913-segment-network-5326404ccfb63684.txt"
FIVE = "546-segment-network-92a4a277645feabe.txt"
NINE_LENGTHS = "mesen90-9da0600123a90183.txt"


def segments_and_boundary(name):
    """Mesentery format. One row per segment: its number, the two end nodes and the diameter in
    microns. Then a list of boundary nodes, one number per line."""
    segments, boundary = [], []
    with open(os.path.join(NETWORKS, name), encoding="utf-8", errors="replace") as f:
        for line in f:
            t = line.split()
            if len(t) == 4 and all(x.replace(".", "", 1).isdigit() for x in t):
                segments.append((int(t[0]), int(t[1]), int(t[2]), float(t[3])))
            elif len(t) == 1 and t[0].isdigit():
                boundary.append(int(t[0]))
    return segments, boundary


def lengths(name):
    """The 1990 format: segment, name, node from, node to, diameter, length."""
    out = {}
    with open(os.path.join(NETWORKS, name), encoding="utf-8", errors="replace") as f:
        for line in f:
            t = line.split()
            if len(t) >= 6 and t[0].isdigit():
                out[int(t[0])] = float(t[5])
    return out


def structure(segments):
    """Node degrees, whether the graph is connected, and its cycle rank (segments minus nodes plus
    one, for a connected graph). A tree has rank zero. Each unit above that is one independent loop."""
    degree, neighbours = collections.Counter(), collections.defaultdict(set)
    for _, a, b, _ in segments:
        degree[a] += 1
        degree[b] += 1
        neighbours[a].add(b)
        neighbours[b].add(a)
    seen, stack = set(), [next(iter(degree))]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(neighbours[v])
    return degree, len(seen) == len(degree), len(segments) - len(degree) + 1


def report(name, segments, boundary):
    degree, connected, rank = structure(segments)
    diameters = sorted(s[3] for s in segments)
    leaves = sorted(v for v, d in degree.items() if d == 1)
    print("%s: %d segments, %d nodes, connected %s, cycle rank %d" % (name, len(segments), len(degree), connected, rank))
    print("  degree counts %s; boundary nodes listed %d" % (sorted(collections.Counter(degree.values()).items()), len(boundary)))
    print("  diameters %.1f to %.1f microns, %d distinct values" % (diameters[0], diameters[-1], len(set(diameters))))
    return dict(segments=len(segments), nodes=len(degree), connected=connected, rank=rank,
                degrees_ok=all(d in (1, 3) for d in degree.values()),
                boundary_is_leaves=sorted(boundary) == leaves, diameters=diameters)


def main():
    nine, boundary = segments_and_boundary(NINE)
    five, five_boundary = segments_and_boundary(FIVE)
    len90 = lengths(NINE_LENGTHS)
    a = report("913-segment network", nine, boundary)
    b = report("546-segment network", five, five_boundary)
    assertions = [
        ("the 913-segment file has 913 segments and 652 nodes, as its page states",
         a["segments"] == 913 and a["nodes"] == 652),
        ("both mesentery networks are connected", a["connected"] and b["connected"]),
        ("every node of the 913 network ends segments at a bifurcation or is a boundary", a["degrees_ok"]),
        ("the listed boundary nodes of each network are exactly its nodes of degree one",
         a["boundary_is_leaves"] and b["boundary_is_leaves"]),
        ("the 1990 file gives a length for every one of the 913 segments", all(s[0] in len90 for s in nine)),
        ("the 546-segment file has 546 segments", b["segments"] == 546),
        ("both mesentery networks contain loops", a["rank"] > 0 and b["rank"] > 0),
        ("the cycle rank of the 913 network is 262, the value first read on 2026-12-22", a["rank"] == 262),
    ]
    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    raise SystemExit(0 if all(ok for _, ok in assertions) else 1)


if __name__ == "__main__":
    main()
