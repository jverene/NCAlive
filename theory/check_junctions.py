#!/usr/bin/env python3
"""Brute-force checks for NOTES-03-junctions-and-growth-signals.md

Pure Python, four groups:
  flows in a network with loops, found by relaxing nodal pressures (minimum dissipation);
  the junction law read without directions (Proposition 9) and the plane (Proposition 10);
  what a growth rule implies for the exponent (Proposition 12);
  the two Secomb mesentery networks.

Every assertion is printed with PASS or FAIL. The exit code is non-zero if one fails.

Run:  python3 theory/check_junctions.py
"""
import collections
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NETWORKS = os.path.join(ROOT, "data", "secomb-networks")
MURRAY_Y = 2.0 ** (-1.0 / 3.0)             # the least width a Murray trunk keeps
NINE = "913-segment-network-5326404ccfb63684.txt"
FIVE = "546-segment-network-92a4a277645feabe.txt"


def adjacency(edges):
    inc = collections.defaultdict(list)
    for k, (a, b) in enumerate(edges):
        inc[a].append((k, b))
        inc[b].append((k, a))
    return inc


def random_network(rng, nodes=40):
    """Points in the unit square joined within a distance, plus a feed node and four drain nodes.
    Returns the edges and the fixed pressures, feed at 1 and drains at 0."""
    radius = 0.15
    while True:
        pos = [(rng.random(), rng.random()) for _ in range(nodes)]
        edges = [(i, j) for i in range(nodes) for j in range(i + 1, nodes)
                 if math.dist(pos[i], pos[j]) < radius]
        inc, seen, stack = adjacency(edges), set(), [0]
        while stack:
            v = stack.pop()
            if v not in seen:
                seen.add(v)
                stack.extend(w for _, w in inc[v])
        if len(seen) == nodes and any(len(inc[v]) == 3 for v in range(nodes)):
            break
        radius *= 1.1
    feed, drains = nodes, [nodes + 1 + k for k in range(4)]
    pos += [(0.5, 0.5)] * 5
    edges.append((feed, rng.randrange(nodes)))
    for d in drains:
        edges.append((d, rng.randrange(nodes)))
    return pos, edges, {feed: 1.0, **{d: 0.0 for d in drains}}


def relax(edges, conductance, fixed, omega=1.9, tol=1e-14, max_iter=200000):
    """Over-relaxed Gauss-Seidel on nodal pressures. Each free node moves toward the
    conductance-weighted mean of its neighbours. At the fixed point the net flow is zero
    at every free node."""
    inc = adjacency(edges)
    nodes = [n for n in inc]
    p = dict(fixed)
    for n in nodes:
        p.setdefault(n, 0.5)
    for _ in range(max_iter):
        worst = 0.0
        for n in nodes:
            if n in fixed:
                continue
            total = sum(conductance[k] for k, _ in inc[n])
            new = sum(conductance[k] * p[o] for k, o in inc[n]) / total
            worst = max(worst, abs(new - p[n]))
            p[n] += omega * (new - p[n])
        if worst < tol:
            break
    return worst, [conductance[k] * (p[a] - p[b]) for k, (a, b) in enumerate(edges)]


def fundamental_cycles(edges):
    """One circulation per edge outside a spanning tree, as (edge, sign) pairs in traversal order."""
    inc = adjacency(edges)
    root = edges[0][0]
    up, queue = {root: None}, collections.deque([root])
    while queue:
        v = queue.popleft()
        for k, w in inc[v]:
            if w not in up:
                up[w] = (v, k, 1 if edges[k] == (w, v) else -1)   # sign of walking w -> v
                queue.append(w)

    def climb(v):
        steps = []
        while v != root:
            parent, k, s = up[v]
            steps.append((v, parent, k, s))
            v = parent
        return steps

    tree = {up[v][1] for v in up if v != root}
    cycles = []
    for k0, (a, b) in enumerate(edges):
        if k0 in tree:
            continue
        sa, sb = climb(a), climb(b)
        ancestors = {a} | {parent for _, parent, _, _ in sa}
        part, meet = [(k0, 1)], None
        for v, parent, k, s in sb:                                   # b up to the meeting node
            part.append((k, s))
            if parent in ancestors:
                meet = parent
                break
        down = []
        for v, parent, k, s in sa:                                   # a up to the meeting node
            if v == meet:
                break
            down.append((k, s))
        cycles.append(part + [(k, -s) for k, s in reversed(down)])  # and back down to a
    return cycles


