"""The designed rule of Notes 04, Proposition 13, taken forward in time on a lattice.

Each segment follows the gradient of its own work at its frozen flow,

    dw_e / dt = S_e,     S_e = gamma q_e^2 / (2 w_e^(gamma + 1)) - lam beta w_e^(beta - 1),

so the network descends the total cost F, which is the dissipation plus the cost of material. Time is
discrete, and each segment moves by a stated fraction of the way to the width at which its own signal
vanishes at its present flow, and is kept inside its box. That is the rule with a time step of its own for
each segment, a small one where its signal changes fast with its width: Euler's step would creep for tens
of thousands of steps along a direction in which F is flat, where a segment's drop is fixed by the rest of
the network. The rest states are those of the rule itself, S_e = 0 on every segment strictly inside the box.
A step is halved as long as it would raise F.

The floor of the box is a width, and a segment at it takes no part in the flow problem. A segment is left
small enough that its leaving or joining changes the total cost by less than 1e-14, through its material or
through the shunt it gives its neighbours. The signal of a segment at the floor uses the flux that would
cross it, found from the pressures interpolated to its ends through the segments at the floor. A segment at
the floor that wants to grow by that flux is then asked what it would carry if it were revived with every
other such segment: one that would carry nothing, because it leads only to dead nodes, stays at the floor.
Without that question such a segment alternates between the floor and a width of 1e-14 forever, at a cost
the guard cannot see.
"""
import math
import random

from growth import flow

FLOOR = 1e-14               # the smallest width
CAP = 1.0                   # the largest width
SETTINGS = {"plain": (1.0, 1.0), "tube-like": (4.0, 2.0)}     # exponent of the conductance, of the cost
TRUNK = 0.8                 # the width a segment carrying the whole inflow comes to at rest
NUDGE_SEED = 7919           # the first of the seeds that draw the directions of the nudges
# In these settings the rest state of a run is nudged, `count` times by `size` up or down at random on every
# segment, and the rule is taken on from there. The plain setting is convex (Notes 04, Proposition 13, part 5),
# so it has no saddle to find; in the tube-like setting two parallel segments make one (part 6), and a start
# with the same symmetry rests on it, on the curve.
NUDGES = {"tube-like": dict(count=2, size=0.05)}


class Setting:
    """A conductance w^gamma and a cost lam w^beta on every segment, and what Proposition 13 predicts.

    The box of a width runs from the floor to the cap.
    """

    def __init__(self, gamma, beta, lam, floor=FLOOR, cap=CAP):
        if gamma <= 0.0 or beta <= 0.0 or lam <= 0.0:
            raise ValueError("gamma, beta and lam must be positive")
        if not 0.0 < floor < cap:
            raise ValueError("the floor must be positive and below the cap")
        self.gamma, self.beta, self.lam = float(gamma), float(beta), float(lam)
        self.alpha = (self.gamma + self.beta) / 2.0
        self.kappa = math.sqrt(2.0 * self.lam * self.beta / self.gamma)
        self.floor, self.cap = float(floor), float(cap)

    @classmethod
    def named(cls, name, trunk=TRUNK):
        """One of the two settings of the plan, with a cost coefficient that brings a segment carrying the
        whole inflow to rest at the width trunk."""
        if name not in SETTINGS:
            raise ValueError("no setting named " + name)
        gamma, beta = SETTINGS[name]
        alpha = (gamma + beta) / 2.0
        kappa = trunk ** (-alpha)                 # a segment at rest has q = kappa w^alpha, here q = 1 and w = trunk
        return cls(gamma, beta, kappa * kappa * gamma / (2.0 * beta))

    def conductance(self, w):
        return w ** self.gamma

    def material(self, w):
        """The cost of one segment."""
        return self.lam * w ** self.beta

    def total(self, widths, flows):
        """The total cost F: the dissipation of the live segments, and the material of all of them."""
        live = [u > self.floor for u in widths]
        return 0.5 * sum(x * x / self.conductance(u) for u, x, on in zip(widths, flows, live) if on) \
            + sum(self.material(u) for u in widths)

    def signal(self, w, q):
        return self.gamma * q * q / (2.0 * w ** (self.gamma + 1.0)) - self.lam * self.beta * w ** (self.beta - 1.0)

    def least(self, lattice):
        """The least total cost on a lattice with one feed, when the cost has the exponent of the conductance.
        Segment by segment, q^2 / (2 w^gamma) + lam w^gamma is at least kappa |q|, with equality on the curve.
        So the cost is at least kappa times the total flow, and that is at least each drain's share times the
        least number of segments from the feed to it (Notes 04, Proposition 15). Nought when the two exponents
        differ, or when the lattice has not one feed: then no such number is known."""
        reach = lattice.reach()
        return self.kappa * reach if self.beta == self.gamma and reach is not None else 0.0

    def clip(self, w):
        return min(max(w, self.floor), self.cap)

    def inside(self, w):
        return self.floor < w < self.cap

    def describe(self):
        return "conductance w^%g, cost %g w^%g: exponent %g, kappa %g" % (
            self.gamma, self.lam, self.beta, self.alpha, self.kappa)


def initial(lattice, seed, low=0.3, high=0.7):
    """Widths drawn uniformly between low and high: the only randomness of a run."""
    rng = random.Random(seed)
    return [rng.uniform(low, high) for _ in lattice.edges]


