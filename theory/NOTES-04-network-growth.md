# Notes 04: growth of a whole network

## Purpose and status

Notes 03, Proposition 12, says what exponent one segment gets from its growth signal when the segment's flow is held fixed. In a network every flow depends on every width. These notes say what holds when the flows are solved again at every step.

- Written by the assistant on 2026-12-23. They follow a plan written before any simulation was built, `docs/NEXT-PHASE.md`.
- Checked by `theory/check_network_growth.py`, which prints every assertion it makes and solves every linear system exactly. One hundred and forty-one held on 2026-12-23. The first runs failed on faults in the script, which are listed under Check results.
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

## Proposition 13: a network grown by the gradient of work lies on one curve

**Statement.** With prescribed flows:

1. **The rule is a gradient flow.** $F$ is continuously differentiable where every width is positive, and $\partial F / \partial w_e = -S_e(w)$. So $\dot F = -k \sum_e S_e^{2} \le 0$, with equality only where every $S_e$ is zero. The same holds for the rule in logarithmic form, $\dot w_e = \rho w_e S_e$, for which $\dot F = -\rho \sum_e w_e S_e^{2}$.
2. **Every stationary point is on one curve.** If $\nabla F(w^{*}) = 0$, then $|q_e| = \kappa\, w_e^{*\alpha}$ on every segment, with $\alpha = (\gamma + \beta) / 2$ and $\kappa = \sqrt{2 \lambda \beta / \gamma}$. By Proposition 9 of Notes 03, at every node where three segments meet the widest is the trunk, there is no tie, and $x^{\alpha} + y^{\alpha} = 1$.
3. **On a box.** Let the widths lie in $[\varepsilon, M]^{E}$ with $0 < \varepsilon < M$. $F$ attains its minimum there. At a minimum, a segment with $\varepsilon < w_e < M$ is on the curve. A segment at the floor has $S_e \le 0$, and a segment at the cap has $S_e \ge 0$.
4. **What is uniform.** At a stationary point the pressure drop along a segment is $|q_e| / c_e = \sqrt{2 \lambda \beta / \gamma}\; w_e^{(\beta - \gamma) / 2}$. In the plain setting, with $\gamma = \beta$, it is the same on every segment. In the tube-like setting, with $\gamma = 4$ and $\beta = 2$, it is inversely proportional to the width, so the wall shear stress, which is proportional to $q / w^{3}$, is the same on every segment.
5. **The plain setting is convex.** If $\gamma = 1$ and $\beta \ge 1$, $F$ is convex in $w$. Its minima form a convex set, and a single point if $\beta > 1$.
6. **Parallel segments make a saddle when $\beta < \gamma$.** Two parallel segments carrying a prescribed flow $Q$ have a symmetric stationary point, $w_1 = w_2 = w$ with $Q = 2 \kappa w^{\alpha}$. Along the direction in which one grows while the other shrinks, the second derivative of $F$ there is $2 \lambda \beta (\beta - \gamma) w^{\beta - 2}$. When $\beta < \gamma$ this is negative, so the point is a saddle, and $F$ is not convex. The tube-like setting is of this kind.

**Proof.**

*Part 1.* Write $B$ for the node-segment incidence matrix, so that $(Bq)_v$ is the flow out of $v$ minus the flow into it, and $Bq(w) = s$ for every $w$. The flows are $q_e = c_e (p_{a_e} - p_{b_e})$ for a pressure $p(w)$ that solves a linear system on the nodes, with the weighted Laplacian as its matrix and one node per connected component taken as the reference. For positive widths the matrix of that system is positive definite, and it depends smoothly on $w$. By Cramer's rule $p(w)$ is smooth, and so are $q(w)$ and $F$.

Fix $w$ and a direction $d$, and differentiate along $w + t d$ at $t = 0$, writing $\dot q_e$ for the rate of change of the flow:
$$\dot F = \sum_e \frac{q_e}{w_e^{\gamma}}\, \dot q_e \;-\; \sum_e \frac{\gamma q_e^{2}}{2 w_e^{\gamma + 1}}\, d_e \;+\; \lambda\beta \sum_e w_e^{\beta - 1} d_e.$$
The first sum vanishes. Conservation holds along the whole line, so $B \dot q = 0$. And $q_e / w_e^{\gamma} = p_{a_e} - p_{b_e}$. So
$$\sum_e (p_{a_e} - p_{b_e})\, \dot q_e = \sum_v p_v (B \dot q)_v = 0.$$
What remains is $-\sum_e S_e d_e$. This holds for every $d$, so $\nabla F = -S$. The rest is the chain rule. ∎

*Part 2.* $\nabla F = 0$ if and only if every $S_e = 0$, which is $\gamma q_e^{2} = 2 \lambda\beta\, w_e^{\gamma + \beta}$. ∎

*Part 3.* $F$ is continuous on a compact box, so it attains its minimum. For a smooth function on a box, at a minimum the one-sided derivative away from a bound cannot be negative. At the floor that derivative is upward, $\partial F / \partial w_e \ge 0$, which is $S_e \le 0$. At the cap it is downward, $\partial F / \partial w_e \le 0$, which is $S_e \ge 0$. Strictly inside, the derivative is zero. ∎

*Part 4.* Divide the curve by the conductance. For the shear stress, $\tau \propto q / w^{3}$, and the curve with $\alpha = 3$ makes this a constant. ∎

*Part 5.* For a fixed $q$, the function $(q, w) \mapsto q^{2} / (2 w)$ is convex on $\mathbb{R} \times (0, \infty)$. It is the quadratic-over-linear function, and its Hessian $\begin{pmatrix} 1/w & -q/w^{2} \\ -q/w^{2} & q^{2} / w^{3} \end{pmatrix}$ is positive semidefinite. So $\phi(q, w) = \tfrac12 \sum_e q_e^{2} / w_e + \lambda \sum_e w_e^{\beta}$ is jointly convex for $\beta \ge 1$, and $F$ is its minimum over $q$ in the affine set $Q(s)$. The minimum over one argument of a jointly convex function on an affine set is convex. The minima of a convex function form a convex set. If $\beta > 1$ the cost is strictly convex, and so is $F$, so the minimum is one point. ∎

