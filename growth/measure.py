"""What a grown network is measured on: the curve of Proposition 13 on every segment, and the junction law
of Notes 03 at every junction, with the flows known.

A segment is inside the box when its width is strictly between the floor and the cap. A junction is a node
without a source where exactly three segments are inside the box. At a junction the trunk is the widest of
the three. x is the smallest width over the trunk's and y the other child's, so that x <= y <= 1 and a tie
has y = 1. This is the convention of Notes 03, so that a simulated cloud lies on the plane of the real ones.
"""


def junction(lattice, setting, widths, flows, node):
    """The junction at a node, or None if the node is not one.

    The trunk by flows is the segment whose flow toward the node has the sign opposite to the other two. The
    trunk is the widest segment. A tie is a second segment within one part in a billion of the widest."""
    ks = [k for k, _ in lattice.inc[node] if setting.inside(widths[k])]
    if len(ks) != 3 or lattice.sources.get(node, 0.0) != 0.0:
        return None
    trunk = max(ks, key=lambda k: widths[k])
    toward = {k: flows[k] if lattice.edges[k][1] == node else -flows[k] for k in ks}
    by_flow = [k for k in ks if all(toward[k] * toward[o] < 0.0 for o in ks if o != k)]
    wider, narrower = sorted((widths[k] for k in ks if k != trunk), reverse=True)
    x, y = narrower / widths[trunk], wider / widths[trunk]
    return dict(node=node, trunk=trunk, children=[k for k in ks if k != trunk], x=x, y=y,
                residual=x ** setting.alpha + y ** setting.alpha - 1.0,
                tie=widths[trunk] - wider <= 1e-9 * widths[trunk], wrong_trunk=by_flow != [trunk])


def junctions(lattice, setting, widths, flows):
    """Every junction of a network, in the order of the nodes."""
    found = [junction(lattice, setting, widths, flows, v) for v in lattice.nodes]
    return [j for j in found if j is not None]


def measure(growth):
    """Everything a run reports about its state, as plain numbers and lists.

    A segment at the floor is asked how much it wants to grow, and one at the cap how much it wants to shrink,
    each relative to the material it costs there. A node without a source where four segments are inside the
    box is counted apart: on a lattice a tree can branch there, and it is not a junction in the sense of
    Notes 03."""
    setting, w, q, s = growth.setting, growth.widths, growth.flows, growth.signals
    kappas = [abs(x) / u ** setting.alpha for u, x in zip(w, q) if setting.inside(u)]
    found = junctions(growth.lattice, setting, w, q)
    residuals = [abs(j["residual"]) for j in found]
    widths = sorted(u for u in w if setting.inside(u))
    scale = setting.lam * setting.beta
    return dict(
        segments=len(w), inside=growth.counts()[0], at_floor=growth.counts()[1], at_cap=growth.counts()[2],
        dead_ends=growth.dead_ends, least_cost=setting.least(growth.lattice),
        alpha=setting.alpha, kappa=setting.kappa,
        width_least=widths[0], width_median=widths[len(widths) // 2], width_greatest=widths[-1],
        kappa_least=min(kappas), kappa_greatest=max(kappas), kappa_spread=(max(kappas) - min(kappas)) / setting.kappa,
        junctions=len(found), ties=sum(j["tie"] for j in found), wrong_trunk=sum(j["wrong_trunk"] for j in found),
        fourfold=sum(growth.lattice.sources.get(v, 0.0) == 0.0 and sum(setting.inside(w[k]) for k, _ in growth.lattice.inc[v]) == 4
                     for v in growth.lattice.nodes),
        residual_worst=max(residuals) if residuals else 0.0,
        residual_mean=sum(residuals) / len(residuals) if residuals else 0.0,
        cloud=[[j["x"], j["y"]] for j in found],
        floor_wants_to_grow=max([g for u, g in zip(w, s) if u <= setting.floor] + [0.0]) / (scale * setting.floor ** (setting.beta - 1.0)),
        cap_wants_to_shrink=max([-g for u, g in zip(w, s) if u >= setting.cap] + [0.0]) / (scale * setting.cap ** (setting.beta - 1.0)),
        cost=growth.cost, off_curve=growth.off(),
    )
