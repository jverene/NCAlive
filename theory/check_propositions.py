#!/usr/bin/env python3
"""Brute-force checks for NOTES-01-nca-specific-propositions.md

A tiny neural cellular automaton with alive masking, in pure Python.
Each check builds random states, runs the rule, and tests one statement from the notes.
The checks do not replace the proofs. They guard against a mis-stated formalisation.

What this covers: Propositions 1, 2 and 3. Proposition 4 is algebra and is not simulated.
Every assertion is printed with PASS or FAIL, including the non-vacuity and control conditions.

Run:  python3 theory/check_propositions.py
The exit code is non-zero if any assertion fails.
"""
import math
import random

C = 3            # channels; channel 0 is alpha
THETA = 0.1      # alive threshold
N = 9            # grid width
ZERO = (0.0,) * C
CELLS = [(i, j) for i in range(N) for j in range(N)]


def clip(v):
    return min(1.0, max(0.0, v))


class Rule:
    """One shared local rule: a 3x3 patch (9 cells x C channels) -> C values."""

    def __init__(self, rng):
        self.W = [[rng.uniform(-0.4, 0.4) / 9.0 for _ in range(9 * C)] for _ in range(C)]
        # Upper bound on the sup-norm Lipschitz constant of the rule (tanh is 1-Lipschitz).
        self.lip = max(sum(abs(w) for w in row) for row in self.W)

    def __call__(self, patch):
        v = [x for cell in patch for x in cell]
        return tuple(math.tanh(sum(w * x for w, x in zip(row, v))) for row in self.W)


def nbrs(y, wrap):
    i, j = y
    if wrap:
        return [((i + di) % N, (j + dj) % N) for di in (-1, 0, 1) for dj in (-1, 0, 1)]
    return [(i + di, j + dj) for di in (-1, 0, 1) for dj in (-1, 0, 1)]


def at(X, z):
    return X.get(z, ZERO)          # zero padding outside the grid


def alive_max(X, y, wrap):
    return max(at(X, z)[0] for z in nbrs(y, wrap))


def live_set(X, wrap):
    return {y for y in CELLS if alive_max(X, y, wrap) > THETA}


def step(X, U, rule, wrap):
    Y = {}
    for y in CELLS:
        if alive_max(X, y, wrap) <= THETA:
            Y[y] = ZERO
        else:
            f = rule([at(X, z) for z in nbrs(y, wrap)])
            Y[y] = tuple(clip(a + U[y] * b) for a, b in zip(X[y], f))
    return Y


def blank():
    return {y: ZERO for y in CELLS}


def random_alpha(rng):
    r = rng.random()
    if r < 0.25:
        return rng.uniform(0.0, 0.08)            # dead
    if r < 0.60:
        return THETA + rng.uniform(-0.05, 0.05)  # near the threshold
    return rng.uniform(0.2, 1.0)                 # clearly alive


def random_state(rng, blobs, wrap):
    X = blank()
    for _ in range(blobs):
        i0, j0 = rng.randrange(N), rng.randrange(N)
        for di in range(3):
            for dj in range(3):
                y = ((i0 + di) % N, (j0 + dj) % N)
                X[y] = tuple([random_alpha(rng)] + [rng.uniform(0.0, 1.0) for _ in range(C - 1)])
    return X


def random_masks(rng):
    return {y: rng.randint(0, 1) for y in CELLS}


def shift(X, di, dj):
    return {((i + di) % N, (j + dj) % N): v for (i, j), v in X.items()}


def margin(X, wrap):
    """Distance of every cell's local alpha maximum from the alive threshold."""
    above = min((alive_max(X, y, wrap) - THETA for y in CELLS if alive_max(X, y, wrap) > THETA),
                default=1.0)
    below = min((THETA - alive_max(X, y, wrap) for y in CELLS if alive_max(X, y, wrap) <= THETA),
                default=1.0)
    return min(above, below)


def check_propagation(wrap):
    """Proposition 1: the difference set stays inside the cone intersected with live cells."""
    rng = random.Random(11 if wrap else 10)
    rule = Rule(rng)
    trials, T = 60, 6
    violations = steps_with_difference = barrier_steps = 0
    for _ in range(trials):
        X = random_state(rng, rng.randint(1, 3), wrap)
        Xp = dict(X)
        for _ in range(rng.randint(1, 2)):
            y = rng.choice(CELLS)
            Xp[y] = tuple([random_alpha(rng)] + [rng.uniform(0.0, 1.0) for _ in range(C - 1)])
        for _ in range(T):
            U = random_masks(rng)
            D = {y for y in CELLS if X[y] != Xp[y]}
            cone = {z for z in CELLS if any(w in D for w in nbrs(z, wrap))}
            live = live_set(X, wrap) | live_set(Xp, wrap)
            X, Xp = step(X, U, rule, wrap), step(Xp, U, rule, wrap)
            Dn = {y for y in CELLS if X[y] != Xp[y]}
            if D:
                steps_with_difference += 1
                if (cone & live) < cone:
                    barrier_steps += 1
            if not Dn <= (cone & live):
                violations += 1
    return dict(check="propagation (torus)" if wrap else "propagation (zero padding)",
                steps_with_a_difference=steps_with_difference, violations=violations,
                steps_where_live_cells_reduced_the_cone=barrier_steps)