*Part 6.* With a prescribed flow $Q$ through two parallel segments, $Q(s)$ is $\{q_1 + q_2 = Q\}$, and the split of least dissipation gives
$$F(w_1, w_2) = \frac{Q^{2}}{2 (w_1^{\gamma} + w_2^{\gamma})} + \lambda (w_1^{\beta} + w_2^{\beta}).$$
At $w_1 = w_2 = w$ with $Q = 2 \kappa w^{\alpha}$ the flow splits equally and each segment is on the curve, so each $S_e$ is zero and, by part 1, the gradient of $F$ vanishes. Along $(w + t, \, w - t)$ put $A(t) = (w + t)^{\gamma} + (w - t)^{\gamma}$, so that $A(0) = 2 w^{\gamma}$, $A'(0) = 0$ and $A''(0) = 2 \gamma (\gamma - 1) w^{\gamma - 2}$. The dissipation is $\tfrac{Q^{2}}{2} A^{-1}$, whose second derivative at $0$ is $-\tfrac{Q^{2}}{2} A''(0) / A(0)^{2} = -Q^{2} \gamma (\gamma - 1) / (4 w^{\gamma + 2})$. With $Q^{2} = 4 \kappa^{2} w^{2 \alpha}$ and $\kappa^{2} = 2 \lambda \beta / \gamma$ this is $-2 \lambda\beta (\gamma - 1) w^{\beta - 2}$. The cost has second derivative $2 \lambda\beta (\beta - 1) w^{\beta - 2}$. Their sum is $2 \lambda\beta (\beta - \gamma) w^{\beta - 2}$. When $\beta < \gamma$ it is negative: $F$ falls on both sides of a stationary point, which is therefore not a minimum. A differentiable convex function has no stationary point that is not a minimum. ∎

When $\beta = \gamma$ the second derivative is zero and the point is flat to that order. When $\beta > \gamma$ it is positive.

**Plain reading.**

- The network does what one segment does. At rest every segment has the same relation between its flux and its width, so the junction law of Notes 03 holds across the whole network, with the exponent $(\gamma + \beta) / 2$. The physics of the environment decides the exponent. The layout of sources and sinks decides where the junctions are.
- A segment needs to know only the flux through itself. The rest is done by the flow solution, which is itself reached by a local relaxation of pressures (Notes 03). So the rule can be run as a local rule in two layers: relax the pressures, then move the widths.
- In the plain setting every segment at rest has the same pressure drop. In the tube-like setting every segment has the same wall shear stress, which is the classical argument for Murray's law.
- The two settings treat alternatives differently. In the plain setting with a linear cost, two parallel paths can share the flow in any proportion and the cost is the same: there is a continuum of rest states. In the tube-like setting parallel paths compete, one wins and the other dies, and which one wins depends on where the growth started.

## What Proposition 13 does not say

- **That a simulation reaches the rest state.** The statement is about stationary points and about the cost falling along the way. A time step that is too large can overshoot. The check halves the step until the cost falls.
- **Where the junctions are, or how many.** That comes from the layout, not from the rule.
- **That the rest state is unique**, outside the plain setting with a cost of degree above one.
- **Anything about a trained NCA.** The proposition is about a designed rule. It gives the reference that a trained rule is measured against. The question for a trained rule stays the one Notes 03 poses: how far its cloud lies from the reference, and whether that gap depends on the local signal it was given.
- **The same for a cell variable.** If the width belongs to a cell and a segment's conductance is made from the two cells it joins, a cell's condition at rest is a sum over its segments, and the per-segment curve does not follow. The reference for the NCA's environment has to be measured by running the same rule in that environment.
- **That real networks obey it.** On the mesentery networks the single-exponent law is rejected (Notes 03). This is what one designed rule produces.
- **Anything about a signal that depends on more than the segment.** A rule that reads pressure or a conducted response has a local exponent that differs from place to place (Notes 03, Proposition 12).

## Proposition 14: with fixed pressures the rule climbs a different function

**Setup.** A set of nodes $V_0$ is held at fixed pressures, and every connected component contains one of them. There are no source terms. The state is the conductance $c_e > 0$ of each segment. Conservation holds at every node outside $V_0$, with $q_e = c_e (p_{a_e} - p_{b_e})$. The dissipation is $D(c) = \tfrac12 \sum_e q_e^{2} / c_e$. Each segment has a differentiable, increasing cost $K(c_e)$, and the rule in the conductances is
$$\dot c_e = k\, T_e(c), \qquad T_e = \frac{q_e^{2}}{2 c_e^{2}} - K'(c_e).$$
This is the rule of Proposition 13 in another variable. With $c = w^{\gamma}$ and $K(c) = \lambda c^{\beta / \gamma}$, the two signals vanish together: $S_e = \gamma c_e T_e / w_e$.

**Statement.**

1. **The dissipation is concave in the conductances.** $D(c) = \min \left\{ \tfrac12 \sum_e c_e (u_{a_e} - u_{b_e})^{2} \;:\; u = \bar p \text{ on } V_0 \right\}$, attained at $u = p(c)$. So $D$ is concave in $c$, and $\partial D / \partial c_e = \tfrac12 (p_{a_e} - p_{b_e})^{2} = q_e^{2} / (2 c_e^{2})$.
2. **The rule climbs dissipation minus cost.** With $G(c) = D(c) - \sum_e K(c_e)$: $\partial G / \partial c_e = T_e$, so $\dot G = k \sum_e T_e^{2} \ge 0$. Every stationary point of $G$ satisfies $q_e^{2} = 2 c_e^{2} K'(c_e)$, which is the curve of Proposition 13.
3. **If $K$ is convex**, $G$ is concave, and every stationary point of $G$ is a global maximum.

