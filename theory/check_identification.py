#!/usr/bin/env python3
"""Brute-force checks for NOTES-02-what-can-be-recovered.md

Synthetic vessel trees built with a known flow-radius law, in pure Python.
Each check tests one statement from the notes: flows recovered from radii,
the exponent identified by conservation, which junctions carry the information,
and how measurement noise turns into error.

The checks do not replace the proofs. They guard against a mis-stated formalisation.

Run:  python3 theory/check_identification.py
The exit code is non-zero if any assertion fails.
"""
import math
import random

ALPHA = 3.0        # true exponent of the flow-radius law
KAPPA = 1.0        # flows are q = KAPPA * r**ALPHA


def build_tree(rng, balance, spread, continue_prob=0.7, max_depth=6):
    """Random binary tree. Node 0 is the root (the source). flow[v] is the flow on the edge into v.
    balance is the mean share of flow going to the first child; spread is the half-width of that draw."""
    parent, children, flow, depth = {0: None}, {}, {0: 1.0}, {0: 0}
    frontier = [0]
    while frontier:
        v = frontier.pop()
        if depth[v] >= max_depth or rng.random() > continue_prob:
            children[v] = []
            continue
        p = min(0.98, max(0.02, rng.uniform(balance - spread, balance + spread)))
        a, b = 2 * v + 1, 2 * v + 2
        for child, frac in ((a, p), (b, 1.0 - p)):
            parent[child], flow[child], depth[child] = v, flow[v] * frac, depth[v] + 1
            frontier.append(child)
        children[v] = [a, b]
    return parent, children, flow


def build_tree_with_junctions(rng, balance, spread, min_junctions=3):
    while True:
        parent, children, flow = build_tree(rng, balance, spread)
        if len(junctions(children)) >= min_junctions:
            return parent, children, flow


def radii_from_flow(flow):
    return {v: (q / KAPPA) ** (1.0 / ALPHA) for v, q in flow.items()}


def junctions(children):
    return [v for v in children if len(children[v]) == 2]


def g(alpha, rp, ra, rb):
    """Junction residual in flow units: parent flow minus the sum of child flows, read from radii."""
    return rp ** alpha - ra ** alpha - rb ** alpha


def gn(alpha, rp, ra, rb):
    """Junction residual divided by the larger child's flow (ra is the larger child)."""
    return (rp / ra) ** alpha - 1.0 - (rb / ra) ** alpha


