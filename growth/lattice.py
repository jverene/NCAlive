"""The lattice a network grows on: nodes, segments, a feed and drains with prescribed flows.

A segment joins nearest neighbours. Its state is a width; its conductance is a power of the width. The feed
has unit inflow and the drains have shares that sum to one, so the source terms sum to zero.
"""
import math


class Lattice:
    """A rows by cols square lattice with a feed and one or more drains.

    feed is a cell (row, column) with unit inflow. drains is a list of ((row, column), share). With diagonals
    set, each cell is also joined to its four diagonal neighbours, and those segments are the square root of
    two as long. Node v sits in row v // cols and column v % cols.
    """

    def __init__(self, rows, cols, feed, drains, diagonals=False):
        self.rows, self.cols, self.diagonals = rows, cols, diagonals
        edges = [(self.index(i, j), self.index(i, j + 1)) for i in range(rows) for j in range(cols - 1)]
        edges += [(self.index(i, j), self.index(i + 1, j)) for i in range(rows - 1) for j in range(cols)]
        self.lengths = [1.0] * len(edges)
        if diagonals:
            edges += [(self.index(i, j), self.index(i + 1, j + 1)) for i in range(rows - 1) for j in range(cols - 1)]
            edges += [(self.index(i + 1, j), self.index(i, j + 1)) for i in range(rows - 1) for j in range(cols - 1)]
            self.lengths += [math.sqrt(2.0)] * (2 * (rows - 1) * (cols - 1))
        self.edges = edges
        self.sources = {self.index(*feed): 1.0}
        for cell, share in drains:
            node = self.index(*cell)
            if node in self.sources:
                raise ValueError("a drain cannot sit on the feed")
            self.sources[node] = -share
        if abs(sum(self.sources.values())) > 1e-12:
            raise ValueError("the shares of the drains must sum to one")
        self.inc = {}
        for k, (x, y) in enumerate(edges):
            self.inc.setdefault(x, []).append((k, y))
            self.inc.setdefault(y, []).append((k, x))
        self.nodes = sorted(self.inc)

    def index(self, i, j):
        return i * self.cols + j

    def xy(self, v):
        """Position for drawing, with y upward: column, then row counted from the bottom."""
        return v % self.cols, self.rows - 1 - v // self.cols

    def describe(self):
        return "%d by %d%s" % (self.rows, self.cols, ", with diagonals" if self.diagonals else "")