**Proof.**

*Part 1.* Take any $u$ equal to $\bar p$ on $V_0$, and put $h = u - p$. Expanding the square,
$$\frac12 \sum_e c_e (u_{a_e} - u_{b_e})^{2} = D(c) + \sum_e c_e (p_{a_e} - p_{b_e}) (h_{a_e} - h_{b_e}) + \frac12 \sum_e c_e (h_{a_e} - h_{b_e})^{2}.$$
The middle term is $\sum_v h_v (Bq)_v$. It vanishes: the net flow is zero at every node outside $V_0$, and $h_v = 0$ on $V_0$. So the energy of $u$ is $D$ plus a term that is never negative, and $D$ is the least energy. It is the pointwise minimum of functions affine in $c$, so it is concave in $c$. For the derivative, $p(c)$ is the unique minimiser in $u$ of the energy and is smooth in $c$; by the argument of Proposition 13, part 1, the derivative of $D$ in $c$ is the partial derivative at frozen $u$, which is $\tfrac12 (p_{a_e} - p_{b_e})^{2}$. ∎

*Part 2.* The chain rule, as in Proposition 13. At a stationary point every $T_e$ is zero. ∎

*Part 3.* The sum of two concave functions is concave, and a differentiable concave function has no stationary point that is not a global maximum. ∎

**Plain reading.** Under fixed pressures a segment reads its own pressure drop. It grows when half the square of that drop exceeds the marginal cost of its conductance, and it shrinks otherwise. The network is not minimising its work. A single tube between two reservoirs shows it: with a drop $\Delta p$ and conductance $c$ the dissipation is $c \Delta p^{2} / 2$, so dissipation plus cost rises with $c$, yet the rule grows the tube whenever $\Delta p^{2} / 2 > K'(c)$. What the rule does is raise dissipation minus cost until the two terms balance. The curve at rest is the same as under prescribed flows; what differs is which states are reached, and that the plain setting has a single maximum here only when $K$ is convex in the conductance, which the tube-like cost is not.

**Example.** A tube of conductance $c$ in series with a fixed resistor of conductance $c_0$, between pressures 1 and 0, with a cost $\lambda c$. The drop across the tube is $c_0 / (c + c_0)$, so the rule stops where $c_0^{2} / 2 (c + c_0)^{2} = \lambda$, that is at $c^{*} = c_0 \left( 1 / \sqrt{2 \lambda} - 1 \right)$, which is positive when $2 \lambda < 1$. Under a prescribed flow $Q$ the same tube would rest at $Q / \sqrt{2 \lambda}$.

## Proposition 15: with a linear cost the layout alone sets the cost at rest

The simulation of these notes, in `growth/`, gave the same cost at rest in the plain setting from six different starts on each lattice. This proposition says why. It is an elementary observation, and a classical one: a cost linear in the flow turns the design of a network into a problem of least total flow. It is recorded because the simulation can then be checked against a number found by hand.

**Setup.** The cost has the exponent of the conductance, $\beta = \gamma$. The network has one feed, with $s = 1$, and drains $i$ with shares $d_i > 0$ that sum to one. Let $h_i$ be the least number of segments on a path from the feed to drain $i$. A segment has no length, so each counts as one. The **reach** of the network is $L = \sum_i d_i h_i$.

**Statement.**

1. **The cost is at least $\kappa$ times the total flow.** For every width $w > 0$,
$$F(w) \;\ge\; \kappa \sum_e |q_e(w)|,$$
with equality if and only if $|q_e| = \kappa w_e^{\gamma}$ on every segment.
2. **The total flow is at least the reach.** For every flow $q$ in $Q(s)$, $\sum_e |q_e| \ge L$.
3. **So the cost is at least $\kappa L$**, for every $w > 0$ and so at every rest state.
4. **In the plain setting every rest state has that cost.** With $\gamma = \beta = 1$, $F$ is convex (Proposition 13, part 5), so every rest state on the box $[\varepsilon, M]^E$ is a minimum of $F$ there. If some flow of least total flow has $|q_e| \le \kappa M$ on every segment, that minimum tends to $\kappa L$ as $\varepsilon \to 0$. So the cost at rest is $\kappa L$, up to the material of the segments at the floor, from every start.

**Proof.**

*Part 1.* For $a, b > 0$, $a + b \ge 2\sqrt{ab}$, with equality if and only if $a = b$. Take $a = q_e^{2} / (2 w_e^{\gamma})$, half the dissipation of the segment over its conductance, and $b = \lambda w_e^{\gamma}$, its cost when $\beta = \gamma$. Then $2\sqrt{ab} = \sqrt{2\lambda}\,|q_e|$, which is $\kappa |q_e|$ since $\kappa = \sqrt{2\lambda\beta / \gamma} = \sqrt{2\lambda}$. Sum over the segments. Equality holds if and only if $q_e^{2} = 2\lambda w_e^{2\gamma} = \kappa^{2} w_e^{2\gamma}$, which is the curve with $\alpha = \gamma$. ∎

*Part 2.* Let $h(v)$ be the least number of segments from the feed to node $v$, so $h$ is zero at the feed and $h_i$ at drain $i$. The ends of a segment differ by at most one in $h$, so on $e = (a_e, b_e)$,
$$q_e \,(h(a_e) - h(b_e)) \;\le\; |q_e| \, |h(a_e) - h(b_e)| \;\le\; |q_e|.$$
Sum over the segments. As in Proposition 13, part 1, the sum on the left is $\sum_v h(v) (Bq)_v$ for any function $h$ on the nodes, and here $(Bq)_v = s_v$. The feed has $s = 1$ and $h = 0$, and drain $i$ has $s = -d_i$ and $h = h_i$, so the sum is $-L$. Hence $\sum_e |q_e| \ge L$. Equality holds for a flow that carries each drain's share along a path of $h_i$ segments: such a flow runs toward the drain on every segment it uses, where $h$ falls by one. ∎