def nudged(widths, setting, size, seed):
    """The widths moved by size, up or down at random on every segment, and kept in the box: a nudge, to ask
    whether a rest state is a minimum. The directions are drawn from the seed, so a nudge repeats."""
    rng = random.Random(seed)
    return [setting.clip(u + size if rng.random() < 0.5 else u - size) for u in widths]


class Growth:
    """The rule on one lattice, from one initial state.

    One step solves the flows, moves every segment by the fraction `step` of the way to the width it wants,
    keeps it in the box, and is accepted only if the total cost has not risen, by more than rise_tol
    relative. A step that is refused is halved, for that step and for the steps after it; a step taken
    without a refusal lets the step grow back by half, up to the size it was given. The pressures are kept
    from one solve to the next.
    """

    def __init__(self, lattice, setting, widths, step=0.5, pressure_tol=1e-14, rise_tol=1e-12):
        if len(widths) != len(lattice.edges):
            raise ValueError("one width per segment")
        if any(not setting.floor <= u <= setting.cap for u in widths):
            raise ValueError("the initial widths must lie in the box")
        self.lattice, self.setting = lattice, setting
        self.pressure_tol, self.rise_tol = pressure_tol, rise_tol
        self.step_max = self.step_size = self.step_least = float(step)
        self.solver = flow.Solver(lattice)
        self.sweeps = 0
        self.widths = [float(u) for u in widths]
        self.steps = self.halvings = self.rises = 0
        self.largest_rise = 0.0
        self.stopped = None                       # why the last run stopped, once it has
        self.dead_ends = 0                        # segments at the floor that want to grow but would carry nothing
        self.flows, self.signals, self.cost = self.solve(self.widths)

    def solve(self, widths):
        """Flows, signals and the total cost at the given widths, with the pressures as they stand."""
        setting = self.setting
        conductance = [setting.conductance(u) for u in widths]
        live = [u > setting.floor for u in widths]
        self.sweeps += self.solver.relax(conductance, live, self.pressure_tol)
        flows = self.solver.flows(conductance)
        wanting = [k for k, on in enumerate(live) if not on and setting.signal(widths[k], flows[k]) > 0.0]
        if wanting:                               # what they would carry, revived together
            self.sweeps += self.solver.relax(conductance, [on or k in wanting for k, on in enumerate(live)], self.pressure_tol)
            revived = self.solver.flows(conductance)
            flows = [revived[k] if k in wanting else x for k, x in enumerate(flows)]
        self.dead_ends = sum(flows[k] == 0.0 for k in wanting)
        return flows, [setting.signal(u, x) for u, x in zip(widths, flows)], setting.total(widths, flows)

    def wanted(self):
        """The width at which each segment's signal vanishes at its present flow: the floor where there is none."""
        setting = self.setting
        return [(setting.gamma * x * x / (2.0 * setting.lam * setting.beta)) ** (1.0 / (setting.gamma + setting.beta))
                for x in self.flows]

    def off(self):
        """The largest relative deviation from the one curve, |q| / w^alpha against kappa, over the segments
        strictly inside the box."""
        setting = self.setting
        return max([abs(abs(x) / u ** setting.alpha - setting.kappa) / setting.kappa
                    for u, x in zip(self.widths, self.flows) if setting.inside(u)] + [0.0])

    def counts(self):
        """Segments strictly inside the box, at the floor, and at the cap."""
        low, high, w = self.setting.floor, self.setting.cap, self.widths
        return sum(low < u < high for u in w), sum(u <= low for u in w), sum(u >= high for u in w)

    def row(self):
        """One line of a trace: steps taken, total cost, the three counts, and the largest deviation from the curve."""
        return (self.steps, self.cost) + self.counts() + (self.off(),)

    def advance(self):
        """Take one step. Returns whether any segment moved."""
        setting, tau = self.setting, self.step_size
        target = self.wanted()
        while True:
            new = [setting.clip(u + tau * (t - u)) for u, t in zip(self.widths, target)]
            try:
                flows, signals, cost = self.solve(new)
            except flow.Infeasible:               # a step that cuts a drain off has an infinite cost
                cost = math.inf
            if cost - self.cost <= self.rise_tol * max(1.0, abs(self.cost)):
                break
            self.halvings += 1
            tau *= 0.5
        moved = new != self.widths
        if cost > self.cost:
            self.rises += 1
            self.largest_rise = max(self.largest_rise, cost - self.cost)
        if moved:
            self.step_least = min(self.step_least, tau)
        if tau == self.step_size and tau < self.step_max:
            tau = min(1.5 * tau, self.step_max)
        self.widths, self.flows, self.signals, self.cost, self.step_size = new, flows, signals, cost, tau
        self.steps += 1
        return moved

    def run(self, max_steps, curve_tol=1e-8, rows=None):
        """Step until every segment inside the box is on the curve to within curve_tol, relative, until no
        segment moves, or until max_steps are taken. Each state is appended to rows before the step taken
        from it. Returns why it stopped."""
        while True:
            if rows is not None:
                rows.append(self.row())
            if self.off() <= curve_tol:
                self.stopped = "every segment inside the box is on the curve"
            elif self.steps >= max_steps:
                self.stopped = "the step limit"
            elif not self.advance():
                self.stopped = "no segment moved"
            else:
                continue
            return self.stopped