def bisect_root(fn, lo, hi, iters=200):
    flo = fn(lo)
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        fm = fn(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def golden_min(fn, lo, hi, iters=80):
    ratio = (math.sqrt(5.0) - 1.0) / 2.0
    x1, x2 = hi - ratio * (hi - lo), lo + ratio * (hi - lo)
    f1, f2 = fn(x1), fn(x2)
    for _ in range(iters):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - ratio * (hi - lo)
            f1 = fn(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + ratio * (hi - lo)
            f2 = fn(x2)
    return 0.5 * (lo + hi)


def estimate_alpha(r, js, children):
    """Least squares on the log residual of every junction: alpha ln rp - ln(ra**alpha + rb**alpha)."""
    def loss(alpha):
        return sum((alpha * math.log(r[v]) - math.log(r[a] ** alpha + r[b] ** alpha)) ** 2
                   for v in js for a, b in [children[v]])
    grid = [0.5 + 0.05 * i for i in range(111)]
    best = min(grid, key=loss)
    return golden_min(loss, best - 0.05, best + 0.05)


def binary_entropy(p):
    return -p * math.log(p) - (1.0 - p) * math.log(1.0 - p)


def sd(values):
    mean = sum(values) / len(values)
    return math.sqrt(sum((x - mean) ** 2 for x in values) / len(values))


def check_flows_from_radii():
    """Proposition 5: radii give the flows, and a measured total inflow fixes the scale."""
    rng = random.Random(1)
    worst_flow = worst_demand = 0.0
    for _ in range(20):
        parent, children, flow = build_tree_with_junctions(rng, 0.5, 0.3)
        r = radii_from_flow(flow)
        worst_flow = max(worst_flow, max(abs(r[v] ** ALPHA - flow[v]) for v in flow))
        leaves = [v for v in children if not children[v]]
        total_inflow = sum(flow[v] for v in leaves)
        kappa = total_inflow / sum(r[v] ** ALPHA for v in leaves)
        worst_demand = max(worst_demand, max(abs(kappa * r[v] ** ALPHA - flow[v]) for v in leaves))
    return dict(check="flows from radii", trees=20, worst_flow_error=worst_flow,
                worst_leaf_demand_error_with_total_inflow=worst_demand)


def check_exponent_identified():
    """Proposition 6: every junction residual crosses zero exactly once, at the true exponent."""
    rng = random.Random(2)
    grid = [0.2 + 0.01 * i for i in range(781)]          # includes 3.0
    junction_count = bad_roots = bad_crossings = 0
    most_flat = 0
    for _ in range(20):
        parent, children, flow = build_tree_with_junctions(rng, 0.5, 0.3, min_junctions=1)
        r = radii_from_flow(flow)
        js = junctions(children)
        for v in js:
            a, b = sorted(children[v], key=lambda c: -flow[c])      # a is the larger child
            signs = [gn(al, r[v], r[a], r[b]) > 0 for al in grid]
            if sum(1 for i in range(1, len(signs)) if signs[i] != signs[i - 1]) != 1:
                bad_crossings += 1
            root = bisect_root(lambda al: gn(al, r[v], r[a], r[b]), 0.2, 8.0)
            if abs(root - ALPHA) > 1e-7:
                bad_roots += 1
            junction_count += 1
        residual = [sum(abs(gn(al, r[v], r[max(children[v], key=lambda c: flow[c])],
                                r[min(children[v], key=lambda c: flow[c])])) for v in js) for al in grid]
        most_flat = max(most_flat, sum(1 for x in residual if x < 1e-9))
    return dict(check="exponent identified by conservation", junctions=junction_count,
                junctions_without_exactly_one_crossing=bad_crossings,
                junctions_with_root_away_from_truth=bad_roots,
                most_grid_points_with_near_zero_total_residual=most_flat)


def check_information_formula():
    """Proposition 7: the slope of the normalised junction residual at the truth is H(p) / (alpha p)."""
    rng = random.Random(3)
    worst_rel = 0.0
    count = 0
    for _ in range(20):
        parent, children, flow = build_tree_with_junctions(rng, 0.5, 0.3, min_junctions=1)
        r = radii_from_flow(flow)
        for v in junctions(children):
            a, b = sorted(children[v], key=lambda c: -flow[c])
            h = 1e-6
            numeric = (gn(ALPHA + h, r[v], r[a], r[b]) - gn(ALPHA - h, r[v], r[a], r[b])) / (2 * h)
            formula = binary_entropy(flow[a] / flow[v]) / (ALPHA * (flow[a] / flow[v]))
            worst_rel = max(worst_rel, abs(numeric - formula) / formula)
            count += 1
    return dict(check="information formula", junctions=count, worst_relative_error=worst_rel)


def check_exponent_error_formula():
    """Proposition 8: the spread of the exponent read from one junction under radius noise.
    Trials whose noisy residual has no zero in the search range are counted and left out of the sd."""
    sigma = 0.002
    out = []
    for p in (0.5, 0.8, 0.95, 0.99):
        rng = random.Random(int(p * 1000))
        errors = []
        no_root = narrower_parent = 0
        for _ in range(1500):
            rp, ra, rb = [(q / KAPPA) ** (1.0 / ALPHA) * math.exp(rng.gauss(0.0, sigma))
                          for q in (1.0, p, 1.0 - p)]
            if gn(0.2, rp, ra, rb) >= 0 or gn(8.0, rp, ra, rb) <= 0:
                no_root += 1                  # the residual keeps one sign over the whole range
                narrower_parent += rp <= ra   # then g < 0 for every alpha, so there is no exponent
                continue
            errors.append(bisect_root(lambda al: gn(al, rp, ra, rb), 0.2, 8.0) - ALPHA)
        predicted = ALPHA ** 2 * sigma * math.sqrt(1 + p * p + (1 - p) ** 2) / binary_entropy(p)
        out.append(dict(p=p, trials=len(errors), trials_without_a_root=no_root,
                        of_which_parent_no_wider_than_larger_child=narrower_parent,
                        sd_of_exponent_error=round(sd(errors), 5),
                        first_order_prediction=round(predicted, 5)))
    return dict(check="exponent error from one junction, radius log sd 0.002", rows=out)


def check_pooled():
    """Pooling junctions recovers the exponent (Proposition 8).
    Proposition 8 (a) is exact algebra, so the flow figures here are alpha times the drawn radius
    error by construction. Their sd checks the noise generator, not the proposition."""
    out = []
    for balance, spread, label in ((0.5, 0.1, "balanced"), (0.85, 0.05, "unbalanced")):
        for sigma in (0.01, 0.03, 0.1):
            rng = random.Random(int(balance * 1000) + int(sigma * 1000))
            errors, flow_log_errors = [], []
            for _ in range(60):
                parent, children, flow = build_tree_with_junctions(rng, balance, spread)
                r = {v: q ** (1.0 / ALPHA) * math.exp(rng.gauss(0.0, sigma)) for v, q in flow.items()}
                errors.append(estimate_alpha(r, junctions(children), children) - ALPHA)
                flow_log_errors += [ALPHA * math.log(r[v] / q ** (1.0 / ALPHA)) for v, q in flow.items()]
            out.append(dict(trees=label, radius_log_sd=sigma, exponent_rmse=round(math.sqrt(sd(errors) ** 2 + (sum(errors) / len(errors)) ** 2), 4),
                            flow_log_error_sd=round(sd(flow_log_errors), 4), alpha_times_radius_sd=round(ALPHA * sigma, 4)))
    return out


def check_absolute_noise():
    """Proposition 8: with absolute radius noise, large vessels give more reliable flows than small ones."""
    rng = random.Random(9)
    delta = 0.02
    groups = {"large": [], "small": []}
    for _ in range(60):
        parent, children, flow = build_tree_with_junctions(rng, 0.5, 0.3)
        for q in flow.values():
            r0 = q ** (1.0 / ALPHA)
            r = r0 + rng.gauss(0.0, delta)
            if r <= 0:
                continue
            if r0 >= 0.7:
                groups["large"].append(ALPHA * math.log(r / r0))
            elif 0.2 <= r0 <= 0.3:
                groups["small"].append(ALPHA * math.log(r / r0))
    return dict(check="absolute radius noise, sd 0.02", vessels=len(groups["large"]),
                flow_log_error_sd_large_vessels=round(sd(groups["large"]), 4),
                vessels_small=len(groups["small"]),
                flow_log_error_sd_small_vessels=round(sd(groups["small"]), 4))


def main():
    flows = check_flows_from_radii()
    expo = check_exponent_identified()
    info = check_information_formula()
    one_junction = check_exponent_error_formula()
    pooled = check_pooled()
    absolute = check_absolute_noise()
    for r in (flows, expo, info, one_junction, absolute):
        print(r)
    for r in pooled:
        print(r)
    by = {(r["trees"], r["radius_log_sd"]): r for r in pooled}
    assertions = [
        ("Prop 5: radii reproduce the flows", flows["worst_flow_error"] < 1e-9),
        ("Prop 5: total inflow fixes the scale of leaf demands", flows["worst_leaf_demand_error_with_total_inflow"] < 1e-9),
        ("Prop 6: every junction residual crosses zero exactly once",
         expo["junctions_without_exactly_one_crossing"] == 0),
        ("Prop 6: every junction root is the true exponent", expo["junctions_with_root_away_from_truth"] == 0),
        ("Prop 6: the total residual is near zero at exactly one grid point",
         expo["most_grid_points_with_near_zero_total_residual"] == 1),
        ("Prop 7: slope formula matches numerical differentiation", info["worst_relative_error"] < 1e-5),
        ("Prop 8: large vessels give more reliable flows than small ones under absolute noise",
         absolute["flow_log_error_sd_small_vessels"] > absolute["flow_log_error_sd_large_vessels"]),
    ]
    for row in one_junction["rows"]:
        ratio = row["sd_of_exponent_error"] / row["first_order_prediction"]
        assertions.append(("Prop 8: single-junction error is within 15%% of the first-order formula (p = %.2f, ratio %.2f)" % (row["p"], ratio),
                           0.85 <= ratio <= 1.15))
    for key, r in by.items():
        label, sigma = key
        ratio = r["flow_log_error_sd"] / (ALPHA * sigma)
        assertions.append(("Sanity, not a test of Proposition 8 (a): the drawn radius noise has the sd it was generated with (%s, sd %.2f, ratio %.2f)" % (label, sigma, ratio),
                           0.9 <= ratio <= 1.1))
    for sigma in (0.03, 0.1):
        assertions.append(("Prop 7 consequence: pooled exponent error is larger for unbalanced trees (sd %.2f)" % sigma,
                           by[("unbalanced", sigma)]["exponent_rmse"] > by[("balanced", sigma)]["exponent_rmse"]))
    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    raise SystemExit(0 if all(ok for _, ok in assertions) else 1)


if __name__ == "__main__":
    main()
