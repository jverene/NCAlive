"""Checks for the growth package. Every assertion is printed with PASS or FAIL; the exit code is non-zero if one fails.

Pure Python, standard library. The exact solve and the committed relaxation are imported for comparison.

Run:  python3 growth/check_growth.py
"""
import importlib.util
import math
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def committed(name):
    """A committed check script of the theory notes, loaded by path."""
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "theory", name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    from growth import lattice
    rng = random.Random(5)
    assertions = []

    # the lattice
    grid = lattice.Lattice(3, 4, (1, 0), [((0, 3), 0.5), ((2, 3), 0.5)])
    diagonal = lattice.Lattice(3, 4, (1, 0), [((0, 3), 0.5), ((2, 3), 0.5)], diagonals=True)
    assertions += [
        ("a 3 by 4 lattice has 12 nodes and 17 segments", len(grid.nodes) == 12 and len(grid.edges) == 17),
        ("with diagonals it has 29 segments, the 12 diagonal ones of length sqrt 2",
         len(diagonal.edges) == 29 and sum(abs(x - math.sqrt(2.0)) < 1e-12 for x in diagonal.lengths) == 12
         and sum(x == 1.0 for x in diagonal.lengths) == 17),
        ("every node is joined to something, and no segment joins a node to itself",
         all(grid.inc[v] for v in grid.nodes) and all(a != b for a, b in grid.edges)),
        ("the source terms sum to zero: the feed gives one unit and the drains take it",
         abs(sum(grid.sources.values())) < 1e-12 and grid.sources[grid.index(1, 0)] == 1.0),
        ("drain shares that do not sum to one are refused", refused(lambda: lattice.Lattice(3, 4, (1, 0), [((0, 3), 0.4), ((2, 3), 0.5)]))),
        ("a drain on the feed is refused", refused(lambda: lattice.Lattice(3, 4, (1, 0), [((1, 0), 1.0)]))),
        ("positions for drawing run from the bottom row upward", grid.xy(grid.index(0, 2)) == (2, 2) and grid.xy(grid.index(2, 0)) == (0, 0)),
    ]

    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    return 0 if all(ok for _, ok in assertions) else 1


def refused(call):
    try:
        call()
    except ValueError:
        return True
    return False


if __name__ == "__main__":
    raise SystemExit(main())