def check_flows(rng):
    """On a network with loops: the relaxation conserves flow, the result minimises dissipation,
    and with radii read from the flows the widest segment is the trunk at every junction."""
    leak = 0.0
    raised = tried = junctions = bad_trunk = bad_sum = ties = unresolved = blind = 0
    for _ in range(20):
        pos, edges, fixed = random_network(rng)
        raw = [rng.uniform(3.0, 20.0) ** 4 / math.dist(pos[a], pos[b]) for a, b in edges]
        conductance = [x / max(raw) for x in raw]          # scale-free, so flow accuracy follows the pressure tolerance
        worst, q = relax(edges, conductance, fixed)
        scale = max(abs(x) for x in q)
        inc, net = adjacency(edges), collections.defaultdict(float)
        for k, (a, b) in enumerate(edges):
            net[a] += q[k]
            net[b] -= q[k]
        leak = max(leak, worst, max(abs(net[n]) for n in inc if n not in fixed) / scale)
        for cycle in fundamental_cycles(edges):
            for delta in (1e-3, -1e-3):                     # change in dissipation, written so that it cannot cancel away
                tried += 1
                raised += sum((2.0 * q[k] * s * delta + delta * delta) / (2.0 * conductance[k])
                              for k, s in cycle) > 0.0
        alpha = 2.7
        r = [(abs(x)) ** (1.0 / alpha) for x in q]
        for n in inc:
            if n in fixed or len(inc[n]) != 3:
                continue
            ks = [k for k, _ in inc[n]]
            if max(abs(q[k]) for k in ks) < 1e-2 * scale:    # flows too small for double precision to resolve to 1 in 1e8
                unresolved += 1
                continue
            if min(abs(q[k]) for k in ks) < 1e-9 * scale:    # a blind end carries no flow, so it has no radius under the law
                blind += 1
                continue
            into = {k: (q[k] if edges[k][1] == n else -q[k]) for k in ks}      # flow towards n
            k1, k2, k3 = sorted(ks, key=lambda k: -r[k])
            junctions += 1
            ties += r[k1] <= r[k2]
            bad_trunk += not (into[k1] * into[k2] < 0 and into[k2] * into[k3] > 0)
            bad_sum += abs((r[k2] / r[k1]) ** alpha + (r[k3] / r[k1]) ** alpha - 1.0) > 1e-8
    return dict(check="loopy networks", junctions=junctions, circulations_tried=tried,
                circulations_that_raised_dissipation=raised, worst_leak=leak,
                junctions_with_a_tie=ties, junctions_where_the_widest_is_not_the_trunk=bad_trunk,
                junctions_off_the_curve=bad_sum, junctions_left_out_for_small_flows=unresolved,
                junctions_left_out_for_a_blind_end=blind)


def exponent_of(x, y):
    """The positive a with x^a + y^a = 1, which exists for x, y below 1."""
    lo, hi = 1e-6, 1e6
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        if x ** mid + y ** mid > 1.0:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


def check_plane(rng):
    """The bound of Proposition 10, its equality case, and that a tie has no exponent."""
    worst_gap = 0.0
    for _ in range(500):
        x, y = sorted((rng.random(), rng.random()))
        worst_gap = max(worst_gap, exponent_of(x, y) - math.log(2.0) / -math.log(y))
    equal = max(abs(exponent_of(v, v) - math.log(2.0) / -math.log(v)) for v in (0.2, 0.5, 0.79, 0.95))
    tied = min(x ** a + 1.0 for x in (0.3, 0.7, 0.99) for a in (0.1, 1.0, 3.0, 10.0))   # a tie has y = 1
    murray = MURRAY_Y ** 3 + MURRAY_Y ** 3
    return dict(check="plane", worst_excess_over_the_bound=worst_gap, worst_gap_at_equality=equal,
                smallest_sum_for_a_tie=tied, murray_curve_at_y_equals=round(murray, 12))