def check_fragment_isolation():
    """Corollary of Proposition 1, distance case only: a perturbation in one fragment does not reach a distant one.
    Every cell of the distant region lies outside the plain radius-T cone, so this does not test the live-cell restriction."""
    rng = random.Random(20)
    rule = Rule(rng)
    T, trials = 3, 20
    bad = reached_anywhere = 0
    for _ in range(trials):
        X = blank()
        for (bi, bj) in ((0, 0), (7, 7)):
            for di in range(2):
                for dj in range(2):
                    X[(bi + di, bj + dj)] = (rng.uniform(0.8, 1.0),) * C
        Xp = dict(X)
        Xp[(0, 0)] = (0.3, 0.9, 0.1)       # perturb one cell of the first fragment
        for _ in range(T):
            U = random_masks(rng)
            X, Xp = step(X, U, rule, False), step(Xp, U, rule, False)
        far = {y for y in CELLS if y[0] >= 4 and y[1] >= 4}   # more than T cells from the perturbation
        D = {y for y in CELLS if X[y] != Xp[y]}
        if D:
            reached_anywhere += 1
        if D & far:
            bad += 1
    return dict(check="fragment isolation", runs=trials, runs_with_any_difference=reached_anywhere,
                violations=bad)


def check_covariance():
    """Proposition 2: with masks shifted along with the state, the outcome is exactly the shifted outcome."""
    rng = random.Random(30)
    rule = Rule(rng)
    T, trials = 3, 20
    max_err = 0.0
    differing_runs = 0
    for _ in range(trials):
        X = random_state(rng, 3, True)
        di, dj = rng.randrange(N), rng.randrange(N)
        masks = [random_masks(rng) for _ in range(T)]
        A, B, C_ = X, shift(X, di, dj), shift(X, di, dj)
        for t in range(T):
            A = step(A, masks[t], rule, True)
            B = step(B, shift(masks[t], di, dj), rule, True)
            C_ = step(C_, masks[t], rule, True)          # control: same masks, not shifted
        target = shift(A, di, dj)
        max_err = max(max_err, max(abs(a - b) for y in CELLS for a, b in zip(B[y], target[y])))
        if any(C_[y] != target[y] for y in CELLS):
            differing_runs += 1
    return dict(check="covariance on a torus", runs=trials,
                max_error_with_masks_shifted=max_err,
                control_runs_that_differed_with_unshifted_masks=differing_runs)


def check_margin():
    """Proposition 3: sub-margin changes keep the live pattern; a constructed crossing flips the target cell."""
    rng = random.Random(40)
    trials = 300
    sub_bad = flipped = tried = 0
    for _ in range(trials):
        X = random_state(rng, rng.randint(1, 3), False)
        m = margin(X, False)
        Xp = {y: tuple([clip(v[0] + rng.uniform(-0.5 * m, 0.5 * m))] + list(v[1:]))
              for y, v in X.items()}
        if live_set(Xp, False) != live_set(X, False):
            sub_bad += 1
        for side in ("dead", "live"):
            best = None
            for y in CELLS:
                a = alive_max(X, y, False)
                if side == "dead" and a <= THETA:
                    key = THETA - a
                elif side == "live" and a > THETA:
                    key = a - THETA
                else:
                    continue
                if best is None or key < best[0]:
                    best = (key, y)
            if best is None:
                continue
            key, y = best
            Xq = dict(X)
            if side == "dead":
                for z in nbrs(y, False):                 # raise every cell that attains the maximum at y
                    if z in X and abs(X[z][0] - alive_max(X, y, False)) < 1e-15:
                        Xq[z] = tuple([clip(X[z][0] + key + 1e-6)] + list(X[z][1:]))
            else:
                for z in nbrs(y, False):                 # lower every above-threshold cell near y
                    if z in X and X[z][0] > THETA:
                        Xq[z] = tuple([clip(X[z][0] - key - 1e-6)] + list(X[z][1:]))
            tried += 1
            if (y in live_set(Xq, False)) != (y in live_set(X, False)):
                flipped += 1
    return dict(check="margin", trials=trials,
                sub_margin_changes_that_altered_the_pattern=sub_bad,
                crossings_flipped=flipped, crossings_tried=tried)