*Part 3.* Parts 1 and 2 hold on a box as on all positive widths. ∎

*Part 4.* Convexity is Proposition 13, part 5, and a rest state on a box is a stationary point of $F$ there in the sense of the Kuhn–Tucker conditions, which for a convex function is a minimum. For the value of the minimum, let $q^{*}$ be a flow of least total flow with $|q^{*}_e| \le \kappa M$, and $U$ the segments it uses. The linear program of least total flow has node potentials: a function $\pi$ on the nodes with $\pi_{a_e} - \pi_{b_e} = 1$ where $q^{*}_e > 0$ and $-1$ where $q^{*}_e < 0$. Take $w_e = |q^{*}_e| / \kappa$ on $U$ and $w_e = \varepsilon$ outside $U$. By Thomson's principle, $q(w)$ is the flow of least dissipation, and as $\varepsilon \to 0$ it tends to the flow of least dissipation on $U$ alone. That flow is $q^{*}$: with the potentials $p = \kappa \pi$ it is $q^{*}_e = w_e (p_{a_e} - p_{b_e})$, and a flow that comes from potentials is the one of least dissipation. At $w_e = |q^{*}_e| / \kappa$ the dissipation of $U$ is $\tfrac{\kappa}{2} \sum_{U} |q^{*}_e|$ and its cost is $\tfrac{\lambda}{\kappa} \sum_U |q^{*}_e| = \tfrac{\kappa}{2} \sum_U |q^{*}_e|$, since $\lambda = \kappa^{2} / 2$. Outside $U$ the dissipation vanishes with $\varepsilon$ and the material is $\lambda \varepsilon$ a segment. So $F \to \kappa L$. ∎

**Plain reading.**

- In the plain setting the layout alone fixes the cost at rest. It is $\kappa$ times the demand-weighted distance from the feed to the drains, counted in segments. The start has no say in it.
- What the start does decide is which flow of least total flow is reached. These flows form a convex set, made of the shortest paths from the feed to the drains in any combination. A segment that such a flow does not use has no width at rest, since its signal there is $-\lambda\beta w^{\beta - 1}$. So a rest state of the plain setting is a combination of shortest paths, and nothing more.
- Two rest states of very different shape can have one cost. On a square lattice a flow spread thinly over every segment, and on the same lattice with diagonals a branched mesh with most segments dead, both lie in that set.
- The bound of parts 1 to 3 holds whenever $\beta = \gamma$. For $\gamma \ne 1$ the function is not known to be convex, and part 4 is not claimed.

## Proposition 16: a tree at rest is a strict local minimum when the cost is of lower degree than the conductance

The plan of the simulation asked whether a start with the symmetry of a layout could rest on a saddle, as two equal parallel segments do. The runs in the tube-like setting all came to rest in trees. This proposition says that a tree at rest cannot be a saddle.

**Setup.** $\beta < \gamma$, as in the tube-like setting. A state $w^{*}$ on the box $[\varepsilon, M]^E$ where the segments strictly inside the box form a tree $T$ that joins the feed to every drain, each of them on the curve, $|q^{*}_e| = \kappa w_e^{*\alpha}$. Every other segment is at the floor. The nodes off $T$ are given the pressures interpolated to them through the segments at the floor, as the simulation does. Let $\Delta$ be the largest pressure difference, at rest, between the ends of a segment at the floor.

**Statement.**

1. **The flow on the tree does not depend on its widths.** On $T$, conservation fixes $q^{*}_e$: it is the demand beyond the segment.
2. **A floor segment revived to a small width costs more than it saves.** Put $\delta = (2 \lambda / \Delta^{2})^{1 / (\gamma - \beta)}$. Every state that keeps the widths of the tree and gives every segment at the floor a width below $\delta$ costs more than $w^{*}$.
3. **So $w^{*}$ is a strict local minimum of $F$ on the box.** Some neighbourhood of $w^{*}$ on the box holds no other state of cost $F(w^{*})$ or less.

**Proof.**

*Part 1.* On a tree, the flow of a segment is forced by conservation along the path from the feed. ∎

*Part 2.* Let $p^{*}$ be the pressures on $T$ at rest, with the interpolated pressures off it, so that $q^{*}_e = w_e^{*\gamma} (p^{*}_{a_e} - p^{*}_{b_e})$ on $T$. Take any state $w$ that keeps the widths of the tree, and any flow $q$ in $Q(s)$. For a tree segment, with $c = w_e^{*\gamma}$, the function $x \mapsto x^{2} / (2c)$ is above its tangent at $q^{*}_e$:
$$\frac{q_e^{2}}{2 w_e^{*\gamma}} \;\ge\; \frac{q_e^{*2}}{2 w_e^{*\gamma}} + (p^{*}_{a_e} - p^{*}_{b_e})\,(q_e - q^{*}_e).$$
For a segment at the floor, with $c = w_e^{\gamma}$, the square is completed:
$$\frac{q_e^{2}}{2 w_e^{\gamma}} \;\ge\; (p^{*}_{a_e} - p^{*}_{b_e})\, q_e - \tfrac{1}{2} (p^{*}_{a_e} - p^{*}_{b_e})^{2} w_e^{\gamma} \;\ge\; (p^{*}_{a_e} - p^{*}_{b_e})\, q_e - \tfrac{\Delta^{2}}{2}\, w_e^{\gamma}.$$
Add these over the segments, and add the material. The terms linear in $q$ cancel: $q^{*}$ is zero on the floor and $q - q^{*}$ conserves at every node, so
$$\sum_e (p^{*}_{a_e} - p^{*}_{b_e}) (q_e - q^{*}_e) = \sum_v p^{*}_v (B (q - q^{*}))_v = 0,$$
as in Proposition 13, part 1, for any values of $p^{*}$ off the tree. What is left is
$$F(w) \;\ge\; F(w^{*}) + \sum_{e \text{ at the floor}} \Big( \lambda w_e^{\beta} - \frac{\Delta^{2}}{2} w_e^{\gamma} \Big).$$
Each term in the sum is $w_e^{\beta} \, (\lambda - \tfrac{\Delta^{2}}{2} w_e^{\gamma - \beta})$, which is positive when $w_e^{\gamma - \beta} < 2 \lambda / \Delta^{2}$. ∎

