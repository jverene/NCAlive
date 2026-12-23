#!/usr/bin/env python3
"""Brute-force checks for NOTES-04-network-growth.md

Pure Python, standard library. Every linear system is solved exactly, by elimination.
  Proposition 13, prescribed flows: the rule is a gradient flow of dissipation plus cost; the plain setting
    is convex, and two parallel segments make a saddle in the tube-like setting; at a minimum every segment
    inside the box is on one curve, and the junction law holds where three such segments meet.
  Proposition 14, fixed pressures: the dissipation is concave in the conductances, and the rule climbs
    dissipation minus cost.
  Proposition 15, a setting whose cost has the exponent of its conductance: the cost at rest is kappa times
    the reach of the network, and the flow at rest is of least total flow.

Every assertion is printed with PASS or FAIL. The exit code is non-zero if one fails.

Run:  python3 theory/check_network_growth.py
"""
import importlib.util
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLOOR = 1e-14              # the smallest width; a segment at it is left out of the flow solve
CAP = 1.0                  # the largest width


def notes_03():
    """The committed check of Notes 03: random networks with loops, and a relaxation verified against them."""
    spec = importlib.util.spec_from_file_location("check_junctions", os.path.join(ROOT, "theory", "check_junctions.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Infeasible(Exception):
    """A state in which a source node has no live segment, or a system that elimination cannot solve."""


def solve(a, b):
    """Solve a x = b by Gaussian elimination with partial pivoting. Each row and column is first divided by
    the square root of its diagonal entry, so that very small conductances do not swamp the pivots."""
    n = len(b)
    scale = [1.0 / math.sqrt(row[i]) for i, row in enumerate(a)]
    m = [[a[i][j] * scale[i] * scale[j] for j in range(n)] + [b[i] * scale[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
        pivot = m[col][col]
        if pivot == 0.0:
            raise Infeasible("singular system")
        for r in range(col + 1, n):
            f = m[r][col] / pivot
            if f != 0.0:
                row, prow = m[r], m[col]
                for k in range(col, n + 1):
                    row[k] -= f * prow[k]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        row = m[r]
        x[r] = (row[n] - sum(row[k] * x[k] for k in range(r + 1, n))) / row[r]
    return [x[i] * scale[i] for i in range(n)]


class Network:
    """Segments with end nodes, source terms at nodes, and nodes held at a fixed pressure.
    Each part joined by live segments is solved on its own. Where no fixed pressure reaches a part, one node
    of it is the reference, at pressure zero."""

    def __init__(self, edges, sources=None, fixed=None):
        self.edges = [tuple(e) for e in edges]
        self.sources = dict(sources or {})
        self.inc = {}
        for k, (x, y) in enumerate(self.edges):
            self.inc.setdefault(x, []).append((k, y))
            self.inc.setdefault(y, []).append((k, x))
        self.nodes = sorted(self.inc)
        self.fixed = dict(fixed or {})
        self.free = [v for v in self.nodes if v not in self.fixed]

    def drops(self, conductance, live=None):
        """Pressure difference along each segment. Segments that are not live are left out of the solve.
        A part with neither a source nor a held node carries no flow, and its pressures are left at zero.
        A node reached only through segments that are not live gets the pressure interpolated to it through
        them, with the others as boundary."""
        live = [True] * len(self.edges) if live is None else live
        held = {v: p for v, p in self.fixed.items() if any(live[k] for k, _ in self.inc[v])}
        part, parts = {}, []
        for s in self.nodes:
            if s not in part:
                part[s] = len(parts)
                parts.append([s])
                stack = [s]
                while stack:
                    for k, o in self.inc[stack.pop()]:
                        if live[k] and o not in part:
                            part[o] = len(parts)
                            parts[-1].append(o)
                            stack.append(o)
        used = []
        for comp in parts:
            alive = any(live[k] for v in comp for k, _ in self.inc[v])
            source = [self.sources.get(v, 0.0) for v in comp]
            anchored = any(v in held for v in comp)
            if abs(sum(source)) > 1e-12 and not (alive and anchored):
                raise Infeasible("a source that no live segment joins to the sinks")
            free = [v for v in comp if v not in held]
            if alive and (anchored or any(source)):
                if not anchored and free:                 # the reference of a part that no held node reaches
                    held[next((v for v in free if self.sources.get(v, 0.0) > 0.0), free[0])] = 0.0
                    free = [v for v in free if v not in held]
                used += free
        where = {v: i for i, v in enumerate(used)}
        n = len(used)
        a = [[0.0] * n for _ in range(n)]
        b = [self.sources.get(v, 0.0) for v in used]
        for v in used:
            i = where[v]
            for k, o in self.inc[v]:
                if live[k]:
                    a[i][i] += conductance[k]
                    if o in where:
                        a[i][where[o]] -= conductance[k]
                    else:
                        b[i] += conductance[k] * held[o]
        p = dict.fromkeys(self.nodes, 0.0)
        p.update(held)
        p.update(zip(used, solve(a, b)))
        # the nodes reached only through segments that are not live: an exact solve among themselves
        rest = [v for v in self.free if not any(live[k] for k, _ in self.inc[v])] if (used or held) else []
        where = {v: i for i, v in enumerate(rest)}
        n = len(rest)
        a = [[0.0] * n for _ in range(n)]
        b = [0.0] * n
        for v in rest:
            i = where[v]
            for k, o in self.inc[v]:
                a[i][i] += conductance[k]
                if o in where:
                    a[i][where[o]] -= conductance[k]
                else:
                    b[i] += conductance[k] * p[o]
        p.update(zip(rest, solve(a, b)))
        return [p[x] - p[y] for x, y in self.edges]


def lattice(rows, cols, feed, drains):
    """A nearest-neighbour square lattice with a feed of unit inflow and drains with the given shares."""
    idx = lambda ij: ij[0] * cols + ij[1]
    edges = [(idx((i, j)), idx((i, j + 1))) for i in range(rows) for j in range(cols - 1)]
    edges += [(idx((i, j)), idx((i + 1, j))) for i in range(rows - 1) for j in range(cols)]
    sources = {idx(feed): 1.0}
    for ij, share in drains:
        sources[idx(ij)] = -share
    return Network(edges, sources)


def curve(gamma, beta, lam):
    """The exponent and the scale of Proposition 13."""
    return (gamma + beta) / 2.0, math.sqrt(2.0 * lam * beta / gamma)


def prescribed(w, net, gamma, beta, lam):
    """Flows, signals S_e and the total cost F, for prescribed flows.
    A segment at the floor is left out of the solve and out of the dissipation; its signal uses the flux that
    would cross it there, which changes the cost by less than 1e-14."""
    c = [u ** gamma for u in w]
    live = [u > FLOOR for u in w]
    drop = net.drops(c, live)
    q = [c[k] * drop[k] for k in range(len(c))]
    s = [gamma * q[k] * q[k] / (2.0 * w[k] ** (gamma + 1.0)) - lam * beta * w[k] ** (beta - 1.0) for k in range(len(w))]
    f = 0.5 * sum(x * x / y for x, y, on in zip(q, c, live) if on) + lam * sum(u ** beta for u in w)
    return q, s, f


def fixed(c, net, lam):
    """Dissipation D, dissipation minus cost G, and the signals T_e, for fixed pressures and a cost lam * c
    on every segment."""
    drop = net.drops(c)
    d = 0.5 * sum(c[k] * drop[k] * drop[k] for k in range(len(c)))
    return d, d - lam * sum(c), [x * x / 2.0 - lam for x in drop]


def in_box(w, gamma):
    return [min(max(u, FLOOR), CAP) for u in w]


def settle(net, gamma, beta, lam, start):
    """Take the rule to a minimum of the total cost on the box.
    First Euler steps along the rule, each halved until the cost falls. Then damped steps toward the width
    each segment would want at its present flow, which is exact in one step on a tree."""
    low = FLOOR
    w = in_box(start, gamma)
    q, s, f = prescribed(w, net, gamma, beta, lam)
    out = dict(f_start=f, refused=0, rule_steps=0, target_steps=0)

    def step(new):
        """Move to `new` if its cost is not above the present one. Returns whether it moved."""
        nonlocal w, q, s, f
        try:
            value = prescribed(new, net, gamma, beta, lam)[2]
        except Infeasible:
            value = math.inf
        if value > f + 1e-12 * abs(f):
            out["refused"] += 1
            return False
        w, f = new, value
        q, s, f = prescribed(w, net, gamma, beta, lam)
        return True

    def worst():
        """The largest relative deviation of kappa_e^2 from kappa^2 over the segments strictly inside the box:
        the signal over the scale of its material term."""
        return max([abs(g) / (lam * beta * w[e] ** (beta - 1.0)) for e, g in enumerate(s) if low < w[e] < CAP] + [0.0])

    def refine_step(new):
        """Near a minimum the change in the cost is below round-off. A step is then judged by the signal:
        it is taken if the largest signal inside the box falls and the cost stays within round-off."""
        nonlocal w, q, s, f
        before, saved = worst(), (w, q, s, f)
        try:
            qn, sn, fn = prescribed(new, net, gamma, beta, lam)
        except Infeasible:
            return False
        w, q, s, f = new, qn, sn, fn
        if worst() < before and fn <= saved[3] + 1e-12 * abs(saved[3]):
            return True
        w, q, s, f = saved
        return False

    tau = 0.05
    while out["rule_steps"] < 3000 and worst() > 1e-3:
        if step(in_box([u + tau * g for u, g in zip(w, s)], gamma)):
            tau = min(tau * 1.5, 0.2)
            out["rule_steps"] += 1
        else:
            tau *= 0.5
            if tau < 1e-12:
                break
    while out["target_steps"] < 3000 and worst() > 1e-12:
        target = [(gamma * x * x / (2.0 * lam * beta)) ** (1.0 / (gamma + beta)) if low < u < CAP or g > 0.0 else u
                  for x, u, g in zip(q, w, s)]             # dead segments that want to grow are given a target too
        if not step([min(max(u + (t - u), low), CAP) for u, t in zip(w, target)]):
            if not step([min(max(u + 0.01 * (t - u), low), CAP) for u, t in zip(w, target)]):
                if not refine_step([min(max(u + 0.01 * (t - u), low), CAP) for u, t in zip(w, target)]):
                    break
        out["target_steps"] += 1
    return dict(out, w=w, q=q, s=s, f=f, worst=worst())


def summarise(net, gamma, beta, lam, state):
    """What Propositions 9 and 13 say about a settled network, measured."""
    w, q, s = state["w"], state["q"], state["s"]
    low = FLOOR
    alpha, kappa = curve(gamma, beta, lam)
    inside = [e for e, u in enumerate(w) if low < u < CAP]
    dead = [e for e, u in enumerate(w) if u <= low]
    capped = [e for e, u in enumerate(w) if u >= CAP]
    ratios = [abs(q[e]) / w[e] ** alpha for e in inside]
    residual, wrong_trunk, ties, count = [], 0, 0, 0
    for v in net.nodes:
        if net.sources.get(v, 0.0) != 0.0:
            continue
        ks = [k for k, _ in net.inc[v] if w[k] > low]
        if len(ks) != 3 or any(w[k] >= CAP for k in ks):
            continue                         # a junction is exactly three segments, none of them at the cap
        r = sorted((w[k] for k in ks), reverse=True)
        x, y = r[2] / r[0], r[1] / r[0]
        into = {k: (q[k] if net.edges[k][1] == v else -q[k]) for k in ks}
        trunk = max(ks, key=lambda k: w[k])
        count += 1
        ties += r[0] - r[1] <= 1e-9 * r[0]
        wrong_trunk += not all(into[k] * into[trunk] < 0 for k in ks if k != trunk)
        residual.append(abs(x ** alpha + y ** alpha - 1.0))
    return dict(inside=len(inside), dead=len(dead), capped=len(capped),
                kappa_least=min(ratios) if ratios else 0.0, kappa_greatest=max(ratios) if ratios else 0.0, kappa=kappa,
                junctions=count, ties=int(ties), wrong_trunk=int(wrong_trunk),
                worst_residual=max(residual) if residual else 0.0,
                dead_wants_to_grow=max([s[e] for e in dead] + [0.0]) / (lam * beta * low ** (beta - 1.0)),
                capped_wants_to_shrink=max([-s[e] for e in capped] + [0.0]) / (lam * beta * CAP ** (beta - 1.0)))


def reach(net):
    """Proposition 15. Each drain's share times the least number of segments from the feed to it, summed."""
    feed = next(v for v, s in net.sources.items() if s > 0.0)
    hops = {feed: 0}
    frontier = [feed]
    while frontier:
        near = []
        for v in frontier:
            for _, u in net.inc[v]:
                if u not in hops:
                    hops[u] = hops[v] + 1
                    near.append(u)
        frontier = near
    return sum(-s * hops[v] for v, s in net.sources.items() if s < 0.0)


def against_reach(net, rng, gamma, beta, lam, state, trials=40):
    """Proposition 15. The cost at rest against kappa times the reach of the network; the total flow at rest
    against the reach; and, over widths drawn at random, the least total flow of all the flows the rule sees,
    against the reach."""
    _, kappa = curve(gamma, beta, lam)
    far = reach(net)
    live = [u > FLOOR for u in state["w"]]
    least = min(sum(abs(x) for x in prescribed([rng.uniform(0.3, 1.0) for _ in net.edges], net, gamma, beta, lam)[0])
                for _ in range(trials))
    return dict(reach=far, least_cost=kappa * far, cost_gap=state["f"] - kappa * far,
                flow_gap=sum(abs(x) for x, on in zip(state["q"], live) if on) - far, least_flow_gap=least - far)


def gradient_flow(net, rng, gamma, beta, lam, trials=30):
    """Proposition 13, part 1. For random widths and a random direction: the derivative of the total cost
    along the direction; the part of it that passes through the change of the flows; the derivative at frozen
    flows; and whether one small step of the rule lowers the cost."""
    h = 1e-5
    gap = flow_part = scale = moved = 0.0
    lowered = 0
    for _ in range(trials):
        w = [rng.uniform(0.3, 1.2) for _ in net.edges]
        d = [rng.choice((-1.0, 1.0)) * rng.uniform(0.5, 1.5) for _ in net.edges]
        q, s, f = prescribed(w, net, gamma, beta, lam)
        plus = prescribed([u + h * e for u, e in zip(w, d)], net, gamma, beta, lam)
        minus = prescribed([u - h * e for u, e in zip(w, d)], net, gamma, beta, lam)
        frozen = -sum(g * e for g, e in zip(s, d))
        gap = max(gap, abs((plus[2] - minus[2]) / (2 * h) - frozen))
        scale = max(scale, abs(frozen))
        flow_part = max(flow_part, abs(sum(q[k] * (plus[0][k] - minus[0][k]) / (2 * h) / w[k] ** gamma
                                          for k in range(len(w)))))
        moved = max(moved, max(abs(plus[0][k] - minus[0][k]) / (2 * h) for k in range(len(w))))
        lowered += prescribed([u + 1e-3 * g for u, g in zip(w, s)], net, gamma, beta, lam)[2] < f
    return dict(slope_against_frozen=gap / scale, flow_part=flow_part / scale, flows_move=moved,
                steps_that_lowered_the_cost=lowered, trials=trials)


def parallel(gamma, beta, lam, flow):
    """Two segments joining the same two nodes, with a prescribed flow. The symmetric stationary point, its
    gradient, and its second derivative along the direction in which one grows while the other shrinks."""
    net = Network([(0, 1), (0, 1)], {0: flow, 1: -flow})
    alpha, kappa = curve(gamma, beta, lam)
    w = (flow / (2.0 * kappa)) ** (1.0 / alpha)
    _, s, f = prescribed([w, w], net, gamma, beta, lam)
    d = 1e-3 * w
    up = prescribed([w + d, w - d], net, gamma, beta, lam)[2]
    down = prescribed([w - d, w + d], net, gamma, beta, lam)[2]
    return dict(gamma=gamma, beta=beta, width=w, gradient=max(abs(g) for g in s) / (lam * beta),
                curvature=(up - 2.0 * f + down) / (d * d),
                predicted=2.0 * lam * beta * (beta - gamma) * w ** (beta - 2.0),
                scale=2.0 * lam * beta * w ** (beta - 2.0) * max(1.0, abs(beta - 1.0), abs(gamma - 1.0)),
                cost_falls_both_ways=up < f and down < f)


def main():
    rng = random.Random(11)
    notes = notes_03()
    pos, edges, held = notes.random_network(random.Random(7))
    feed, drains = edges[-5][0], [edges[-k][0] for k in range(1, 5)]
    loopy = Network(edges, {feed: 1.0, **{d: -0.25 for d in drains}})

    # the exact solve: against the committed relaxation with fixed pressures, and conservation with prescribed flows
    c = [rng.uniform(0.5, 2.0) for _ in edges]
    exact = [c[k] * x for k, x in enumerate(Network(edges, {}, held).drops(c))]
    _, relaxed = notes.relax(edges, c, held)
    solver_gap = max(abs(a - b) for a, b in zip(exact, relaxed)) / max(abs(x) for x in relaxed)
    q = [c[k] * x for k, x in enumerate(loopy.drops(c))]
    leak = max(abs(sum(q[k] * (1 if edges[k][0] == v else -1) for k, _ in loopy.inc[v]) - loopy.sources.get(v, 0.0))
               for v in loopy.nodes)      # flow out of the node minus flow into it, against its source term

    flow = {name: gradient_flow(loopy, rng, gamma, beta, lam)
            for name, gamma, beta, lam in (("plain", 1.0, 1.0, 0.3), ("tube-like", 4.0, 2.0, 4.0))}

    # convexity in the plain setting, and what two parallel segments do
    slack = []
    for _ in range(40):
        a = [rng.uniform(0.25, 1.0) for _ in edges]
        b = [rng.uniform(0.25, 1.0) for _ in edges]
        slack.append((prescribed(a, loopy, 1.0, 1.0, 0.3)[2] + prescribed(b, loopy, 1.0, 1.0, 0.3)[2]) / 2
                     - prescribed([(x + y) / 2 for x, y in zip(a, b)], loopy, 1.0, 1.0, 0.3)[2])
    convex = dict(worst_violation=-min(slack), strict_pairs=sum(x > 1e-12 for x in slack), pairs=len(slack))
    pairs = [parallel(gamma, beta, lam, 0.4)
             for gamma, beta, lam in ((1.0, 1.0, 0.3), (1.0, 2.0, 0.3), (2.0, 2.0, 0.3), (4.0, 2.0, 4.0))]

    # the rule taken to a minimum on lattices, from two starts each
    layouts = [("3 by 4, two drains", lattice(3, 4, (1, 0), [((0, 3), 0.5), ((2, 3), 0.5)])),
               ("4 by 6, two drains", lattice(4, 6, (2, 0), [((0, 5), 0.5), ((3, 5), 0.5)])),
               ("5 by 7, three drains", lattice(5, 7, (2, 0), [((0, 6), 0.25), ((2, 6), 0.5), ((4, 6), 0.25)]))]
    settings = [("plain", 1.0, 1.0, 1.0), ("plain, quadratic cost", 1.0, 2.0, 0.1), ("tube-like", 4.0, 2.0, 4.0)]
    settled = []
    for layout, net in layouts:
        for name, gamma, beta, lam in settings:
            runs = [settle(net, gamma, beta, lam, [rng.uniform(0.9, 1.0) for _ in net.edges]) for _ in range(2)]
            for state in runs:
                settled.append(dict(layout=layout, setting=name, f=state["f"], f_start=state["f_start"],
                                    rule_steps=state["rule_steps"], target_steps=state["target_steps"], worst=state["worst"],
                                    **summarise(net, gamma, beta, lam, state),
                                    **(against_reach(net, random.Random(15), gamma, beta, lam, state) if gamma == beta else {})))
            for r in settled[-2:]:
                r["gap_between_starts"] = max(abs(x - y) for x, y in zip(runs[0]["w"], runs[1]["w"]))

    # Proposition 14: concavity and the derivative with fixed pressures, small steps of the rule, and one tube
    net = Network(edges, {}, held)
    slack, raised = [], 0
    gap = scale = 0.0
    for _ in range(30):
        a = [rng.uniform(0.5, 2.0) for _ in edges]
        b = [rng.uniform(0.5, 2.0) for _ in edges]
        d = [rng.choice((-1.0, 1.0)) for _ in edges]
        da, _, _ = fixed(a, net, 0.0)
        db, _, _ = fixed(b, net, 0.0)
        slack.append(fixed([(x + y) / 2 for x, y in zip(a, b)], net, 0.0)[0] - (da + db) / 2)
        _, g0, t = fixed(a, net, 0.1)
        dp = fixed([x + 1e-5 * e for x, e in zip(a, d)], net, 0.1)[1]
        dq = fixed([x - 1e-5 * e for x, e in zip(a, d)], net, 0.1)[1]
        frozen = sum(x * y for x, y in zip(t, d))
        gap = max(gap, abs((dp - dq) / 2e-5 - frozen))
        scale = max(scale, abs(frozen))
        raised += fixed([x + 1e-3 * y for x, y in zip(a, t)], net, 0.1)[1] > g0
    concavity = dict(worst_violation=-min(slack), strict_pairs=sum(x > 1e-12 for x in slack),
                     slope_against_frozen=gap / scale, steps_that_raised_it=raised)

    tube = Network([(0, 1), (1, 2)], {}, {0: 1.0, 2: 0.0})
    resistor, lam = 1.0, 0.1
    c, tau, refused = [resistor, 0.5], 1.0, 0
    stationary = resistor * (1.0 / math.sqrt(2.0 * lam) - 1.0)
    for _ in range(4000):
        t = fixed(c, tube, lam)[2][1]
        if abs(t) < 1e-12:
            break
        new = [resistor, c[1] + tau * t]
        if fixed(new, tube, lam)[1] >= fixed(c, tube, lam)[1] - 1e-15:
            c, tau = new, min(tau * 1.5, 1.0)
        else:
            tau, refused = tau * 0.5, refused + 1
    series = dict(stationary=stationary, reached=c[1], refused=refused, drop=tube.drops(c)[1],
                  predicted_drop=math.sqrt(2.0 * lam))

    for item in (dict(solver_gap=solver_gap, leak=leak), *flow.values(), convex, *pairs,
                 dict(worst_violation=concavity["worst_violation"], strict_pairs=concavity["strict_pairs"],
                      slope_against_frozen=concavity["slope_against_frozen"], steps_that_raised_it=raised),
                 series, *settled):
        print(item)

    saddle = [p for p in pairs if (p["gamma"], p["beta"]) == (4.0, 2.0)][0]
    assertions = [
        ("the exact solve agrees with the committed relaxation on a network with loops and fixed pressures", solver_gap < 1e-9),
        ("the exact solve conserves the prescribed flow at every node", leak < 1e-12),
    ]
    for name, r in flow.items():
        assertions += [
            ("Prop 13, %s: the derivative of the total cost equals the derivative at frozen flows" % name, r["slope_against_frozen"] < 1e-6),
            ("Prop 13, %s: the part of the derivative that passes through the change of the flows vanishes" % name, r["flow_part"] < 1e-6),
            ("Prop 13, %s: the flows do change along the direction, so that test is not vacuous" % name, r["flows_move"] > 1e-3),
            ("Prop 13, %s: a small step of the rule lowers the total cost in every trial" % name, r["steps_that_lowered_the_cost"] == r["trials"]),
        ]
    assertions += [
        ("Prop 13: the plain setting is convex, no midpoint above the chord", convex["worst_violation"] < 1e-9),
        ("Prop 13: convexity is exercised, with midpoints strictly below the chord", convex["strict_pairs"] > 10),
    ]
    for p in pairs:
        assertions += [
            ("Prop 13: two parallel segments, gamma %g and beta %g: the symmetric point is stationary" % (p["gamma"], p["beta"]), p["gradient"] < 1e-9),
            ("Prop 13: two parallel segments, gamma %g and beta %g: its curvature along (1, -1) is 2 lam beta (beta - gamma) w^(beta - 2)" % (p["gamma"], p["beta"]),
             abs(p["curvature"] - p["predicted"]) < 1e-4 * p["scale"]),
        ]
    assertions += [
        ("Prop 13: in the tube-like setting the symmetric point is a saddle", saddle["curvature"] < 0 and saddle["cost_falls_both_ways"]),
    ]
    for r in settled:
        tag = "Prop 13, %s, %s" % (r["setting"], r["layout"])
        on_curve = (r["kappa_greatest"] - r["kappa_least"]) < 1e-8 * r["kappa"] \
            and r["kappa_least"] - 1e-8 * r["kappa"] <= r["kappa"] <= r["kappa_greatest"] + 1e-8 * r["kappa"]
        assertions += [
            (tag + ": the rule reached a stationary point inside the box", r["worst"] < 1e-9),
            (tag + ": every segment inside the box is on the one curve, with the predicted scale", on_curve),
            (tag + ": no segment at the floor wants to grow and none at the cap wants to shrink",
             r["dead_wants_to_grow"] < 1e-9 and r["capped_wants_to_shrink"] < 1e-9),
            (tag + ": at every junction the widest segment is the trunk, and there is no tie",
             r["wrong_trunk"] == 0 and r["ties"] == 0),
            (tag + ": every junction lies on the curve", r["worst_residual"] < 1e-8),
        ]
        if r["setting"] == "plain, quadratic cost":
            assertions.append((tag + ": both starts reach the same widths", r["gap_between_starts"] < 1e-6))
        if "reach" in r:
            assertions += [
                ("Prop 15, %s, %s: the cost at rest is kappa times each drain's share times its least segment count from the feed, to 1e-9"
                 % (r["setting"], r["layout"]), abs(r["cost_gap"]) < 1e-9),
                ("Prop 15, %s, %s: and the flow at rest is of least total flow, to 1e-9" % (r["setting"], r["layout"]), abs(r["flow_gap"]) < 1e-9),
                ("Prop 15, %s, %s: and of forty flows at random widths, none has a smaller total flow" % (r["setting"], r["layout"]),
                 r["least_flow_gap"] >= -1e-9),
            ]
    assertions += [
        ("Prop 13: junctions were formed, so the junction tests are not vacuous", sum(r["junctions"] for r in settled) >= 20),
        ("Prop 14: the dissipation is concave in the conductances, no midpoint below the chord", concavity["worst_violation"] < 1e-9),
        ("Prop 14: its derivative is half the squared pressure drop of each segment", concavity["slope_against_frozen"] < 1e-6),
        ("Prop 14: a small step of the rule raises dissipation minus cost in every trial", raised == 30),
        ("Prop 14: one tube in series with a fixed resistor: the rule climbs to the closed-form stationary point",
         abs(series["reached"] - series["stationary"]) < 1e-6 * series["stationary"]),
        ("Prop 14: and there the drop across the tube is sqrt(2 lam)", abs(series["drop"] - series["predicted_drop"]) < 1e-6),
    ]
    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    raise SystemExit(0 if all(ok for _, ok in assertions) else 1)


if __name__ == "__main__":
    main()
