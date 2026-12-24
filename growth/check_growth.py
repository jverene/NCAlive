"""Checks for the growth package. Every assertion is printed with PASS or FAIL; the exit code is non-zero if one fails.

Pure Python, standard library. The exact solve and the committed relaxation are imported for comparison.

Run:  python3 growth/check_growth.py
"""
import importlib.util
import math
import os
import random
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def committed(name):
    """A committed check script of the theory notes, loaded by path."""
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "theory", name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    from growth import lattice, flow, rule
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
        ("each drain's share times its least segment count from the feed, summed: 4 on the 3 by 4 lattice, by hand, and 3 with diagonals",
         grid.reach() == 4.0 and diagonal.reach() == 3.0),
        ("the same on the layouts, by hand: 13.75, 16.5, 14, 11 + 216/78 and 29 without diagonals; 11 and 23 with them",
         [lattice.layout(n, d).reach() for n, d in (("three-drains", False), ("two-corners", False), ("twelve-drains", False), ("graded-drains", False),
                                                    ("twenty-four-drains", False), ("twelve-drains", True), ("twenty-four-drains", True))]
         == [13.75, 16.5, 14.0, 11.0 + 216.0 / 78.0, 29.0, 11.0, 23.0]),
    ]

    # the relaxation against two committed solvers: the exact elimination of Notes 04 and the relaxation of Notes 03
    exact = committed("check_network_growth")
    notes_03 = committed("check_junctions")
    pos, edges, held = notes_03.random_network(random.Random(7))
    c = [rng.uniform(0.5, 2.0) for _ in edges]
    _, relaxed_q = notes_03.relax(edges, c, held)
    scale = max(abs(x) for x in relaxed_q)

    solver = flow.Solver(lattice.Lattice.from_edges(edges, fixed=held))
    solver.relax(c)
    mine = solver.flows(c)
    exact_q = [c[k] * x for k, x in enumerate(exact.Network(edges, {}, held).drops(c))]
    assertions += [
        ("with fixed pressures, the relaxation agrees with the committed relaxation of Notes 03 to 1e-9",
         max(abs(a - b) for a, b in zip(mine, relaxed_q)) / scale < 1e-9),
        ("and with the exact solve of Notes 04 to 1e-9", max(abs(a - b) for a, b in zip(mine, exact_q)) / scale < 1e-9),
        ("the held nodes kept their pressures", all(solver.pressure[i] == p for i, p in solver.held.items())),
    ]

    sources = {edges[-5][0]: 1.0, **{edges[-k][0]: -0.25 for k in range(1, 5)}}
    net = lattice.Lattice.from_edges(edges, sources=sources)
    exact_q = [c[k] * x for k, x in enumerate(exact.Network(edges, sources).drops(c))]
    scale = max(abs(x) for x in exact_q)
    solver = flow.Solver(net)
    solver.relax(c)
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

    # segments left out of the solve
    two = lattice.Lattice(2, 4, (0, 0), [((0, 3), 1.0)])
    c = [rng.uniform(0.5, 2.0) for _ in two.edges]
    dead = [3, 4, 5, 6, 7]                  # the bottom path, and the two rungs nearest the feed
    live = [k not in dead for k in range(len(c))]
    for k in dead:
        c[k] = 1e-7 * rng.uniform(0.5, 2.0)
    solver = flow.Solver(two)
    sweeps = solver.relax(c, live, dead_tol=1e-11)
    mine = solver.flows(c)
    exact_q = [c[k] * x for k, x in enumerate(exact.lattice(2, 4, (0, 0), [((0, 3), 1.0)]).drops(c, live))]
    scale = max(abs(x) for x in exact_q)
    harmonic = max(abs(solver.pressure[i] - sum(c[k] * solver.pressure[j] for k, j in two.inc[i]) / sum(c[k] for k, _ in two.inc[i]))
                   for i in (4, 5))
    assertions += [
        ("with every segment of one of two paths left out, the live flows agree with the exact solve of Notes 04 to 1e-9",
         max(abs(mine[k] - exact_q[k]) for k in range(len(c)) if live[k]) / scale < 1e-9),
        ("a segment left out, whose ends are both live, gets the flux that would cross it: the exact solve's to 1e-9",
         abs(mine[5] - exact_q[5]) / scale < 1e-9 and abs(mine[5]) > 0.0),
        ("a node reached only through segments left out gets the conductance-weighted mean of its neighbours, to 1e-9 when asked for 1e-11",
         harmonic < 1e-9),
        ("the solve took fewer than 2000 sweeps", sweeps < 2000),
    ]
    lone = lattice.Lattice(3, 4, (1, 0), [((0, 3), 0.5), ((2, 3), 0.5)])
    c = [rng.uniform(0.5, 2.0) for _ in lone.edges]
    live = [tuple(sorted(lone.edges[k])) not in {(0, 1), (0, 4)} for k in range(len(c))]      # the first node is joined to the rest by nothing live
    solver = flow.Solver(lone)
    sweeps = solver.relax(c, live)
    mine, exact_q = solver.flows(c), [c[k] * x for k, x in enumerate(exact.lattice(3, 4, (1, 0), [((0, 3), 0.5), ((2, 3), 0.5)]).drops(c, live))]
    scale = max(abs(x) for x in exact_q)
    assertions += [
        ("when the first node is joined to the rest by nothing live, the level is fixed elsewhere: the solve converges",
         sweeps < 2000),
        ("and the live flows still agree with the exact solve to 1e-9", max(abs(mine[k] - exact_q[k]) for k in range(len(c)) if live[k]) / scale < 1e-9),
        ("a drain that no live segment joins to the feed is refused",
         refused(lambda: flow.Solver(lattice.Lattice(1, 4, (0, 0), [((0, 3), 1.0)])).relax([0.5, 1e-7, 0.5], [True, False, True]), flow.Infeasible)),
        ("a live part with neither a source nor a held node carries no flow", loop_flows()),
        ("a solve that cannot converge in the sweeps allowed raises instead of returning",
         refused(lambda: flow.Solver(lattice.Lattice(6, 8, (3, 0), [((0, 7), 1.0)])).relax([0.5] * 82, max_sweeps=1), RuntimeError)),
    ]

    # the rule: against the committed functions of Notes 04, and the total cost as a Lyapunov function
    plain, tube = rule.Setting.named("plain"), rule.Setting.named("tube-like")
    rest = lambda s: (1.0 / s.kappa) ** (1.0 / s.alpha)
    assertions += [
        ("the plain setting predicts exponent 1 and kappa 1.25, so its cost coefficient is 0.78125",
         plain.alpha == 1.0 and plain.kappa == 1.25 and plain.lam == 0.78125),
        ("the tube-like setting predicts exponent 3 and kappa 1.953125", tube.alpha == 3.0 and abs(tube.kappa - 1.953125) < 1e-15),
        ("the least cost there could be is kappa times the reach of the lattice when the cost has the exponent of the conductance, 5 on the 3 by 4 lattice, and is not claimed otherwise",
         plain.least(grid) == 5.0 and tube.least(grid) == 0.0),
        ("in both, a segment carrying the whole inflow comes to rest at width 0.8, below the cap",
         abs(rest(plain) - 0.8) < 1e-12 and abs(rest(tube) - 0.8) < 1e-12),
        ("a segment at the floor changes the total cost by less than 1e-14, by its material or by the shunt it gives",
         all(max(s.material(s.floor), 0.5 * s.floor ** s.gamma * s.kappa ** 2) < 1e-14 for s in (plain, tube))),
        ("a setting with a non-positive exponent is refused", refused(lambda: rule.Setting(0.0, 1.0, 1.0))),
        ("a setting with no name is refused", refused(lambda: rule.Setting.named("murray"))),
    ]

    net = exact.lattice(3, 4, (1, 0), [((0, 3), 0.5), ((2, 3), 0.5)])
    w = [rng.uniform(0.5, 0.9) for _ in grid.edges]
    q, s, f = exact.prescribed(w, net, plain.gamma, plain.beta, plain.lam)
    g = rule.Growth(grid, plain, w, step=0.01)
    assertions += [
        ("flows, signals and the total cost agree with the committed functions of Notes 04 to 1e-9",
         max(abs(a - b) for a, b in zip(g.flows, q)) / max(abs(x) for x in q) < 1e-9
         and max(abs(a - b) for a, b in zip(g.signals, s)) / max(abs(x) for x in s) < 1e-9
         and abs(g.cost - f) / abs(f) < 1e-9),
        ("initial widths outside the box are refused", refused(lambda: rule.Growth(grid, plain, [0.5] * 16 + [2.0]))),
    ]
    wanted = [(plain.gamma * x * x / (2.0 * plain.lam * plain.beta)) ** (1.0 / (plain.gamma + plain.beta)) for x in q]
    assertions.append(("the width each segment wants is where its own signal vanishes at its present flow",
                       max(abs(plain.signal(t, x)) for t, x in zip(wanted, q)) < 1e-9 * max(abs(x) for x in s)))
    for share in (1e-3, 0.1, 0.5):
        g = rule.Growth(grid, plain, w, step=share)
        before = g.cost
        g.advance()
        assertions.append(("one step taking each segment %g of the way to the width it wants lowers the total cost" % share, g.cost < before))
    g = rule.Growth(grid, plain, w, step=1e-3)
    before = g.cost
    g.advance()
    move = sum(x * (t - u) for x, t, u in zip(s, wanted, w))
    assertions.append(("a small step lowers the cost by the first-order amount, the signals times the moves, to one percent",
                       abs((before - g.cost) - 1e-3 * move) < 1e-2 * move))

    path = lattice.Lattice(1, 4, (0, 0), [((0, 3), 1.0)])
    unguarded = rule.Growth(path, plain, [0.75] * 3, step=5.0)
    trial = unguarded.solve([plain.clip(u + 5.0 * (t - u)) for u, t in zip(unguarded.widths, unguarded.wanted())])[2]
    g = rule.Growth(path, plain, [0.75] * 3, step=5.0)
    before = g.cost
    g.advance()
    assertions += [
        ("a step taking each segment five times the way to the width it wants would raise the cost: the guard has something to refuse",
         trial > before),
        ("the step is then halved until the cost does not rise", g.halvings >= 1 and g.cost <= before),
        ("and no width left the box", all(plain.floor <= u <= plain.cap for u in g.widths)),
    ]

    w0 = rule.initial(grid, 1)
    at_rest = {}
    for setting, name in ((plain, "plain"), (tube, "tube-like")):
        g = rule.Growth(grid, setting, w0, step=0.5)
        rows = []
        reason = g.run(5000, 1e-8, rows)
        rises, largest = g.rises, g.largest_rise
        inside, dead, capped = g.counts()
        at_rest[name] = g
        kappas = [abs(x) / u ** setting.alpha for u, x in zip(g.widths, g.flows) if setting.inside(u)]
        off = max([setting.signal(u, x) for u, x in zip(g.widths, g.flows) if u <= setting.floor] + [-1.0]) / (setting.lam * setting.beta)
        under = max([-setting.signal(u, x) for u, x in zip(g.widths, g.flows) if u >= setting.cap] + [-1.0]) / (setting.lam * setting.beta)
        assertions += [
            ("%s setting, 3 by 4 lattice: the rule settles, every segment inside the box on the curve to 1e-8" % name,
             reason == "every segment inside the box is on the curve" and g.off() <= 1e-8),
            ("%s setting: the total cost never rose along the run beyond 1e-12 relative, nor within it by more than round-off" % name,
             all(b[1] - a[1] <= 1e-12 * max(1.0, abs(a[1])) for a, b in zip(rows, rows[1:])) and largest <= 1e-14 * abs(g.cost)),
            ("%s setting: every segment inside the box is on the one curve, to 1e-7 relative" % name,
             inside > 0 and max(abs(k - setting.kappa) for k in kappas) < 1e-7 * setting.kappa),
            ("%s setting: nothing at the floor wants to grow and nothing at the cap wants to shrink" % name, off <= 1e-6 and under <= 1e-6),
        ]
    settled = exact.settle(net, plain.gamma, plain.beta, plain.lam, w0)
    # the measurement: on a tree built to lie on the curve
    from growth import measure
    for setting, name in ((plain, "plain"), (tube, "tube-like")):
        trunk = 0.8                                   # it carries the whole inflow, so it is the width each setting was built for
        children = [trunk * share ** (1.0 / setting.alpha) for share in (0.6, 0.4)]
        tree = lattice.Lattice.from_edges([(0, 1), (1, 2), (1, 3)], sources={0: 1.0, 2: -0.6, 3: -0.4})
        m = measure.measure(rule.Growth(tree, setting, [trunk] + children, step=0.5))
        assertions += [
            ("%s: on a tree built to lie on the curve, kappa_e equals kappa on every segment, to 1e-12" % name,
             m["inside"] == 3 and max(abs(m["kappa_least"] - setting.kappa), abs(m["kappa_greatest"] - setting.kappa)) < 1e-12 * setting.kappa),
            ("%s: its junction is found, the widest segment is the one the flows name as trunk, there is no tie, and the residual is below 1e-12" % name,
             m["junctions"] == 1 and m["wrong_trunk"] == 0 and m["ties"] == 0 and m["residual_worst"] < 1e-12),
            ("%s: the widths inside the box are reported least, middle and greatest" % name,
             (m["width_least"], m["width_median"], m["width_greatest"]) == tuple(sorted([trunk] + children))),
            ("%s: its point of the plane has the smaller child on x and the larger on y, as in Notes 03" % name,
             m["cloud"] == [[sorted(c / trunk for c in children)[0], sorted(c / trunk for c in children)[1]]] and m["cloud"][0][0] < m["cloud"][0][1]),
        ]
        wider = measure.measure(rule.Growth(tree, setting, [trunk, children[0] * 1.01, children[1]], step=0.5))
        assertions.append(("%s: a child one percent too wide shows: kappa spreads by more than one percent and the residual leaves zero" % name,
                           wider["kappa_spread"] > 0.009 and wider["residual_worst"] > 1e-3))
        smaller = measure.measure(rule.Growth(tree, setting, [trunk / 2.0] + children, step=0.5))
        assertions.append(("%s: when a child is wider than the segment the flows name as trunk, that is counted" % name, smaller["wrong_trunk"] == 1))
        level = measure.measure(rule.Growth(tree, setting, [trunk, trunk, 0.05], step=0.5))
        assertions.append(("%s: two segments of one width at a junction are a tie" % name, level["ties"] == 1))
        cross = lattice.Lattice.from_edges([(0, 1), (1, 2), (1, 3), (1, 4)], sources={0: 1.0, 2: -0.6, 3: -0.4})
        assertions += [
            ("%s: a fourth segment at the floor leaves the junction a junction" % name,
             measure.measure(rule.Growth(cross, setting, [trunk] + children + [setting.floor], step=0.5))["junctions"] == 1),
            ("%s: a fourth segment inside the box makes it none" % name,
             measure.measure(rule.Growth(cross, setting, [trunk] + children + [0.05], step=0.5))["junctions"] == 0),
        ]
    measured = {name: measure.measure(g) for name, g in at_rest.items()}
    assertions += [
        ("plain setting, 3 by 4 lattice at rest: five junctions, as in the table of Notes 04", measured["plain"]["junctions"] == 5),
        ("and its two interior nodes, where four segments meet, are counted apart and are not junctions", measured["plain"]["fourfold"] == 2),
        ("at rest, in both settings: at every junction the widest segment is the trunk by flows, and there is no tie",
         all(m["wrong_trunk"] == 0 and m["ties"] == 0 for m in measured.values())),
        ("at rest, in both settings: every junction lies on the curve, to 1e-8", all(m["residual_worst"] < 1e-8 for m in measured.values())),
        ("at rest, in both settings: nothing at the floor wants to grow and nothing at the cap wants to shrink",
         all(m["floor_wants_to_grow"] <= 1e-6 and m["cap_wants_to_shrink"] <= 1e-6 for m in measured.values())),
    ]

    # every segment stays live on this lattice, and the committed descent now leaves floor segments out as this does
    assertions.append(("plain setting: the cost at rest equals what the committed descent of Notes 04 finds, to 1e-9",
                       abs(at_rest["plain"].cost - settled["f"]) <= 1e-9 * abs(settled["f"])))
    assertions.append(("plain setting: and equals the least cost there could be, kappa times the reach of the lattice, to 1e-9 (Proposition 15)",
                       abs(at_rest["plain"].cost - plain.least(grid)) <= 1e-9))

    wide = lattice.Lattice(6, 8, (3, 0), [((0, 7), 0.25), ((3, 7), 0.5), ((5, 7), 0.25)])
    for setting, name in ((plain, "plain"), (tube, "tube-like")):
        g = rule.Growth(wide, setting, rule.initial(wide, 1), step=0.5)
        rows = []
        reason = g.run(150, 1e-8, rows)
        assertions += [
            ("%s setting, 6 by 8 lattice: the rule settles, in fewer than 2000 sweeps a step" % name,
             reason == "every segment inside the box is on the curve" and g.sweeps < 2000 * g.steps),
            ("%s setting, 6 by 8 lattice: and the total cost did not rise beyond 1e-12 relative" % name,
             all(b[1] - a[1] <= 1e-12 * max(1.0, abs(a[1])) for a, b in zip(rows, rows[1:]))),
        ]
        if name == "plain":
            assertions.append(("plain setting, 6 by 8 lattice: the cost at rest is the least cost there could be, to 1e-9 (Proposition 15)",
                               abs(g.cost - setting.least(wide)) <= 1e-9))
    assertions.append(("in the tube-like setting most of that lattice has died, so the solve is tested with dead segments",
                       g.counts()[1] > 40))

    # the nudges of a run, on the rest state of the tube-like setting on that lattice
    from growth import run as driver
    nudged = driver.nudge(g, 2, 0.05)
    moved = rule.nudged(g.widths, tube, 0.05, driver.rule.NUDGE_SEED)
    assertions += [
        ("the rest state in the tube-like setting is nudged twice, by 0.05 up or down at random on every segment, and the rule settles both times, with no rise of the cost",
         len(nudged) == 2 and all(n["stopped_because"] == "every segment inside the box is on the curve" and n["rose"] == 0.0 for n in nudged)),
        ("and comes back to the same live segments, at a cost no lower than the cost at rest beyond 1e-9",
         all(n["same_segments"] for n in nudged) and max(g.cost - n["cost"] for n in nudged) < 1e-9),
        ("a nudge moves every segment by 0.05 unless the box stops it, keeps it in the box, and repeats from its seed",
         all(tube.floor <= u <= tube.cap and any(abs(u - v) < 1e-12 for v in (tube.clip(w + 0.05), tube.clip(w - 0.05)))
             for u, w in zip(moved, g.widths)) and moved == rule.nudged(g.widths, tube, 0.05, driver.rule.NUDGE_SEED) and moved != g.widths),
    ]

    # the saddle of two parallel segments, in the tube-like setting. A start with its symmetry rests there at once,
    # on the curve: the stopping rule cannot tell it from a minimum. A nudge can.
    pair = lattice.Lattice.from_edges([(0, 1), (0, 1)], sources={0: 1.0, 1: -1.0})
    even = (0.5 / tube.kappa) ** (1.0 / tube.alpha)          # each carries half the inflow, on the curve
    saddle = rule.Growth(pair, tube, [even, even], step=0.5)
    take = lambda signs: rule.Growth(pair, tube, [tube.clip(even + sign * 0.05) for sign in signs], step=0.5)
    apart, together = [take((1, -1)), take((-1, 1))], [take((1, 1)), take((-1, -1))]
    for h in apart + together:
        h.run(1000, 1e-8)
    assertions += [
        ("two parallel segments started equal, in the tube-like setting, rest at once on the curve: at the saddle, which the stopping rule cannot see",
         saddle.off() < 1e-12 and saddle.run(100, 1e-8) == "every segment inside the box is on the curve" and saddle.steps == 0),
        ("nudged apart, they fall to one segment carrying everything, at a lower cost",
         all(h.cost < saddle.cost - 1e-6 and min(h.widths) == tube.floor and abs(max(h.widths) - 0.8) < 1e-6 for h in apart)),
        ("nudged together, they come back to the saddle",
         all(abs(h.cost - saddle.cost) < 1e-9 and abs(h.widths[0] - h.widths[1]) < 1e-9 for h in together)),
    ]

    # the lattice with diagonals, where segments at the floor next to the feed want to grow but lead nowhere
    slanted = lattice.layout("twelve-drains", diagonals=True)
    g = rule.Growth(slanted, plain, rule.initial(slanted, 1), step=0.5)
    rows = []
    reason = g.run(5000, 1e-8, rows)
    assertions.append(("plain setting, 12 by 12 lattice with diagonals: the rule settles, as it did not before a floor segment was asked what it would carry",
                       reason == "every segment inside the box is on the curve" and g.steps < 1000))
    assertions.append(("and although 229 of its 506 segments die, its cost at rest is still the least cost there could be, kappa times 11",
                       abs(g.cost - plain.least(slanted)) <= 1e-9 and plain.least(slanted) == 13.75))

    # the relaxation at that rest state against an exact solve of the same lattice with every segment live at its
    # conductance, the floor ones included: the regularised problem whose limit the relaxation computes. A plain
    # solve, before any floor segment is revived for its trial.
    solver = flow.Solver(slanted)
    c = [plain.conductance(u) for u in g.widths]
    solver.relax(c, [u > plain.floor for u in g.widths], 1e-14)
    drops = [x / y for x, y in zip(solver.flows(c), c)]
    truth, level = exact_drops(slanted, g.widths, plain)
    dead = [k for k, u in enumerate(g.widths) if u <= plain.floor]
    feed = next(v for v, share in slanted.sources.items() if share > 0.0)
    assertions += [
        ("plain setting, 12 by 12 lattice with diagonals, at rest: over every live segment the relaxation's drop is that of the exact solve, to 1e-12",
         max(abs(drops[k] - truth[k]) for k in range(len(c)) if k not in set(dead)) < 1e-12),
        ("and over every dead segment the interpolated drop is, to 3e-9 of the largest pressure: the tolerance the interpolation was given",
         level > 10.0 and max(abs(drops[k] - truth[k]) for k in dead) < 3e-9 * level),
        ("so the dead segments that want to grow are the same by both: the two hanging off the feed, which lead nowhere and are dead ends",
         [k for k in dead if abs(drops[k]) > plain.kappa] == [k for k in dead if abs(truth[k]) > plain.kappa]
         and g.dead_ends == 2 and all(feed in slanted.edges[k] for k in dead if abs(drops[k]) > plain.kappa)),
    ]

    # the mechanism, on a path with a fan of dead segments beside it: the one next to the feed wants to grow and
    # leads nowhere. By hand, the leaves take the mean of the node beside the feed and the drain, and that node
    # takes the mean of the feed and the three leaves, so it sits at 1.2 times the pressure of the drain, which
    # is 2 kappa below the feed: a drop of 1.2 kappa over the segment to it, above kappa.
    fan = lattice.Lattice.from_edges([(0, 1), (1, 2), (0, 3), (3, 4), (4, 2), (3, 5), (5, 2), (3, 6), (6, 2)], sources={0: 1.0, 2: -1.0})
    dead = [plain.floor] * 7
    solver = flow.Solver(fan)
    solver.relax([plain.conductance(u) for u in [0.8, 0.8] + dead], [True, True] + [False] * 7, 1e-14)
    interpolated = solver.pressure
    g = rule.Growth(fan, plain, [0.8, 0.8] + dead, step=0.5)
    assertions += [
        ("on a path with a fan of dead segments beside it, the pressure interpolated to the dead node beside the feed is 1.2 kappa below the feed, as found by hand",
         abs(interpolated[0] - interpolated[3] - 1.2 * plain.kappa) < 1e-7),
        ("so that segment is asked what it would carry: nothing, and it is counted as a dead end",
         g.dead_ends == 1 and g.flows[2] == 0.0 and g.signals[2] < 0.0),
        ("and the run is at rest at once, with that segment left at the floor",
         g.run(100, 1e-8) == "every segment inside the box is on the curve" and g.steps == 0 and g.widths[2] == plain.floor),
    ]
    # a live tendril carries exactly nothing, whatever its width: that is read from the graph, not from a pressure.
    # In the interpolation it shorts its ends, so its nodes sit at the pressure of the node it hangs from.
    g = rule.Growth(fan, plain, [0.8, 0.8, 0.5, 0.4] + [plain.floor] * 5, step=0.5)
    assertions.append(("a live segment that leads only to nodes without a source carries exactly nothing, and so does the one beyond it",
                       g.flows[2] == 0.0 and g.flows[3] == 0.0 and all(x < 0.0 for x in g.signals[2:4])))
    solver = flow.Solver(fan)
    solver.relax([plain.conductance(u) for u in g.widths], [u > plain.floor for u in g.widths], 1e-14)
    assertions.append(("the nodes of that tendril sit at the pressure of the node it hangs from",
                       solver.pressure[3] == solver.pressure[0] and solver.pressure[4] == solver.pressure[0]))

    # an island of live segments off the path, joined to it only by segments at the floor: it carries nothing and
    # is at one pressure, the mean of the two nodes it is joined to. The island is dying, at a width whose
    # conductance is a million times the floor's: interpolated through its own segments, that is so ill conditioned
    # that the sweep does not converge; shorted, it is one unknown.
    island = lattice.Lattice.from_edges([(0, 1), (1, 2), (3, 4), (4, 5), (5, 3), (1, 3), (4, 2)], sources={0: 1.0, 2: -1.0})
    solver = flow.Solver(island)
    widths = [0.8, 0.8, 1e-8, 1e-8, 1e-8, plain.floor, plain.floor]
    solver.relax([plain.conductance(u) for u in widths], [u > plain.floor for u in widths], 1e-14)
    p = solver.pressure
    assertions += [
        ("an island of dying segments off the path carries nothing, and is at one pressure: the mean of the nodes it is joined to",
         all(solver.flows([plain.conductance(u) for u in widths])[k] == 0.0 for k in (2, 3, 4))
         and p[3] == p[4] == p[5] and abs(p[3] - (p[1] + p[2]) / 2.0) < 1e-8),
        ("and its pressure is interpolated in few sweeps", solver.sweeps_done < 1000),
    ]

    # Proposition 16 of Notes 04: in a setting whose cost is of lower degree than its conductance, a tree at rest is
    # a strict local minimum. (a) The barrier before a dead chord. A path of four thin segments is on the curve, and
    # a chord between its ends is dead. Revived below kappa over the drop along the path, the chord costs more in
    # material than it saves in dissipation; revived well above that, it costs less.
    thin = 0.3
    inflow = tube.kappa * thin ** tube.alpha
    long_path = lattice.Lattice.from_edges([(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], sources={0: inflow, 4: -inflow})
    rest = rule.Growth(long_path, tube, [thin] * 4 + [tube.floor])
    barrier = math.sqrt(2.0 * tube.lam) / (4.0 * tube.kappa / thin)
    against = lambda w: rule.Growth(long_path, tube, [thin] * 4 + [w]).cost - rest.cost
    assertions += [
        ("a path of four thin segments on the curve, in the tube-like setting: a dead chord between its ends, revived to any width up to kappa over the drop, costs more than it saves",
         rest.off() < 1e-12 and all(against(barrier * k / 10.0) > 0.0 for k in range(1, 11))),
        ("and revived to three tenths it costs less than it saves: the barrier is there to be crossed",
         against(0.3) < 0.0 and barrier < 0.15),
    ]
    # (b) a rest state on a lattice, nudged by a smaller size than the runs use
    graded = lattice.layout("graded-drains")
    g = rule.Growth(graded, tube, rule.initial(graded, 4))
    g.run(5000, 1e-8)
    back, away = driver.nudge(g, 2, 0.02), driver.nudge(g, 2, 0.05)
    assertions += [
        ("the rest state of the tube-like setting on the graded lattice, seed 4, nudged by 0.02, comes back to its tree and its cost, both times",
         all(n["same_segments"] and abs(n["cost"] - g.cost) < 1e-9 for n in back)),
        ("and nudged by 0.05, the size of the runs, it leaves: both times it comes to rest in another tree at a cost lower by more than one",
         all(not n["same_segments"] and n["cost"] < g.cost - 1.0 and n["stopped_because"] == "every segment inside the box is on the curve" for n in away)),
    ]

    # the tag of a run, and its files
    import contextlib
    import io
    import json
    import re
    import shutil
    import subprocess
    import tempfile
    from growth import origin
    home = tempfile.mkdtemp()
    try:
        wide = lattice.layout("three-drains")
        g = rule.Growth(wide, plain, rule.initial(wide, 1), step=0.5)
        rows = []
        started = time.time()
        g.run(5000, 1e-8, rows)
        tag = origin.tag("plain", plain, "three-drains", 1)
        path = origin.place(home, "plain", "three-drains", "seed-1")
        summary = origin.write(path, tag, g, rows, time.time() - started)
        back, read_back = origin.read(path)
        edges = origin.table(path, "edges.csv")
        text = json.dumps(tag)
        assertions += [
            ("a tag says that its network is simulated, and names the setting, the layout, the seed, the code and the date",
             tag["origin"] == origin.SIMULATED and tag["setting"]["name"] == "plain" and tag["layout"]["name"] == "three-drains"
             and tag["start"]["seed"] == 1 and re.fullmatch(r"[0-9a-f]{40}", tag["code"]["commit"] or "") is not None
             and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", tag["date"]) is not None),
            ("and it holds no path of this machine", os.path.expanduser("~") not in text and os.sep not in text),
            ("the tag and the summary read back are the ones written, and the cost is the run's",
             back == tag and read_back == summary and summary["cost"] == g.cost),
            ("the segments table has a row for every segment, the junctions table one for every junction, and the trace one for every state",
             len(edges) == len(wide.edges) and len(origin.table(path, "junctions.csv")) == summary["junctions"]
             and len(origin.table(path, "trace.csv")) == g.steps + 1),
            ("in that run, in the plain setting, every segment stays inside the box", set(r["state"] for r in edges) == {"inside"}),
            ("the summary counts the dead ends at the floor", summary["dead_ends"] == 0),
            ("the code the tag names is the code the check runs in", origin.code() == tag["code"]),
            ("and it is the last commit that changed the package, read from the root of the repository as well as from the package",
             tag["code"]["commit"] == subprocess.run(["git", "log", "-1", "--format=%H", "--", "growth"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()),
            ("the summary says why the run stopped and what the run cost at the start",
             summary["stopped_because"] == "every segment inside the box is on the curve" and summary["cost_at_start"] == rows[0][1]),
            ("a run is not placed where a run already is", refused(lambda: origin.place(home, "plain", "three-drains", "seed-1"))),
            ("a run is not written without a tag that says it is simulated",
             refused(lambda: origin.write(os.path.join(home, "bare"), {"origin": "real"}, g, rows, 0.0))
             and refused(lambda: origin.write(os.path.join(home, "bare"), {}, g, rows, 0.0))),
            ("a folder without a tag is not a run",
             refused(lambda: origin.read(os.path.join(home, "bare"))) and refused(lambda: origin.read(home))),
            ("a tag for a layout that does not exist is refused", refused(lambda: origin.tag("plain", plain, "nowhere", 1))),
        ("every layout's drains take exactly the inflow, and its feed is not a drain",
         all(abs(sum(share for _, share in spec["drains"]) - 1.0) < 1e-12 and tuple(spec["feed"]) not in [tuple(cell) for cell, _ in spec["drains"]]
             for spec in lattice.LAYOUTS.values())),
        ("the shares of the graded layout rise from 1/78 to 12/78 along the edge",
         [round(share * 78.0) for _, share in lattice.LAYOUTS["graded-drains"]["drains"]] == list(range(1, 13))),
        ]
        # the figure and the command line
        import xml.etree.ElementTree as xml
        from growth import cloud, run as command, table
        tri = cloud.curve(3.0)
        figure = cloud.svg(summary["cloud"], summary["alpha"], "a title", ["a line"])
        xml.fromstring(figure)
        trace = [(0, 1.0, 1, 0, 0, 1.0), (1, 0.9, 1, 0, 0, 0.5), (2, 0.9 + 1e-13, 1, 0, 0, 0.5)]
        assertions += [
            ("the curve drawn is x^alpha + y^alpha = 1, from beside (0, 1) to beside (1, 0)",
             max(abs(x ** 3.0 + y ** 3.0 - 1.0) for x, y in tri) < 1e-12 and tri[0][0] < tri[-1][0] and 0.0 < tri[0][0] < 0.05 and tri[-1][0] > 0.95),
            ("a figure is well-formed XML, with one marker for each junction and its exponent in its text",
             xml.fromstring(figure) is not None and figure.count("<circle ") == summary["junctions"] and "x^%g + y^%g = 1" % (summary["alpha"], summary["alpha"]) in figure),
            ("the rise of the cost along a trace is found beyond the tolerance, and not below it",
             command.rose(trace, 1e-12) == 0.0 and command.rose(trace[1:] + [(3, 0.9 + 1e-9, 1, 0, 0, 0.5)], 1e-12) > 0.0),
        ]
        command.ROOT = home
        written = os.path.join(home, "results", "growth", "tube-like", "twelve-drains", "from-the-command-line")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            first = command.main(["tube-like", "twelve-drains", "1", "--run", "from-the-command-line"])
            again = command.main(["tube-like", "twelve-drains", "1", "--run", "from-the-command-line"])
        assertions += [
            ("the command line grows a run and writes it", first == 0 and origin.read(written)[1]["junctions"] > 0),
            ("a tube-like run is nudged twice from its rest state, and the rule settles both times",
             len(origin.read(written)[1]["nudges"]) == 2
             and all(n["stopped_because"] == "every segment inside the box is on the curve" for n in origin.read(written)[1]["nudges"])),
            ("and neither nudge finds a cost below the cost at rest, beyond 1e-9", origin.read(written)[1]["nudge_fell"] < 1e-9),
            ("and the tag says how rest states are nudged", "rest state nudged" in origin.read(written)[0]["rule"]),
            ("a plain run is not nudged, its setting being convex", summary["nudges"] == [] and summary["nudge_fell"] == 0.0),
            ("and writes its cloud beside it", os.path.exists(os.path.join(written, "cloud.svg"))),
            ("it does not write a run over a run that is there", again == 2),
            ("a folder without a tag is refused as a run to set beside the mesentery clouds", refused(lambda: cloud.beside(home))),
        ]
        os.makedirs(os.path.join(home, "results", "growth", "plain", "three-drains", "scratch"))
        found, passed = table.collect(home)
        table.ROOT = home
        shown = io.StringIO()
        with contextlib.redirect_stdout(shown):
            table.main([])
        lines = shown.getvalue().splitlines()
        assertions += [
            ("the table of runs reads the two tagged runs, and passes over a folder without a tag",
             sorted(r["run"] for r in found) == ["from-the-command-line", "seed-1"]
             and passed == [os.path.join("results", "growth", "plain", "three-drains", "scratch")]),
            ("and is written: a row for each run, a line for each setting and layout, one for each setting, and the folder passed over",
             sum("seed-1 " in l or "from-the-command-line " in l for l in lines) == 2
             and sum("runs. Costs at rest:" in l for l in lines) == 2
             and sum(l.startswith(("plain, ", "tube-like, ")) and "runs:" in l for l in lines) == 2
             and any(l.startswith("passed over, no tag: ") for l in lines)),
            ("a pattern picks the runs whose path holds it", [r["setting"] for r in table.collect(home, ("tube-like",))[0]] == ["tube-like"]),
            ("the cycles among the live segments are read from the table of segments: 121 on the whole 12 by 12 lattice, nought in the tube-like tree",
             [r["cycles"] for r in found] == [len(wide.edges) - len(wide.nodes) + 1, 0]),
            ("and the block of the tube-like setting says what the nudges came to", sum(l.startswith("  rest states nudged") for l in lines) == 1),
        ]
        if all(os.path.exists(os.path.join(cloud.ROOT, "data", "secomb-networks", name)) for name, _ in cloud.MESENTERY):
            counts = [len(cloud.real(name)) for name, _ in cloud.MESENTERY]
            beside = cloud.beside(written)
            xml.fromstring(beside)
            assertions += [
                ("the two mesentery clouds are read at run time: 327 and 131 junctions with trunks of 15 microns or wider, as in Notes 03",
                 counts == [327, 131]),
                ("a figure beside them is well-formed, and names both files and the run",
                 all(name in beside for name, _ in cloud.MESENTERY) and "junctions.csv" in beside and "from-the-command-line" in beside),
            ]
    finally:
        shutil.rmtree(home)

    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    return 0 if all(ok for _, ok in assertions) else 1


def exact_drops(lattice, widths, setting):
    """The pressure drop over every segment of a lattice with every segment live at its conductance, the ones
    at the floor included, solved exactly by the committed elimination: the regularised problem whose limit
    the relaxation computes. Returns the drops and the largest pressure."""
    module = committed("check_network_growth")
    c = [setting.conductance(u) for u in widths]
    n = len(lattice.nodes)
    a = [[0.0] * n for _ in range(n)]
    b = [0.0] * n
    for v in lattice.nodes:
        for k, u in lattice.inc[v]:
            a[v][v] += c[k]
            a[v][u] -= c[k]
        b[v] = lattice.sources.get(v, 0.0)
    feed = next(v for v, s in lattice.sources.items() if s > 0.0)
    a[feed], b[feed] = [0.0] * n, 0.0
    a[feed][feed] = 1.0
    p = module.solve(a, b)
    return [p[i] - p[j] for i, j in lattice.edges], max(abs(x) for x in p)


def refused(call, error=ValueError):
    try:
        call()
    except error:
        return True
    return False


def loop_flows():
    """A path with a feed and a drain, and beside it a live loop with neither."""
    from growth import flow, lattice
    loop = lattice.Lattice.from_edges([(0, 1), (1, 2), (3, 4), (4, 5), (5, 3)], sources={0: 1.0, 2: -1.0})
    solver = flow.Solver(loop)
    solver.relax([0.5] * 5)
    return max(abs(a - b) for a, b in zip(solver.flows([0.5] * 5), [1.0, 1.0, 0.0, 0.0, 0.0])) < 1e-9


if __name__ == "__main__":
    raise SystemExit(main())