*Part 3.* Take widths $w$ near $w^{*}$. The same two inequalities hold with the potentials $p$ of the tree at its current widths, which depend continuously on them, and with the interpolated pressures off the tree, which are continuous too: near the limit they solve a system of unit weights, since every segment at the floor has one conductance there. They give
$$F(w) \;\ge\; F_T(w_T) + \sum_{e \text{ at the floor}} \Big( \lambda w_e^{\beta} - \frac{\Delta_e(w)^{2}}{2} w_e^{\gamma} \Big),$$
where $F_T(w_T) = \sum_{e \in T} \big( q^{*}_e{}^{2} / (2 w_e^{\gamma}) + \lambda w_e^{\beta} \big)$ is the cost of the tree at its own widths, with its flows fixed by part 1. Each term of $F_T$ is strictly convex in its width, with second derivative $\gamma (\gamma + 1) q^{2} / (2 w^{\gamma + 2}) + \lambda \beta (\beta - 1) w^{\beta - 2}$, and has its minimum at $w^{*}_e$, where the segment is on the curve. So $F_T(w_T) \ge F_T(w^{*}_T)$, with equality only at $w^{*}_T$. And $\Delta_e(w)$ is near $\Delta$, so the sum over the floor is positive once every floor width lies below a number close to $\delta$, which a small enough neighbourhood of $w^{*}$ ensures, since a floor segment rests at $\varepsilon$. So $F(w) > F(w^{*})$ unless $w = w^{*}$. ∎

**Plain reading.**

- In the tube-like setting a rest state that is a tree is a local minimum, and not a saddle. The saddle of Proposition 13, part 6, needs two parallel paths. A start that rests on one has two equal segments, not a tree.
- The landscape has many local minima, one for each tree that can rest, and which one is reached depends on the start. Each has a barrier around it in the widths of the segments at the floor. In the tube-like setting $\delta = \sqrt{2 \lambda} / \Delta = \kappa / \Delta$.
- The barrier is not wide in the widths of the tree. A nudge of the whole state can carry it over, to another tree at a lower cost. The simulation shows how often.
- For $\beta \ge \gamma$ nothing of this is claimed. A floor segment with a drop above $\kappa$ wants to grow from any width, and the plain setting has its continuum of least flows (Proposition 15).

## What this gives the experiment

1. **A reference before any training.** Run the designed rule in the environment. Its cloud of junctions lies on the curve of exponent $(\gamma + \beta) / 2$, wherever there are junctions. A trained NCA is then measured against that cloud.
2. **Two settings with the same demand.** A plain lattice, with conductance and cost both proportional to width, predicts an exponent of 1. A tube-like setting, with conductance proportional to width to the fourth and cost to its square, predicts 3. If both clouds land on their curves, the physics of the environment sets the exponent before learning enters at all.
3. **The boundary condition is part of the environment.** Demand as a prescribed flow and demand as a fixed pressure give the same curve at rest and different landscapes. The plan starts with prescribed flows.
4. **The start matters in the tube-like setting.** Two starts can reach different trees with different costs. A simulation records its seed and is repeated from several starts.
5. **A cost coefficient that keeps the rest state below the cap.** A segment at the cap is not on the curve, and the law holds only at junctions whose three segments are all strictly inside the box.

## Check results

`python3 theory/check_network_growth.py` ran on 2026-12-23 and all 141 assertions held. It takes about two seconds. It imports the committed check of Notes 03, for its random networks with loops and for its relaxation. The script was corrected later that day, after the simulation in `growth/` was built on it and exposed five faults in how it treated the floor. They are listed below the table. The tube-like costs in the table fell by the material of the segments at the floor; no other verdict moved.

Every linear system is solved exactly, by elimination, so that the check measures the statements and not the convergence of a solver. To take the rule to a rest state, the script first follows it in Euler steps, each halved until the cost falls. Then it takes damped steps toward the width each segment would want at its present flow, which would be exact in one step on a tree. A step is refused if it would raise the cost by more than $10^{-12}$ relative. A segment whose width has fallen to $10^{-14}$ is left out of the flow solve and out of the dissipation, and that width is the floor of the box. A segment at the floor changes the cost by less than $10^{-14}$, by its material or by the shunt it gives its neighbours. Its signal uses the flux that would cross it there. A node reached only through segments at the floor gets the pressure interpolated to it through them. A part of the live segments with neither a source nor a held node carries no flow. The run stops when every segment strictly inside the box has $\kappa_e^{2}$ within $10^{-12}$ of $\kappa^{2}$, where $\kappa_e = |q_e| / w_e^{\alpha}$.

