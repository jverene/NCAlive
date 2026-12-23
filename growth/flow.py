"""Nodal pressures and segment flows, by relaxation from a warm start.

This is the relaxation of Notes 03: each node moves its pressure toward the conductance-weighted mean of its
neighbours. With the source terms added, it gives the flows of least dissipation under prescribed flows
(Notes 04, Setup). With some nodes held at a fixed pressure, it gives the flows under fixed pressures
(Notes 04, Proposition 14).

A segment whose width has fallen to the floor is left out of the solve, as in the check of Notes 04. It is
the limit of a small conductance: what such a segment would carry is read afterwards from the pressures at
its ends.
"""
import math


class Infeasible(Exception):
    """A source that no live segment joins to the sinks, or to a node held at a fixed pressure."""


class Solver:
    """Over-relaxed relaxation of the nodal pressures of a lattice.

    omega is the over-relaxation factor, between 1 and 2. The pressures are kept from one call to the next,
    so that a solve after a small change in the conductances takes few sweeps. A node held at a fixed pressure
    never moves. Where no held node fixes the level of a live part, a node of that part with a source is kept
    at the pressure it has.
    """

    def __init__(self, lattice, omega=1.9):
        if not 1.0 <= omega < 2.0:
            raise ValueError("omega must lie in [1, 2)")
        self.lattice = lattice
        self.omega = omega
        where = {v: i for i, v in enumerate(lattice.nodes)}
        self.ends = [(where[a], where[b]) for a, b in lattice.edges]
        self.source = [lattice.sources.get(v, 0.0) for v in lattice.nodes]
        self.held = {where[v]: p for v, p in lattice.fixed.items()}
        self.pressure = [lattice.fixed.get(v, 0.0) for v in lattice.nodes]
        self.inc = [[] for _ in lattice.nodes]
        for k, (i, j) in enumerate(self.ends):
            self.inc[i].append((k, j))
            self.inc[j].append((k, i))
        self.sweeps_done = 0
        self.still = [False] * len(lattice.edges)     # segments that carry nothing: peeled tendrils, and live segments of a part
                                                     # with neither a source nor a held node

    def relax(self, conductance, live=None, tol=1e-12, max_sweeps=200000, dead_tol=1e-9):
        """Pressures for the given conductances. Returns the sweeps taken.

        A node without a source that is a leaf of the live segments carries no flow on its only segment. Such
        tendrils are peeled first, segment by segment, and carry exactly nothing whatever their conductance:
        the test by flow changes cannot resolve the pressure of a node whose links are all very weak. A live
        part with neither a source nor a held node carries no flow either. The live parts are swept until no
        live segment's flow changes by more than tol times the largest flow. Then the pressures of the nodes
        outside the solved parts are interpolated to them through the segments at the floor, until no pressure
        moves by more than dead_tol times the pressure scale. A segment that carries no flow shorts its ends
        there, as it would in the limit of a vanishing floor. A source that no live segment joins to the sinks
        raises Infeasible; a solve that does not converge raises RuntimeError.
        """
        p, inc, held, omega = self.pressure, self.inc, self.held, self.omega
        given = [True] * len(self.ends) if live is None else list(live)
        live = list(given)
        links = [[(k, j) for k, j in inc[i] if live[k]] for i in range(len(p))]
        bound = lambda i: self.source[i] != 0.0 or i in held
        queue = [i for i in range(len(p)) if len(links[i]) == 1 and not bound(i)]
        while queue:
            i = queue.pop()
            if len(links[i]) != 1 or bound(i):
                continue
            k, j = links[i][0]
            live[k] = False
            links[i] = []
            links[j] = [(other, o) for other, o in links[j] if other != k]
            if len(links[j]) == 1 and not bound(j):
                queue.append(j)

        # the parts joined by live segments, and what fixes the level of each
        part = [-1] * len(p)
        parts = []
        for s in range(len(p)):
            if part[s] < 0:
                part[s] = len(parts)
                comp = [s]
                parts.append(comp)
                stack = [s]
                while stack:
                    for k, j in inc[stack.pop()]:
                        if live[k] and part[j] < 0:
                            part[j] = len(parts) - 1
                            comp.append(j)
                            stack.append(j)
        kind = []
        for comp in parts:
            alive = any(live[k] for i in comp for k, _ in inc[i])
            has_source = any(self.source[i] != 0.0 for i in comp)
            anchored = any(i in held for i in comp)
            if abs(sum(self.source[i] for i in comp)) > 1e-12 and not (alive and anchored):
                raise Infeasible("a source that no live segment joins to the sinks")
            kind.append("dead" if not alive else "solved" if anchored or has_source else "floating")
        self.still = [given[k] and (not live[k] or kind[part[i]] == "floating") for k, (i, _) in enumerate(self.ends)]

        pins = set()
        for comp, sort in zip(parts, kind):
            if sort == "solved" and not any(i in held for i in comp):
                pins.add(next((i for i in comp if self.source[i] > 0.0), comp[0]))
        moving = [i for comp, sort in zip(parts, kind) if sort == "solved" for i in comp if i not in held and i not in pins]
        watch = [(conductance[k], i, j) for k, (i, j) in enumerate(self.ends) if live[k] and kind[part[i]] == "solved"]

        sweeps, shift = 0, [0.0] * len(p)
        if watch:
            rows = self._rows(moving, conductance, live)
            scale, least, waiting = 0.0, math.inf, 0
            for sweeps in range(1, max_sweeps + 1):
                for i, row, inverse in rows:
                    total = self.source[i]
                    for c, j in row:
                        total += c * p[j]
                    shift[i] = change = omega * (total * inverse - p[i])
                    p[i] += change
                worst = max(c * abs(shift[i] - shift[j]) for c, i, j in watch)
                if sweeps == 1:
                    scale = max(c * abs(p[i] - p[j]) for c, i, j in watch)
                    if scale == 0.0:
                        break
                if worst <= tol * scale:
                    break
                waiting = waiting + 1 if worst <= 1e-9 * scale and worst >= least else 0
                least = min(least, worst)
                if waiting >= 30:                    # round-off: the flows have stopped improving
                    break
            else:
                raise RuntimeError("the pressures did not converge in %d sweeps" % max_sweeps)

        # The nodes outside the solved parts have their pressures interpolated to them through the segments at
        # the floor, which all have one conductance. A segment that carries no flow, a peeled tendril or a
        # segment of a floating part, shorts its ends: in the limit of a vanishing floor its two nodes are at
        # one pressure. The shorted nodes are one unknown, and ones joined to a solved node take its pressure.
        short = self.still
        root = list(range(len(p)))

        def find(i):
            while root[i] != i:
                root[i] = root[root[i]]
                i = root[i]
            return i

        for k, on in enumerate(short):
            if on:
                a, b = self.ends[k]
                root[find(a)] = find(b)
        pinned = {find(i): p[i] for comp, sort in zip(parts, kind) if sort == "solved" for i in comp}
        members = {}
        for comp, sort in zip(parts, kind):
            if sort != "solved":
                for i in comp:
                    if find(i) in pinned:
                        p[i] = pinned[find(i)]
                    else:
                        members.setdefault(find(i), []).append(i)
        rows = [(r, links, 1.0 / sum(c for c, _ in links)) for r, nodes in members.items()
                for links in [[(conductance[k], find(j)) for i in nodes for k, j in inc[i] if not given[k]]] if links]
        if rows:
            value = {r: p[members[r][0]] for r, _, _ in rows}
            level = max(1.0, max(abs(x) for x in p))
            for _ in range(max_sweeps):
                worst = 0.0
                for r, links, inverse in rows:
                    total = 0.0
                    for c, j in links:
                        total += c * value.get(j, p[j])
                    change = omega * (total * inverse - value[r])
                    value[r] += change
                    if abs(change) > worst:
                        worst = abs(change)
                sweeps += 1
                if worst <= dead_tol * level:
                    break
            else:
                raise RuntimeError("the pressures outside the solved parts did not converge in %d sweeps" % max_sweeps)
            for r, nodes in members.items():
                if r in value:
                    for i in nodes:
                        p[i] = value[r]
        self.sweeps_done += sweeps
        return sweeps

    def _rows(self, nodes, conductance, live):
        """For each node: the node, its live links with their conductances, and one over their sum."""
        rows = [[(conductance[k], j) for k, j in self.inc[i] if live[k]] for i in nodes]
        return [(i, row, 1.0 / sum(c for c, _ in row)) for i, row in zip(nodes, rows)]

    def flows(self, conductance):
        """The flow along each segment, from its first node to its second, with the pressures as they stand.
        A segment left out of the solve gets the flux that would cross it; a peeled tendril and a segment in a
        part with neither a source nor a held node get none."""
        p = self.pressure
        return [0.0 if self.still[k] else c * (p[i] - p[j]) for k, (c, (i, j)) in enumerate(zip(conductance, self.ends))]