def settle(rule, q, r=5.0, dt=0.01, steps=200000):
    """Euler steps of dr/dt = r H(q, r) until H is negligible. Returns (radius, |H| at the end)."""
    for _ in range(steps):
        h = rule(q, r)
        if abs(h) < 1e-13:
            break
        r *= 1.0 + h * dt
    return r, abs(h)


def local_exponent(rule, q, r, h=1e-6):
    """- (r dH/dr) / (q dH/q) at a point, by central differences."""
    hr = (rule(q, r * (1 + h)) - rule(q, r * (1 - h))) / (2 * h * r)
    hq = (rule(q * (1 + h), r) - rule(q * (1 - h), r)) / (2 * h * q)
    return -(r * hr) / (q * hq)


def check_growth():
    """The exponent a growth rule produces, against the formula of Proposition 12."""
    rows = []
    flows = (0.5, 1.0, 2.0, 4.0)
    rules = [("shear set point", lambda q, r: math.log(q / (1.5 * r ** 3))),
             ("gradient of work, gamma 4, beta 2", None), ("gradient of work, gamma 4, beta 0.5", None)]
    for name, rule in rules:
        if rule is None:
            continue
        radii = [settle(rule, q)[0] for q in flows]
        slope = regression([math.log(q) for q in flows], [math.log(r) for r in radii])
        rows.append(dict(rule=name, exponent_from_equilibria=round(1.0 / slope, 6),
                         exponent_from_the_formula=round(local_exponent(rule, 1.0, settle(rule, 1.0)[0]), 6)))
    for gamma, beta in ((4.0, 2.0), (4.0, 0.5), (3.0, 1.0), (4.0, 1.0)):
        rule = lambda q, r, g=gamma, b=beta: -0.02 * (-g * q * q * r ** (-g - 1) / 2.0 + 3.0 * b * r ** (b - 1))
        radii = [settle(rule, q)[0] for q in flows]
        slope = regression([math.log(q) for q in flows], [math.log(r) for r in radii])
        rows.append(dict(rule="gradient of work, gamma %g, beta %g" % (gamma, beta),
                         exponent_from_equilibria=round(1.0 / slope, 6), formula=(gamma + beta) / 2,
                         exponent_by_local_formula=round(local_exponent(rule, 1.0, settle(rule, 1.0)[0]), 6)))
    no_cost = lambda q, r: 0.02 * 4.0 * q * q * r ** (-5.0)             # beta = 0: the gradient never vanishes
    r, h = settle(no_cost, 1.0, steps=20000)
    drift = lambda q, r: math.log(q / (r ** 3 * 1.5 * r ** 0.6))        # set point that grows with radius
    radii = [settle(drift, q)[0] for q in flows]
    rows.append(dict(rule="set point proportional to radius^0.6",
                     exponent_from_equilibria=round(1.0 / regression([math.log(q) for q in flows], [math.log(r) for r in radii]), 6),
                     exponent_by_local_formula=round(local_exponent(drift, 1.0, settle(drift, 1.0)[0]), 6)))
    return rows, dict(radius_after_20000_steps_with_no_cost=r, growth_signal_at_the_end=h)