| Check | Result |
|---|---|
| Exact solve | Agrees with the committed relaxation on a random network with loops and fixed pressures, to $8 \times 10^{-14}$ of the largest flow. Conserves the prescribed flow at every node, to round-off |
| Proposition 13, part 1. Thirty random widths and directions on a network with loops | Derivative of the total cost against the derivative at frozen flows: $9 \times 10^{-10}$ in the plain setting and $7 \times 10^{-9}$ in the tube-like one, relative. The part that passes through the change of the flows: $10^{-10}$. The flows do change along the directions. A small step of the rule lowered the cost in 30 of 30 trials, in both settings |
| Proposition 13, part 5. Forty pairs of widths on the same network | No midpoint above the chord. All 40 strictly below |
| Proposition 13, part 6. Two parallel segments | The symmetric point is stationary to round-off. Second derivative along the direction in which one grows and the other shrinks: $-2 \times 10^{-9}$ against 0 for $\gamma = \beta = 1$; 1.200 against 1.200 for $\gamma = 1$ and $\beta = 2$; $1 \times 10^{-6}$ against 0 for $\gamma = \beta = 2$; $-31.9997$ against $-32$ in the tube-like setting, where the cost falls on both sides of the point |
| Proposition 13, parts 2 and 3. Eighteen runs on three lattices, from two starts each | The table below |
| Proposition 14, part 1. Thirty pairs of conductances with fixed pressures | No midpoint below the chord. All 30 strictly above. Derivative against half the squared drop: $10^{-10}$ |
| Proposition 14, part 2 | A small step of the rule raised dissipation minus cost in 30 of 30 trials |
| Proposition 14, example | A tube in series with a resistor of unit conductance, with $\lambda = 0.1$: the rest conductance 1.236068 from the closed form is reached to $10^{-11}$, and the drop across the tube is 0.447214 against $\sqrt{2 \lambda} = 0.447214$ |
| Proposition 15. The plain setting on the same three lattices, from two starts each | The reach is 4, 6.5 and 7, and $\kappa L$ is 5.656854, 9.192388 and 9.899495. The cost at rest differs from $\kappa L$ by $1 \times 10^{-13}$ at most. The total flow at rest is the reach, to $1 \times 10^{-14}$. Of forty flows at random widths on each lattice, none has a total flow below the reach |

The lattices are nearest-neighbour squares with a feed of unit inflow on the left and drains on the right. A junction is a node without a source where exactly three segments above the floor meet, none of them at the cap.

| Lattice | Setting | Segments inside the box, and at the floor | Interior junctions | Largest junction residual | $\kappa$, measured and predicted | Total cost | Two starts |
|---|---|---|---|---|---|---|---|
| 3 by 4, two drains | plain | 17, 0 | 5 | $2 \times 10^{-15}$ | 1.414213562 | 5.656854 | The same cost, widths differing by up to 0.053 |
| | plain, quadratic cost | 17, 0 | 5 | $2 \times 10^{-15}$ | 0.632455532 | 1.460219 | The same widths to $5 \times 10^{-14}$ |
| | tube-like | 7 and 8, 10 and 9 | 1 and 0 | $7 \times 10^{-16}$ | 2.000000000 | 18.066373 and 19.048813 | Two different trees |
| 4 by 6, two drains | plain | 38, 0 | 11 | $4 \times 10^{-15}$ | 1.414213562 | 9.192388 | The same cost, widths differing by up to 0.046 |
| | plain, quadratic cost | 38, 0 | 11 | $3 \times 10^{-15}$ | 0.632455532 | 2.201803 | The same widths to $8 \times 10^{-14}$ |
| | tube-like | 11 and 13, 27 and 25 | 1 and 0 | $2 \times 10^{-16}$ | 2.000000000 | 28.989441 and 30.954321 | Two different trees |
| 5 by 7, three drains | plain | 48, 10 | 20 | $4 \times 10^{-15}$ | 1.414213562 | 9.899495 | The same cost, widths differing by up to 0.033 |
| | plain, quadratic cost | 58, 0 | 14 | $5 \times 10^{-15}$ | 0.632455532 | 2.367766 | The same widths to $1 \times 10^{-15}$ |
| | tube-like | 10, 48 | 0 | None to test | 2.000000000 | 28.678579 | The same tree |

- In every run the largest relative deviation of $\kappa_e^{2}$ from $\kappa^{2}$ on a segment inside the box was below $10^{-12}$. $\kappa$ was the same on every segment inside the box to nine decimals, and equal to the predicted value. At every junction the widest segment was the trunk, with the signs of the flows agreeing, and there was no tie. No segment at the floor wanted to grow, by more than $10^{-13}$ of the material it costs there. No run had a segment at the cap.
- The plain setting has $\gamma = \beta = 1$ and $\lambda = 1$. The plain setting with a quadratic cost has $\gamma = 1$, $\beta = 2$ and $\lambda = 0.1$. The tube-like setting has $\gamma = 4$, $\beta = 2$ and $\lambda = 4$.
- In the plain setting with a linear cost the two starts reached the same cost and different widths. That is the set of minima of part 5, which is not a single point when $\beta = 1$. By Proposition 15 the cost is $\kappa L$, with $L$ the reach of the lattice: 4, 6.5 and 7 segments, demand-weighted.
 With a quadratic cost the two starts reached the same widths.
- In the tube-like setting two starts reached trees with different costs on two lattices, and the same tree on the third.
- The tube-like rest states are trees of 7 to 13 segments, on lattices of 17 to 58. The plain rest states keep the whole lattice alive, except for ten segments on the largest.

Propositions 15 and 16 are checked in `growth/check_growth.py`, the check of the simulation, and Proposition 15 in the check above as well. For Proposition 16 the check builds a path of four segments of width 0.3, carrying the flow that puts them on the curve, with a dead chord between its ends. The drop along the path is 26.04, so $\delta = \kappa / \Delta = 0.106066$. With the chord revived to any width up to $\delta$, in ten steps, the cost is above its rest value of 2.059937: by 0.0004 at 0.01, and by 0.0025 at $\delta$. At 0.12 it is below, by 0.009, and at 0.3 by 0.206. At $\delta$ the chord already wants to grow, with a signal of 0.63: a state left there does not come back, although it costs more than the tree.

Faults in the first runs of the script. All were in the tests, and none in the statements.

- The feed node of the random network was read from the wrong edge. Its inflow was missing, the source terms did not sum to zero, and the node taken as the pressure reference supplied the difference. No assertion noticed.
- The conservation test had its sign against the solver's convention, in which a positive source term is flow that leaves the node.
- A segment at the floor was treated as live by the solve and as dead by the report. The leak through it left a residual of $2 \times 10^{-7}$ at a junction.
- A step scaled like Newton's method stalled on thin segments. A refinement that never moved the segments at the floor stalled when such a segment wanted to grow. Near a rest state the change in the cost falls below round-off, so the last steps are judged by the signal.
- A count of steps was advanced twice per step.

