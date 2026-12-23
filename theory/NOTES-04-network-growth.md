# Notes 04: growth of a whole network

## Purpose and status

Notes 03, Proposition 12, says what exponent one segment gets from its growth signal when the segment's flow is held fixed. In a network every flow depends on every width. These notes say what holds when the flows are solved again at every step.

- Written by the assistant on 2026-12-23. They follow a plan written before any simulation was built, `docs/NEXT-PHASE.md`.
- Checked by `theory/check_network_growth.py`, which prints every assertion it makes and solves every linear system exactly. One hundred and twenty-three held on 2026-12-23. The first runs failed on faults in the script, which are listed under Check results.
- Two boundary conditions are treated. With prescribed flows the rule is a gradient flow of dissipation plus cost. With fixed pressures it is not, and it climbs a different function.
- These notes are the seed of a preprint, not a preprint, and have not been through peer review.

## Setup

- A finite network of nodes and segments. Segment $e$ joins two nodes in a fixed order $(a_e, b_e)$, which fixes the sign of its flow: $q_e > 0$ means flow from $a_e$ to $b_e$.
- Each segment has a width $w_e > 0$ and conductance $c_e = w_e^{\gamma}$, with $\gamma > 0$.
- **Prescribed flows.** Each node $v$ has a source term $s_v$, with $\sum_v s_v = 0$. A source has $s_v > 0$, and flow leaves it into the network. A sink has $s_v < 0$. Let $Q(s)$ be the set of flows that conserve: at every node, the flow out minus the flow in equals $s_v$. It is assumed not empty.
- **Flows.** For widths $w$, the flows $q(w)$ are those of least dissipation, by Thomson's principle: the unique minimiser of $\tfrac12 \sum_e q_e^{2} / w_e^{\gamma}$ over $Q(s)$. They are what a relaxation of the nodal pressures reaches (Notes 03).
- **Rule.** Each segment follows the gradient of its own work at its frozen flow, with a cost $\lambda w^{\beta}$ on its width. It is the rule of Proposition 12 applied segment by segment:
$$\dot w_e = k\, S_e(w), \qquad S_e = \frac{\gamma q_e^{2}}{2 w_e^{\gamma + 1}} - \lambda\beta\, w_e^{\beta - 1}, \qquad \lambda, \beta, k > 0.$$
A segment reads one local quantity, the flux through it. It does not read the network.
- **Total cost.** $F(w) = \tfrac12 \sum_e q_e(w)^{2} w_e^{-\gamma} + \lambda \sum_e w_e^{\beta}$: the dissipation of the network plus the cost of its material.
