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
