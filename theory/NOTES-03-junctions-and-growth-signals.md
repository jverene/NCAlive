# Notes 03: junctions, the plane, and what a growth signal implies

## Purpose and status

Notes 02 reads flows and an exponent from radii on a tree. The real networks have loops, and on them no single exponent holds. These notes say what can still be read, with proofs.

- Written by the assistant on 2026-12-22, after two rounds of review by another model. Points of those reviews that held are incorporated and are named where they matter.
- Checked by `theory/check_junctions.py`, which prints every assertion it makes. Twenty-four held on 2026-12-22. The first runs failed on faults in the script, not in the statements. They are listed under Check results.
- That Murray's law with a single exponent fails in microvascular networks is published work, by Pries, Secomb and co-workers in the 1990s and 2000s. The reviewers found the papers; the assistant has not read them. The failure is not claimed as new. What is offered here is the reading that needs no flow directions, the calibration against rounding, the plane as a benchmark shared by real and simulated networks, and the link from the growth signal to the junction law.
- These notes are the seed of a preprint, not a preprint, and have not been through peer review.

## Setup

- A network of segments. Segment $e$ has radius $r_e > 0$ and flow $q_e$. Flow is conserved at every node.
- **Link.** There are $\alpha > 0$ and $\kappa > 0$ with $q_e = \kappa\, r_e^{\alpha}$ on every segment.
- At a node where three segments meet, order their radii $r_1 \ge r_2 \ge r_3$ and put
$$x = r_3 / r_1, \qquad y = r_2 / r_1,$$
so $0 < x \le y \le 1$. Each such junction is one point of a triangle. Diameters can be used in place of radii; the ratios are the same.

## Proposition 9: the junction law needs no directions and no tree

**Statement.** Suppose the link holds and flow is conserved at every node. At every node where three segments meet:

1. the widest segment carries its flow in the direction opposite to the other two;
2. $r_1 > r_2$: there is no tie for the widest;
3. $x^{\alpha} + y^{\alpha} = 1$.

Conversely, given three radii with $r_1 > r_2$, the equation $x^{a} + y^{a} = 1$ has exactly one solution $a > 0$. A junction where the law holds therefore names the exponent. If $r_1 = r_2$, no $a > 0$ solves it.

**Proof.** The three flows at the node sum to zero, so one of them has the sign opposite to the other two, and its magnitude is their sum. If that were not the widest segment, say it were segment 2, then $r_2^{\alpha} = (|q_1| + |q_3|)/\kappa > r_1^{\alpha}$, against $r_1 \ge r_2$. So it is the widest, and $r_1^{\alpha} = r_2^{\alpha} + r_3^{\alpha}$. If $r_1 = r_2$ then $|q_1| = |q_2|$, so the third flow would be $|q_1| - |q_2| = 0$, against $r_3 > 0$. For the converse: with $x, y < 1$ the sum $x^{a} + y^{a}$ falls strictly from 2 to 0 as $a$ grows, so it crosses 1 once. With $y = 1$ it is always above 1. ∎

**Plain reading.** Nothing in the statement or the proof mentions a tree or a flow direction. Loops change nothing for the junction law. What loops change is Proposition 5 of Notes 02: the terminal demands no longer fix the interior flows by conservation alone. A tie for the widest segment rejects the law at that junction for every exponent. A test that solves each junction for its exponent has to drop ties. A test that evaluates residuals at one exponent keeps them.

**What is and is not new.** Ordering the three vessels by width is standard in morphometry. The contribution is the proof that the law forces that ordering, which makes the test valid on any network, and the result about ties.