def regression(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def secomb_junctions(name):
    inc = collections.defaultdict(list)
    with open(os.path.join(NETWORKS, name), encoding="utf-8", errors="replace") as f:
        for line in f:
            t = line.split()
            if len(t) == 4 and all(x.replace(".", "", 1).isdigit() for x in t):
                inc[int(t[1])].append(float(t[3]))
                inc[int(t[2])].append(float(t[3]))
    return [sorted(v, reverse=True) for v in inc.values() if len(v) == 3]


def median(values):
    values = sorted(values)
    return values[len(values) // 2]


def check_secomb(name, step):
    """The two mesentery networks as clouds in the triangle."""
    sd_abs = (step / 2.0) / math.sqrt(3.0)            # rounding of the diameter to the nearest step: its sd, in microns
    every = secomb_junctions(name)
    js = [r for r in every if r[0] >= 15.0]
    wide = [r for r in js if r[0] > r[1]]
    grid = [0.3 + 0.002 * i for i in range(2701)]
    ls = min(grid, key=lambda a: sum(((r[0] / r[1]) ** a - 1.0 - (r[2] / r[1]) ** a) ** 2 for r in wide) / len(wide))
    calibrated = []
    for r in js:
        x, y = r[2] / r[0], r[1] / r[0]
        var = ls * ls * sd_abs * sd_abs * (1.0 + y ** (2 * ls - 2) + x ** (2 * ls - 2)) / r[0] ** 2
        calibrated.append((1.0 - x ** ls - y ** ls) ** 2 / var)
    violation = [abs(1.0 - (r[1] / r[0]) ** 3 - (r[2] / r[0]) ** 3) for r in js]
    weights = []                                        # inverse-variance weights from Notes 02, Proposition 8, at a fixed exponent
    for r in wide:
        p, s = (r[1] / r[0]) ** 2.5, [sd_abs / x for x in r]
        weights.append(1.0 / ((2.5 / p) ** 2 * (s[0] ** 2 + s[1] ** 2) + (2.5 * (1 - p) / p) ** 2 * (s[2] ** 2 + s[1] ** 2)))
    weighted = min(grid, key=lambda a: sum(w * ((r[0] / r[1]) ** a - 1.0 - (r[2] / r[1]) ** a) ** 2 for w, r in zip(weights, wide)) / sum(weights))
    exps = [exponent_of(r[2] / r[0], r[1] / r[0]) for r in wide]
    centre = median(exps)
    share = min(grid, key=lambda a: sum((max(d ** a for d in r) / sum(d ** a for d in r) - 0.5) ** 2 for r in wide) / len(wide))
    bands, counts = {}, {}
    for low, high in ((0.9, 1.0), (0.75, 0.9), (0.55, 0.75)):
        sel = [r for r in wide if low <= r[1] / r[0] < high]
        if sel:
            e = [exponent_of(r[2] / r[0], r[1] / r[0]) for r in sel]
            bands["%.2f-%.2f" % (low, high)] = round(median([a / (math.log(2.0) / -math.log(r[1] / r[0])) for a, r in zip(e, sel)]), 2)
            tied = len(js) - len(wide) if high == 1.0 else 0     # a tie keeps the whole width, so it falls in the top band
            counts["%.2f-%.2f" % (low, high)] = (len(sel) + tied, tied, round(median(e), 2))
    return dict(check=name.split("-")[0] + " network, trunks 15 microns and over", junctions=len(js),
                exact_ties=len(js) - len(wide), least_squares_exponent=ls, inverse_variance_exponent=weighted,
                median_exponent_per_junction=round(centre, 2),
                robust_spread_of_that_exponent=round(1.4826 * median([abs(a - centre) for a in exps]), 2),
                exponent_leading_to_shares_nearest_a_half=share,
                by_trunk_retention_junctions_ties_median_exponent=counts,
                diameters_off_the_rounding_grid=sum(1 for r in every for d in r if abs(d / step - round(d / step)) > 1e-9),
                effective_junctions_under_those_weights=round(sum(weights) ** 2 / sum(w * w for w in weights)),
                median_exponent_over_the_identity_bound_by_trunk_retention=bands,
                mean_calibrated_residual=round(sum(calibrated) / len(calibrated), 1),
                junctions_where_a_murray_trunk_cannot_be=sum(1 for r in wide if r[1] / r[0] < MURRAY_Y),
                median_violation_reading_flows_from_radii_at_murray=round(median(violation), 3))


def main():
    rng = random.Random(7)
    flows = check_flows(rng)
    plane = check_plane(rng)
    growth, no_cost = check_growth()
    nine, five = check_secomb(NINE, 0.5), check_secomb(FIVE, 0.01)
    for item in (flows, plane, nine, five, no_cost):
        print(item)
    for row in growth:
        print(row)
    gradient_rows = [row for row in growth if "gradient" in row["rule"]]
    assertions = [
        ("Prop 9: the relaxed flows conserve flow at every free node", flows["worst_leak"] < 1e-9),
        ("Prop 9: the relaxation found the minimum of dissipation (every circulation raised it)",
         flows["circulations_tried"] > 0 and flows["circulations_that_raised_dissipation"] == flows["circulations_tried"]),
        ("Prop 9: the flow tests are not vacuous", flows["junctions"] >= 20),
        ("Prop 9: on loopy networks the widest segment is the trunk at every junction", flows["junctions_where_the_widest_is_not_the_trunk"] == 0),
        ("Prop 9: every junction carrying at least 1% of the largest flow lies on x^a + y^a = 1 to 1e-8", flows["junctions_off_the_curve"] == 0),
        ("Prop 9: no junction has a tie for the widest segment", flows["junctions_with_a_tie"] == 0),
        ("Prop 10: the exponent never exceeds ln2 / (-ln y)", plane["worst_excess_over_the_bound"] < 1e-6),
        ("Prop 10: with x = y the exponent equals the bound", plane["worst_gap_at_equality"] < 1e-6),
        ("Prop 10: a tie for the widest segment has no exponent (the sum stays above 1)", plane["smallest_sum_for_a_tie"] > 1.0),
        ("Prop 10: Murray's curve passes through the trunk keeping 2^(-1/3)", abs(plane["murray_curve_at_y_equals"] - 1.0) < 1e-9),
    ]
    by_name = {row["rule"]: row for row in growth}
    shear = by_name["shear set point"]
    assertions += [
        ("Prop 12: a shear set point gives exponent 3, from equilibria and from the formula",
         abs(shear["exponent_from_equilibria"] - 3.0) < 1e-4 and abs(shear["exponent_from_the_formula"] - 3.0) < 1e-4),
    ]
    for row in gradient_rows:
        assertions.append(("Prop 12: %s gives (gamma + beta)/2 = %.2f" % (row["rule"], row["formula"]),
                           abs(row["exponent_from_equilibria"] - row["formula"]) < 1e-3 and abs(row["exponent_by_local_formula"] - row["formula"]) < 1e-4))
    assertions += [
        ("Prop 12: with a cost of radius^0.5 the exponent is above 2", by_name["gradient of work, gamma 4, beta 0.5"]["exponent_from_equilibria"] > 2.0),
        ("Prop 12: with no cost term the radius never stops growing", no_cost["radius_after_20000_steps_with_no_cost"] > 1.1 and no_cost["growth_signal_at_the_end"] > 0),
        ("Prop 12: a set point growing as radius^0.6 moves the exponent to 3.6",
         abs(by_name["set point proportional to radius^0.6"]["exponent_from_equilibria"] - 3.6) < 1e-4),
    ]
    for net in (nine, five):
        assertions += [
            ("Secomb %s: most wide junctions break the single-exponent law by far more than rounding" % net["check"].split()[0],
             net["mean_calibrated_residual"] > 100.0),
            ("Secomb %s: some junctions sit where Murray's curve cannot go" % net["check"].split()[0],
             net["junctions_where_a_murray_trunk_cannot_be"] > 0.1 * (net["junctions"] - net["exact_ties"])),
            ("Secomb %s: flows read from radii at Murray's exponent miss conservation by 5 to 30 percent (median)" % net["check"].split()[0],
             0.05 < net["median_violation_reading_flows_from_radii_at_murray"] < 0.30),
            ("Secomb %s: every diameter is on the rounding grid its noise model assumes" % net["check"].split()[0],
             net["diameters_off_the_rounding_grid"] == 0),
        ]
    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    raise SystemExit(0 if all(ok for _, ok in assertions) else 1)


if __name__ == "__main__":
    main()
