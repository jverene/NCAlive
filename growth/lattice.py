"""The lattice a network grows on: nodes, segments, a feed and drains with prescribed flows.

A segment joins nearest neighbours. Its state is a width; its conductance is a power of the width. The feed
has unit inflow and the drains have shares that sum to one, so the source terms sum to zero. Nodes can also be
held at a fixed pressure, which is the other boundary condition of Notes 04.
"""
import math


class Lattice:
    """A rows by cols square lattice with a feed and one or more drains.

    feed is a cell (row, column) with unit inflow. drains is a list of ((row, column), share). With diagonals
    set, each cell is also joined to its four diagonal neighbours. Node v sits in row v // cols and column
    v % cols.

    Every segment is of unit length in the flow problem and in the cost, a diagonal one as well: the setup of
    Notes 04 gives a conductance w^gamma and a cost lam w^beta for a segment, with no length. The lengths are
    kept for a later environment that has them, and nothing uses them.
    """

    def __init__(self, rows, cols, feed, drains, diagonals=False):
        edges = [(i * cols + j, (i * cols + j + 1)) for i in range(rows) for j in range(cols - 1)]
        edges += [(i * cols + j, (i + 1) * cols + j) for i in range(rows - 1) for j in range(cols)]
        lengths = [1.0] * len(edges)
        if diagonals:
            edges += [(i * cols + j, (i + 1) * cols + j + 1) for i in range(rows - 1) for j in range(cols - 1)]
            edges += [((i + 1) * cols + j, i * cols + j + 1) for i in range(rows - 1) for j in range(cols - 1)]
            lengths += [math.sqrt(2.0)] * (2 * (rows - 1) * (cols - 1))
        sources = {feed[0] * cols + feed[1]: 1.0}
        for cell, share in drains:
            node = cell[0] * cols + cell[1]
            if node in sources:
                raise ValueError("a drain cannot sit on the feed")
            sources[node] = -share
        self.rows, self.cols, self.diagonals = rows, cols, diagonals
        self._finish(edges, lengths, sources, {})

    @classmethod
    def from_edges(cls, edges, sources=None, fixed=None, lengths=None):
        """A network given by its segments, with source terms and nodes held at a fixed pressure."""
        self = cls.__new__(cls)
        self.rows = self.cols = self.diagonals = None
        self._finish([tuple(e) for e in edges], list(lengths or [1.0] * len(edges)), dict(sources or {}), dict(fixed or {}))
        return self

    def _finish(self, edges, lengths, sources, fixed):
        if len(lengths) != len(edges):
            raise ValueError("one length per segment")
        if any(set(sources) & set(fixed)):
            raise ValueError("a node held at a fixed pressure cannot also have a source term")
        if not fixed and abs(sum(sources.values())) > 1e-12:
            raise ValueError("the source terms must sum to zero unless some nodes are held at a fixed pressure")
        self.edges, self.lengths, self.sources, self.fixed = edges, lengths, sources, fixed
        self.inc = {}
        for k, (x, y) in enumerate(edges):
            self.inc.setdefault(x, []).append((k, y))
            self.inc.setdefault(y, []).append((k, x))
        self.nodes = sorted(self.inc)
        self.free = [v for v in self.nodes if v not in fixed]

    def index(self, i, j):
        return i * self.cols + j

    def xy(self, v):
        """Position for drawing, with y upward: column, then row counted from the bottom."""
        return v % self.cols, self.rows - 1 - v // self.cols

    def reach(self):
        """Each drain's share times the least number of segments from the feed to it, summed over the drains.
        None without exactly one feed."""
        feeds = [v for v, s in self.sources.items() if s > 0.0]
        if len(feeds) != 1:
            return None
        hops = {feeds[0]: 0}
        frontier = [feeds[0]]
        while frontier:
            near = []
            for v in frontier:
                for _, u in self.inc[v]:
                    if u not in hops:
                        hops[u] = hops[v] + 1
                        near.append(u)
            frontier = near
        return sum(-s * hops[v] for v, s in self.sources.items() if s < 0.0)

    def describe(self):
        if self.rows is None:
            return "%d nodes and %d segments" % (len(self.nodes), len(self.edges))
        return "%d by %d%s" % (self.rows, self.cols, ", with diagonals" if self.diagonals else "")


# The layouts the simulation is run on. The feed is a cell on the left edge and the drains are cells on the
# right edge, with shares that sum to one. With equal shares the split at a junction is a ratio of small
# whole numbers, so the points of a cloud are few; graded-drains gives the drains shares that rise from 1/78
# to 12/78 along the edge.
LAYOUTS = {
    "three-drains": dict(rows=12, cols=12, feed=(6, 0), drains=(((0, 11), 0.25), ((6, 11), 0.5), ((11, 11), 0.25))),
    "two-corners": dict(rows=12, cols=12, feed=(6, 0), drains=(((0, 11), 0.5), ((11, 11), 0.5))),
    "twelve-drains": dict(rows=12, cols=12, feed=(6, 0), drains=tuple(((r, 11), 1.0 / 12.0) for r in range(12))),
    "graded-drains": dict(rows=12, cols=12, feed=(6, 0), drains=tuple(((r, 11), (r + 1) / 78.0) for r in range(12))),
    "twenty-four-drains": dict(rows=24, cols=24, feed=(12, 0), drains=tuple(((r, 23), 1.0 / 24.0) for r in range(24))),
}


def layout(name, diagonals=False):
    """The lattice of a named layout."""
    if name not in LAYOUTS:
        raise ValueError("no layout named " + name)
    spec = LAYOUTS[name]
    return Lattice(spec["rows"], spec["cols"], spec["feed"], list(spec["drains"]), diagonals=diagonals)