def check_submargin_bound():
    """Proposition 3 lemma: while the difference stays below the margin, the live sets match and the bound holds."""
    rng = random.Random(50)
    rule = Rule(rng)
    T, trials = 3, 200
    violations = completed = 0
    for _ in range(trials):
        X = blank()
        for y in CELLS:
            X[y] = tuple([rng.choice([rng.uniform(0.0, 0.02), rng.uniform(0.5, 1.0)])]
                         + [rng.uniform(0.0, 1.0) for _ in range(C - 1)])
        eps0 = 1e-3
        Xp = {y: tuple(clip(a + rng.uniform(-eps0, eps0)) for a in v) for y, v in X.items()}
        eps = max(abs(a - b) for y in CELLS for a, b in zip(X[y], Xp[y]))
        finished = True
        for _ in range(T):
            if eps >= margin(X, False):        # the lemma's hypothesis no longer holds: stop tracking this trial
                finished = False
                break
            if live_set(Xp, False) != live_set(X, False):
                violations += 1
                finished = False
                break
            U = random_masks(rng)
            X, Xp = step(X, U, rule, False), step(Xp, U, rule, False)
            eps_new = max(abs(a - b) for y in CELLS for a, b in zip(X[y], Xp[y]))
            if eps_new > (1.0 + rule.lip) * eps + 1e-12:
                violations += 1
                finished = False
                break
            eps = eps_new
        if finished:
            completed += 1
    return dict(check="sub-margin bound", trials=trials,
                trials_meeting_the_hypothesis_throughout=completed, violations=violations,
                lip_bound_of_the_rule=round(rule.lip, 4))


def check_jump():
    """Proposition 3: a change of 2e-9 across the threshold changes the output by a finite amount for some rules.
    Not every rule needs to jump; the statement is that jumps occur."""
    jumps = []
    for seed in range(20):
        rng = random.Random(100 + seed)
        rule = Rule(rng)
        hidden = [rng.uniform(0.0, 1.0) for _ in range(C - 1)]

        def make(alpha):
            X = blank()
            X[(4, 4)] = tuple([alpha] + hidden)
            return X

        U = {y: 1 for y in CELLS}
        A, B = step(make(THETA - 1e-9), U, rule, False), step(make(THETA + 1e-9), U, rule, False)
        jumps.append(max(abs(a - b) for y in CELLS for a, b in zip(A[y], B[y])))
    return dict(check="jump at the alive threshold", rules=len(jumps),
                rules_with_a_nonzero_jump=sum(1 for j in jumps if j > 1e-6),
                largest_output_difference=max(jumps))


def main():
    p_pad, p_torus, frag, cov, mar, sub, jump = [
        check_propagation(False),
        check_propagation(True),
        check_fragment_isolation(),
        check_covariance(),
        check_margin(),
        check_submargin_bound(),
        check_jump(),
    ]
    for r in (p_pad, p_torus, frag, cov, mar, sub, jump):
        print(r)
    assertions = [
        ("Prop 1: no difference outside the cone through live cells (zero padding)", p_pad["violations"] == 0),
        ("Prop 1: no difference outside the cone through live cells (torus)", p_torus["violations"] == 0),
        ("Prop 1: the propagation test is not vacuous",
         p_pad["steps_with_a_difference"] > 0 and p_torus["steps_with_a_difference"] > 0),
        ("Prop 1 corollary: no difference reached the distant fragment", frag["violations"] == 0),
        ("Prop 1 corollary: the fragment test is not vacuous", frag["runs_with_any_difference"] > 0),
        ("Prop 2: shifted masks give exactly the shifted outcome", cov["max_error_with_masks_shifted"] <= 1e-12),
        ("Prop 2 control: unshifted masks broke the match in every run",
         cov["control_runs_that_differed_with_unshifted_masks"] == cov["runs"]),
        ("Prop 3: sub-margin changes keep the live pattern",
         mar["sub_margin_changes_that_altered_the_pattern"] == 0),
        ("Prop 3: every constructed crossing flipped its target cell",
         mar["crossings_tried"] > 0 and mar["crossings_flipped"] == mar["crossings_tried"]),
        ("Prop 3 lemma: the bound held in every trial that met the hypothesis", sub["violations"] == 0),
        ("Prop 3 lemma: at least half the trials met the hypothesis throughout",
         sub["trials_meeting_the_hypothesis_throughout"] >= sub["trials"] // 2),
        ("Prop 3: at least one rule shows a nonzero jump at the threshold", jump["rules_with_a_nonzero_jump"] > 0),
    ]
    for name, ok in assertions:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("Covers Propositions 1-3 only. Proposition 4 is algebra and is not simulated.")
    print("ALL ASSERTIONS HELD" if all(ok for _, ok in assertions) else "SOME ASSERTIONS FAILED")
    raise SystemExit(0 if all(ok for _, ok in assertions) else 1)


if __name__ == "__main__":
    main()
