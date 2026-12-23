"""Nodal pressures and segment flows for prescribed source terms, by relaxation from a warm start.

This is the relaxation of Notes 03: each node moves its pressure toward the conductance-weighted mean of its
neighbours. With the source term added, it gives the flows of least dissipation under prescribed flows
(Notes 04, Setup). With some nodes held at a fixed pressure, it gives the flows under fixed pressures
(Notes 04, Proposition 14).
"""


class Solver:
    """Over-relaxed relaxation of the nodal pressures of a lattice.

    omega is the over-relaxation factor, between 1 and 2. The pressures are kept from one call to the next,
    so that a solve after a small change in the conductances takes few sweeps. A node held at a fixed pressure
    never moves. If no node is, the first node is kept at zero, which fixes the level.
    """

    def __init__(self, lattice, omega=1.9):
        if not 1.0 <= omega < 2.0:
            raise ValueError("omega must lie in [1, 2)")
        self.lattice = lattice
        self.omega = omega
        self.moving = lattice.free if lattice.fixed else lattice.free[1:]
        self.pressure = {v: lattice.fixed.get(v, 0.0) for v in lattice.nodes}
        self.sweeps_done = 0

    def relax(self, conductance, tol=1e-12, max_sweeps=200000):
        """Sweep until no pressure moves by more than tol times the pressure scale. Returns the sweeps used."""
        inc, p, sources, omega = self.lattice.inc, self.pressure, self.lattice.sources, self.omega
        for sweeps in range(1, max_sweeps + 1):
            worst = 0.0
            for v in self.moving:
                total = weight = 0.0
                for k, o in inc[v]:
                    total += conductance[k] * p[o]
                    weight += conductance[k]
                change = omega * ((total + sources.get(v, 0.0)) / weight - p[v])
                p[v] += change
                if abs(change) > worst:
                    worst = abs(change)
            if worst <= tol * max(1.0, max(abs(x) for x in p.values())):
                break
        self.sweeps_done += sweeps
        return sweeps

    def flows(self, conductance):
        """The flow along each segment, from its first node to its second, with the pressures as they stand."""
        p = self.pressure
        return [c * (p[a] - p[b]) for c, (a, b) in zip(conductance, self.lattice.edges)]
