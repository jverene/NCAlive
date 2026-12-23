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

    # the relaxation against two committed solvers: the exact elimination of Notes 04 and the relaxation of Notes 03
    from growth import flow
    exact = committed("check_network_growth")
    notes_03 = committed("check_junctions")
    pos, edges, held = notes_03.random_network(random.Random(7))
    c = [rng.uniform(0.5, 2.0) for _ in edges]
    _, relaxed_q = notes_03.relax(edges, c, held)
    scale = max(abs(x) for x in relaxed_q)

    solver = flow.Solver(lattice.Lattice.from_edges(edges, fixed=held))
    sweeps = solver.relax(c)
    mine = solver.flows(c)
    exact_q = [c[k] * x for k, x in enumerate(exact.Network(edges, {}, held).drops(c))]
    assertions += [
        ("with fixed pressures, the relaxation agrees with the committed relaxation of Notes 03 to 1e-9",
         max(abs(a - b) for a, b in zip(mine, relaxed_q)) / scale < 1e-9),
        ("and with the exact solve of Notes 04 to 1e-9", max(abs(a - b) for a, b in zip(mine, exact_q)) / scale < 1e-9),
        ("the held nodes kept their pressures", all(solver.pressure[v] == held[v] for v in held)),
    ]

    sources = {edges[-5][0]: 1.0, **{edges[-k][0]: -0.25 for k in range(1, 5)}}
    net = lattice.Lattice.from_edges(edges, sources=sources)
    exact_q = [c[k] * x for k, x in enumerate(exact.Network(edges, sources).drops(c))]
    scale = max(abs(x) for x in exact_q)
    solver = flow.Solver(net)
    sweeps = solver.relax(c)
    mine = solver.flows(c)
    balance = max(abs(sum(mine[k] * (1 if net.edges[k][0] == v else -1) for k, _ in net.inc[v]) - sources.get(v, 0.0))
                  for v in net.nodes)                     # flow out of the node minus flow into it, against its source term
    assertions += [
        ("with prescribed flows, the relaxation agrees with the exact solve to 1e-9",
         max(abs(a - b) for a, b in zip(mine, exact_q)) / scale < 1e-9),
        ("and conserves flow at every node to 1e-10", balance < 1e-10),
    ]

    cold_solver, warm_solver = flow.Solver(net), flow.Solver(net)
    cold = cold_solver.relax(c)
    warm_solver.relax(c)
    nudged = [x * 1.01 for x in c]
    after = warm_solver.relax(nudged)
    assertions += [
        ("a warm start takes fewer sweeps after a one percent change than a cold start does", after < cold),
        ("an over-relaxation factor outside [1, 2) is refused", refused(lambda: flow.Solver(net, omega=2.5))),
        ("a node held at a fixed pressure and given a source term is refused",
         refused(lambda: lattice.Lattice.from_edges(edges, sources={next(iter(held)): 1.0}, fixed=held))),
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