Faults in the check of the box, found on 2026-12-23. Each had been masked. The first hid the others: once it was corrected, nine assertions failed until the rest were.

- A node reached only through segments at the floor was given a pressure of zero. A floor segment ending at such a node had a meaningless flux, and a meaningless dissipation was counted in the cost, $10^{-6}$ at most for each. In the plain runs every node stayed live. In the tube-like runs the cost of a floor segment was far larger than the meaningless term.
- The floor was a conductance of $10^{-7}$, which is a width of 0.018 in the tube-like setting. A segment at it cost $1.2 \times 10^{-3}$. The tube-like costs in the table were higher by that for every dead segment: by 0.013 to 0.06.
- A part of the live segments with neither a source nor a held node was solved together with the rest, and the system is singular for such a part. At the lower floor it returned pressures of $3 \times 10^{7}$ on a mesh of segments a millionth wide, on the 5 by 7 lattice, and the descent stuck there.
- The run was stopped on the size of the signal. In the tube-like setting that falls with the width, so a segment on its way to the floor counted as live, off the curve, and made junctions that were not there.
- A step was refused if the cost rose by more than $10^{-15}$ relative, which is below the noise of the arithmetic.

## The simulation

The package is `growth/`. It grows a network on a lattice by the rule of Proposition 13 under prescribed flows, and writes each run with a tag that says its network is simulated and names the rule, the setting, the lattice, the seed and the code. This section reports the 84 runs made on 2026-12-24. All were made by the package at one commit, `2d61020`, with nothing uncommitted, and every number below is read from the summaries of the runs by `python3 -m growth.table`.

**What was run.** The plain and the tube-like setting on five layouts: a 12 by 12 lattice with three drains, with two drains at the corners, with twelve drains of equal share, and with twelve drains whose shares rise from 1/78 to 12/78; and a 24 by 24 lattice with twenty-four drains. The two largest layouts were run again with diagonals. Each from six starts, with every width drawn uniformly between 0.3 and 0.7. That is 84 runs, 42 in each setting.

**How the rule is taken forward.** Each step solves the pressures by over-relaxed relaxation from a warm start, with the segments at the floor out of the solve. Each segment then moves by half the way to the width at which its own signal vanishes at its present flow, or by less if that would raise the cost. The step is a time-scaled form of the rule, with the same rest states. A run stops when every segment inside the box is on the curve to $10^{-8}$, relative. The floor is $10^{-14}$ on the width. Every segment is of unit length, a diagonal one too.

**What held, over all 84 runs.**

- Every run stopped with every segment inside the box on the curve. The largest relative deviation of $|q_e| / w_e^{\alpha}$ from $\kappa$ was $9.8 \times 10^{-9}$ in the plain setting and $6.8 \times 10^{-14}$ in the tube-like one. Over every segment of every run, $\kappa_e$ lay between 1.249999988 and 1.250000001 in the plain setting, and was 1.953125000 throughout in the tube-like one.
- At every one of the 1,564 junctions, meaning every node without a source where exactly three segments were strictly inside the box, the widest segment was the trunk by the signs of the flows and not only by its width. There was no tie. The largest residual $|x^{\alpha} + y^{\alpha} - 1|$ was $3.1 \times 10^{-9}$ in the plain setting and $2.1 \times 10^{-14}$ in the tube-like one.
- The total cost never rose from one state to the next by more than $10^{-12}$ relative, and no step had to be halved.
- No segment reached the cap. At rest no segment at the floor wanted to grow by the flow it would carry.
- A plain run took 33 to 749 steps and a tube-like one 75 to 115.

So the answer to the question the plan posed is yes, for this rule on these lattices: a whole network, grown from demand by one local rule, lands on one curve, with the exponent the physics of the setting predicts. It is exponent 1 in the plain setting and 3, which is Murray's, in the tube-like one.

**The plain setting.** Each layout came to one cost from all six starts.

| Lattice | Drains | Reach $L$ | Inside the box, at the floor | Threefold junctions, fourfold | Cycles among the live segments | Cost at rest |
|---|---|---|---|---|---|---|
| 12 by 12 | three | 13.75 | 264, 0 | 38, 100 | 121 | 17.187500 |
| 12 by 12 | two, at the corners | 16.5 | 264, 0 | 39, 100 | 121 | 20.625000 |
| 12 by 12 | twelve | 14 | 264, 0 | 29, 100 | 121 | 17.500000 |
| 12 by 12 | twelve, graded shares | 13.769231 | 264, 0 | 29, 100 | 121 | 17.211538 |
| 12 by 12, with diagonals | twelve | 11 | 277, 229 | 2, 19 | 121 to 170 | 13.750000 |
| 24 by 24 | twenty-four | 29 | 1104, 0 | 65, 484 | 529 | 36.250000 |
| 24 by 24, with diagonals | twenty-four | 23 | 1201, 961 | 2, 43 | 529 to 770 | 28.750000 |

- Every cost at rest is $\kappa L$, the reach of the lattice times $\kappa$, to within $7.5 \times 10^{-12}$. That is Proposition 15. The reach is found by counting segments on a shortest path from the feed to each drain, and is the same for every start.
- On the square lattice every segment stays alive. Every interior node has four live segments, so the threefold junctions are nodes on the boundary of the lattice. The flow is spread thin: over the plain runs the median live width of a run is 0.012 to 0.042, against a trunk at 0.8. It is one of the flows of least total flow.
- With diagonals, 229 of 506 segments and 961 of 2162 die, and the rest state is a mesh with loops and few threefold junctions. Six starts give the same counts of live and dead segments and the same cost, and a different number of cycles. These rest states are other flows of least total flow: the continuum of Proposition 15.
- The diagonal lattice has the lower cost because a diagonal segment counts as one: the shortest path from the feed to every drain is 11 segments long, against 11 to 17 on the lattice without them.
- The 1,224 junctions of the plain setting lie on the line $x + y = 1$, with $x$ from 0.001 to 0.499.

**The tube-like setting.** Every rest state is a tree.

| Lattice | Drains | Inside the box, at the floor | Threefold junctions, fourfold | Cycles | Cost at rest, over six starts |
|---|---|---|---|---|---|
| 12 by 12 | three | 39 to 45, 219 to 225 | 0 to 2, 0 to 1 | 0 | 71.784534 to 77.212707 |
| 12 by 12 | two, at the corners | 31 to 33, 231 to 233 | 0 to 1, 0 | 0 | 74.226765, 75.178624 and 76.130483 |
| 12 by 12 | twelve | 60 to 90, 174 to 204 | 5 to 8, 0 to 1 | 0 | 80.043040 to 91.634594 |
| 12 by 12 | twelve, graded shares | 46 to 78, 186 to 218 | 3 to 6, 0 to 1 | 0 | 69.794957 to 86.784361 |
| 12 by 12, with diagonals | twelve | 43 to 49, 457 to 463 | 6 to 11, 0 to 2 | 0 | 58.776469 to 62.430116 |
| 24 by 24 | twenty-four | 214 to 301, 803 to 890 | 13 to 19, 0 to 1 | 0 | 194.380494 to 219.582938 |
| 24 by 24, with diagonals | twenty-four | 124 to 155, 2007 to 2038 | 15 to 21, 0 to 3 | 0 | 135.678378 to 146.966164 |

- **The cost depends on the start.** On four of the five layouts on the square lattice, six starts reached six trees with six different costs, the highest 7% to 24% above the lowest. With two drains at the corners, three costs were each reached twice. Which tree is reached is decided by the start, as Proposition 13 says it may be, since the setting is not convex.
- **Each tree is a local minimum with a narrow basin.** Every rest state was nudged twice, by 0.05 up or down at random on every segment, and the rule was taken on from there. All 84 settled again on the curve. 73 came back to the same tree. 11, on six rest states of the 42, came to rest in another tree at a lower cost: by 1.538 on the lattice with graded shares, and by 3.030 to 7.297, which is 5% of the cost, on the 24 by 24 lattice, with and without diagonals. By Proposition 16 these rest states are local minima and not saddles. Their basins are narrow in the widths of the tree: on the lattice with graded shares, the rest state that a nudge of 0.05 leaves comes back from a nudge of 0.02, and from 0.01, 0.003 and 0.001.
- **There are few junctions.** A tree with $n$ drains has at most $n - 1$ branching nodes, and on a lattice two can fall on one node, which is counted as fourfold and is not a junction in the sense of Notes 03. The junction law holds at every one of the 340, but they are few.
- **The trees split nearly evenly.** In the 340 junctions $x$ runs from 0.405 to 0.794 and $y$ up to 0.977. No junction has a small side branch, and the points lie on Murray's curve over the middle of it.

**Beside the mesentery clouds.** The plan set a rule: a run with fewer than ten junctions is not used for the cloud. In the tube-like setting only the twelve runs on the 24 by 24 lattice qualify, with 13 to 21 junctions each, 211 in all. They are drawn beside the two real clouds by `python3 -m growth.cloud RUN`, which reads the real files at run time and copies nothing. No distance between the clouds is defined, and none is claimed. What the figure shows is that the junctions of one designed rule lie on Murray's curve, where those of the mesentery do not (Notes 03). It is a reference for a trained rule to be measured against, and not a model of a real network.

**What this does not show.**

- **Nothing about a trained NCA.** The rule is designed. The width belongs to a segment and not to a cell, and the flows come from a solve of the whole lattice at every step and not from a fixed number of local steps. Both change when the rule becomes an environment for an NCA, and the reference has to be measured again there.
- **Nothing under fixed pressures.** Proposition 14 is proved and checked on one tube, and not simulated.
- **Small lattices, few drains, equal demands.** At most 24 by 24 with 24 drains. The tube-like trees have too few junctions, and split too evenly, to cover the curve. A cloud with small side branches needs more drains and demands that differ more.
- **Lattice artefacts.** On the square lattice without diagonals the plain setting keeps every segment alive and its junctions are boundary nodes. The lattice with diagonals is a different test, in which every segment is one unit long.
- **Lengths, and the way there.** The conductance of a real segment is divided by its length. The traces of the runs are written, but what the network passes through on the way to rest is not studied here.

## Open targets

1. **Whether every rest state in the tube-like setting is a tree.** The runs found trees, the 18 of the check and the 42 of the simulation, and the parallel example shows one of two parallel segments dying. Proposition 16 says that a tree at rest is a local minimum. Whether every local minimum is a tree is open.
2. **The cell form of the state.** The NCA's width will belong to a cell. Its reference cloud is to be measured by running the same rule in that environment.
3. **What selects among the continuum in the plain setting with a linear cost.** The start does. By Proposition 15 the rest states are the flows of least total flow. On the square lattice every run comes to rest with the flow spread over every segment, and with diagonals every run comes to a mesh with loops. Whether the step favours one of these flows over another, and which, is open.
4. **The growth trajectories.** These notes are about rest states. Every run writes its trace, and what the network passes through on the way, and whether that resembles a developing organ, has not been looked at.
5. **Fixed pressures with a cost concave in the conductance**, as in the tube-like setting. Part 3 of Proposition 14 does not apply, and the shape of the set of maxima is not known.
6. **A signal that reads more than the segment**, such as the pressure at its nodes or a conducted response. Then the local exponent differs from place to place, by Notes 03.
7. **Real networks against these clouds**, by band of trunk size, once a distance between two clouds is defined.
8. **The basins of the tube-like minima.** A nudge of 0.05 on every segment left six of the 42 rest states for a tree with a lower cost, and the one that was tried came back from 0.02. What a nudge has to do to leave a basin, and whether a wider basin goes with a lower cost, is open.
9. **A cloud that covers the curve.** The tube-like trees split nearly evenly and have few junctions. Drains that are more, and demands that differ more, on a larger lattice, should give junctions with small side branches.
