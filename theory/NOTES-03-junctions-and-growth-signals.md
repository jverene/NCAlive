# Notes 03: junctions, the plane, and what a growth signal implies

## Purpose and status

Notes 02 reads flows and an exponent from radii on a tree. The real networks have loops, and on them no single exponent holds. These notes say what can still be read, with proofs.

- Written by the assistant on 2026-12-22, after two rounds of review by another model. Points of those reviews that held are incorporated and are named where they matter.
- Checked by `theory/check_junctions.py`, which prints every assertion it makes. Twenty-six held on 2026-12-22. The first runs failed on faults in the script, not in the statements. They are listed under Check results.
- That Murray's law with a single exponent fails in microvascular networks is published work, by Pries, Secomb and co-workers in the 1990s and 2000s. The reviewers found the papers; the assistant has not read them. The failure is not claimed as new. What is offered here is the reading that needs no flow directions, the calibration against rounding, the plane as a benchmark shared by real and simulated networks, and the link from the growth signal to the junction law.
- These notes are the seed of a preprint, not a preprint, and have not been through peer review.

## Setup

- A network of segments. Segment $e$ has radius $r_e > 0$ and flow $q_e$. Flow is conserved at every node.
- **Link.** There are $\alpha > 0$ and $\kappa > 0$ with $q_e = \kappa\, r_e^{\alpha}$ on every segment.
- At a node where three segments meet, order their radii $r_1 \ge r_2 \ge r_3$ and put
$$x = r_3 / r_1, \qquad y = r_2 / r_1,$$
so $0 < x \le y \le 1$. Each such junction is one point of a triangle. Diameters can be used in place of radii; the ratios are the same. For real data these notes and the scripts use the diameters as published, in microns, and every threshold and every error refers to a diameter.

## Proposition 9: the junction law needs no directions and no tree

**Statement.** Suppose the link holds and flow is conserved at every node. At every node where three segments meet:

1. the widest segment carries its flow in the direction opposite to the other two;
2. $r_1 > r_2$: there is no tie for the widest;
3. $x^{\alpha} + y^{\alpha} = 1$.

Conversely, given three radii with $r_1 > r_2$, the equation $x^{a} + y^{a} = 1$ has exactly one solution $a > 0$. A junction where the law holds therefore names the exponent. If $r_1 = r_2$, no $a > 0$ solves it.

**Proof.** The three flows at the node sum to zero, so one of them has the sign opposite to the other two, and its magnitude is their sum. If that were not the widest segment, say it were segment 2, then $r_2^{\alpha} = (|q_1| + |q_3|)/\kappa > r_1^{\alpha}$, against $r_1 \ge r_2$. So it is the widest, and $r_1^{\alpha} = r_2^{\alpha} + r_3^{\alpha}$. If $r_1 = r_2$ then $|q_1| = |q_2|$, so the third flow would be $|q_1| - |q_2| = 0$, against $r_3 > 0$. For the converse: with $x, y < 1$ the sum $x^{a} + y^{a}$ falls strictly from 2 to 0 as $a$ grows, so it crosses 1 once. With $y = 1$ it is always above 1. ∎

**Plain reading.** Nothing in the statement or the proof mentions a tree or a flow direction. Loops change nothing for the junction law. What loops change is Proposition 5 of Notes 02: the terminal demands no longer fix the interior flows by conservation alone. A tie for the widest segment rejects the law at that junction for every exponent. A test that solves each junction for its exponent has to drop ties. A test that evaluates residuals at one exponent keeps them.

**What is and is not new.** Ordering the three vessels by width is standard in morphometry. The contribution is the proof that the law forces that ordering, which makes the test valid on any network, and the result about ties.

## Proposition 10: the plane, and a bound not to mistake for a finding

**Statement.** Under the link every junction lies on the curve $x^{\alpha} + y^{\alpha} = 1$ of its exponent. On any such curve, since $x \le y$,
$$\alpha \le \frac{\ln 2}{-\ln y},$$
with equality exactly when $x = y$. Murray's law is the curve for $\alpha = 3$. On it the trunk keeps at least $2^{-1/3} \approx 0.794$ of its width, so no Murray junction lies below that.

**Proof.** $2y^{\alpha} \ge x^{\alpha} + y^{\alpha} = 1$, so $y^{\alpha} \ge 1/2$. Take logarithms and divide by $-\ln y$, which is positive. Equality holds exactly when $x^{\alpha} = y^{\alpha}$. On Murray's curve the smallest $y$ is at $x = y$, where $2y^3 = 1$. ∎

**Plain reading.** When the two narrower vessels are similar, the trunk ratio alone fixes the exponent. A summary of exponents in bands of $y$ then reports this bound, not a property of vessels. In the lowest band of the mesentery data that is what happens. In the other bands the exponent sits well below the bound; the table below gives both. The remedy is not a better summary of exponents. It is to stop estimating an exponent for a network, and to compare clouds of junctions in the plane, by trunk size.

**Why pooling gives no single answer.** A pooled exponent is a weighted average over junctions, and the weights depend on which residual is pooled. On the 913-segment network the plain least-squares exponent is 1.82, and the exponent with weights inverse to the noise is 2.38, with an effective count of 60 junctions out of 234. On the 546-segment network they are 1.34 and 2.25. A third pooling, which scores how near the three shares of diameter to a power are to one half, gives 2.00 and 1.51. It agrees with the junction equation at each junction and not across a network. Where the weight falls is seen in the bands of trunk retention in the table below: junctions whose trunk keeps most of its width sit near the bound, the others well below it. The cloud does not lie on one curve, so the average moves with the weights. A reviewer reported 2.15 and 1.76 with weights that were almost uniform, 202 effective junctions out of 234. Almost uniform weights are what an error proportional to the radius gives. The 913 file is rounded in absolute steps of 0.5 µm, so its narrow trunks are measured far worse than its wide ones. Neither pair of numbers should be quoted as the exponent of a network.

## Proposition 11: how noise blurs the curve, and a calibrated rejection

**Statement.** Let each radius carry an independent error with standard deviation $\sigma$, small against the radii. For a junction on the curve at exponent $\alpha$, put $u = 1 - x^{\alpha} - y^{\alpha}$. Then to first order
$$\operatorname{Var}(u) = \frac{\alpha^{2} \sigma^{2}}{r_1^{2}}\left(1 + y^{2\alpha - 2} + x^{2\alpha - 2}\right).$$

**Proof.** $u = (r_1^{\alpha} - r_2^{\alpha} - r_3^{\alpha}) / r_1^{\alpha}$. The numerator vanishes on the curve, so only its variation matters: $\alpha r_1^{\alpha - 1} \delta r_1 - \alpha r_2^{\alpha - 1} \delta r_2 - \alpha r_3^{\alpha - 1} \delta r_3$. Divide by $r_1^{\alpha}$, square, and add the three independent terms. ∎

**Plain reading.** For a candidate exponent, the mean of $u^{2} / \operatorname{Var}(u)$ over junctions is near 1 when the law holds and only measurement scatters it. On the mesentery networks it is about two hundred on one and far more on the other (the table below). Rounding cannot explain the spread.

## Proposition 12: what a growth rule implies for the exponent

**Statement.** Let the radius of one segment follow $\dot r = r\, H(q, r)$ with its flow $q$ held fixed, and let $(q, r)$ be an equilibrium with $\partial H / \partial q \ne 0$. Then along the equilibria
$$\frac{d \ln q}{d \ln r} = -\,\frac{r\,\partial H / \partial r}{q\,\partial H / \partial q} \;\equiv\; \alpha_{\mathrm{loc}}.$$

1. **Shear set point.** $H = \ln\big(q / (\tau^* r^3)\big)$ gives $\alpha_{\mathrm{loc}} = 3$.
2. **Gradient of work.** $H = -k\, \partial E / \partial r$ with $E = q^{2} r^{-\gamma} / 2 + \lambda r^{\beta}$ and $\beta > 0$ gives $\alpha_{\mathrm{loc}} = (\gamma + \beta) / 2$.
3. **Set point that drifts with size.** $H = \ln\big(q / (\tau^*(r)\, r^3)\big)$ with $\tau^*(r) \propto r^{\beta}$ gives $\alpha_{\mathrm{loc}} = 3 + \beta$.
4. **Corollary.** With Poiseuille conductance, $\gamma = 4$, every admissible cost gives $\alpha_{\mathrm{loc}} > 2$. If $\beta \le 0$ there is no equilibrium at a finite radius.

**Proof.** Differentiate $H(q(r), r) = 0$: $\partial_q H\, dq + \partial_r H\, dr = 0$, and multiply by $r / q$. For 1, $\partial_q H = 1/q$ and $\partial_r H = -3/r$. For 2, an equilibrium satisfies $\lambda \beta r^{\beta - 1} = (\gamma / 2)\, q^{2} r^{-\gamma - 1}$. Putting this into the second derivatives of $E$ gives $r\, \partial_r H = -k\, (\gamma / 2)\, (\gamma + \beta)\, q^{2} r^{-\gamma - 1}$ and $q\, \partial_q H = k \gamma\, q^{2} r^{-\gamma - 1}$. For 3, as for 1 with $3 + \beta$ in place of 3. For 4, $E$ is non-increasing in $r$ when $\beta \le 0$, so it has no interior minimum and $H \ge 0$ everywhere. ∎

**Plain reading.** The exponent a segment shows is decided by two things: how the signal the cell reads scales with radius, and how much its set point drifts with size. A rule that follows the gradient of the work lands on the optimum of that work. A rule that compares wall shear stress with a fixed target is Murray's law in one line.

**What it does not say.** The flow is held fixed while the radius relaxes. In a network every flow depends on every radius. A rule whose signal depends on context, such as pressure or a conducted signal from neighbouring segments, has a different local exponent at different places, and the cloud does not lie on one curve. That is a mechanism for spread, not a theorem about any network. The adaptation rule in the Secomb lab's code reads shear stress, pressure and a conducted metabolic term, so it is of that kind.

**With Proposition 4 of Notes 01.** The gradient of the work reads flux. Proposition 4 says that a rule reading only unmet demand cannot keep a conduit and track demand at the same time. Together they say what the NCA experiment should vary: the local growth signal.

## The two mesentery networks as clouds

| | 913 segments, rounded to 0.5 µm | 546 segments, rounded to 0.01 µm |
|---|---|---|
| Junctions with a trunk 15 µm or wider | 327 | 131 |
| Exact ties for the widest | 93 | 1 |
| Least-squares exponent over the other junctions | 1.82 | 1.34 |
| Exponent with weights inverse to the noise | 2.38, effective 60 of 234 | 2.25, effective 59 of 130 |
| Median of the exponent solved junction by junction | 2.38 | 1.86 |
| Robust spread of that exponent from junction to junction, 1.4826 times the median absolute deviation | 0.83 | 0.81 |
| Exponent that brings the three shares nearest to one half, the direction-free score | 2.00 | 1.51 |
| Median exponent as a share of the bound, trunk keeping 90–100%, 75–90%, 55–75% of its width | 0.23, 0.57, 0.87 | 0.12, 0.40, 0.64 |
| The same medians as exponents, with the junctions in each band and the ties among them | 2.72 (199, 93 ties), 2.38 (91, 0), 1.61 (37, 0) | 2.10 (74, 1), 1.54 (42, 0), 1.14 (13, 0) |
| Junctions where no Murray trunk can be, keeping under 79.4% of its width | 55 of 234 | 21 of 130 |
| Mean calibrated residual at the least-squares exponent | 195 | 1.7 million |
| Median violation of conservation if flows are read from radii at Murray's exponent | 12.2% | 16.5% |

The single-exponent law is rejected far beyond rounding. The exponent a pooled estimate returns moves by half a unit to nearly a whole unit with the weighting. About a fifth of the wide junctions lie in a part of the plane that Murray's curve cannot reach.

Proposition 5 of Notes 02 survives as an approximate recovery. Demands read from radii miss conservation by a median of 12 to 17%. For a noisy environment that is usable. For anything finer, flows are needed.

## Flows: what a solution needs, and directions without inlet labels

- With lengths and conductances $c_e$, the flows are those that minimise dissipation $\sum_e q_e^{2} / (2 c_e)$ subject to conservation. They are reached by relaxing the pressure at each free node toward the conductance-weighted mean of its neighbours. The check script uses over-relaxation and converges in a few hundred sweeps on networks of about forty nodes.
- Poiseuille's law with a constant viscosity is an approximation at these diameters. The Secomb lab's code uses an in-vivo law in which apparent viscosity falls in small vessels. A reviewer ran that law. The effective conductance power is above 4 in small vessels and 4 in large ones, which by Proposition 12 pushes the exponent of small vessels above 3. That is a lead for the small vessels. It does not bring wide vessels below 3.
- The 1990 file is the same network as the 913-segment file: same end nodes and diameters for all 913 segments, with lengths added (`scripts/inspect_secomb.py`). A flow solution on that network has its lengths.
- The files do not say which boundary leaves are inlets. With a feed pressure and drain pressures the solution is fixed. Without the labels, the lab's own method for incomplete boundary conditions still gives directions (Fry, Lee, Smith and Secomb 2012, `FlowEstimateV1`). It minimises the squared deviations of nodal pressures and of segment shear stresses from target values, subject to conservation. The parameters shipped with it use a target pressure of 31 mmHg and a target shear of 63.5 dyn/cm². Two target values take the place of the missing labels. This has not been run here.

## What this gives the experiment

1. **Benchmark.** A cloud of junctions in the plane, for each band of trunk size, for each real network. Not an exponent.
2. **Prediction before training.** $(\gamma + \beta) / 2$ is the optimum of the energy the environment rewards. A trained NCA resting at an equilibrium with an exponent below 2 is not minimising Poiseuille dissipation plus a positive-power cost.
3. **The question to ask of a trained NCA.** How far its cloud lies from the rewarded optimum, and whether that gap depends on the local growth signal it was given.
4. **A check available only on the simulated side.** The flows of an NCA-grown network are known, so the first claim of Proposition 9, that the widest segment is the trunk, can be tested there directly.

## Check results

`python3 theory/check_junctions.py` ran on 2026-12-22 and all twenty-six assertions held.

| Check | Result |
|---|---|
| Proposition 9, 20 random networks with loops | 35 junctions with a flow large enough to resolve: no ties, none with another segment as trunk, none off the curve to $10^{-8}$. Conservation to $10^{-10}$ of the largest flow |
| Minimum of dissipation | 2,642 circulations around fundamental cycles, every one raised dissipation |
| Proposition 10 | 500 random junctions never exceed the bound. With $x = y$ the exponent equals the bound to $2 \times 10^{-15}$. A tie has no exponent |
| Proposition 12, shear set point | 3.0 from the equilibria and 3.0 from the formula |
| Proposition 12, gradient of work | $(\gamma, \beta)$ of (4, 2), (4, 0.5), (3, 1) and (4, 1) give 3.0, 2.25, 2.0 and 2.5, both ways |
| Proposition 12, drifting set point | 3.6 from the equilibria and 3.6 from the formula |
| Proposition 12, no cost term | After 20,000 steps the radius has not settled and the signal is still positive |
| Rounding grids | Every diameter in the 913 file is a multiple of 0.5 µm and every diameter in the 546 file is a multiple of 0.01 µm. These are the steps the noise model uses |
| Mesentery networks | The table above |

Faults in the first runs of the script, all in the tests and none in the statements: a tie tested with the wrong pair of ratios; an energy difference lost in the rounding of a large total; tolerances set below what double precision delivers; junctions with flows too small to resolve or with a blind end, which carries no flow and has no radius under the law; and an error on the radius applied to diameters, which made the calibrated residual four times too large in an earlier version of this table.

## Open targets

1. A distance between two clouds, with clouds generated under the link and then rounded as the null.
2. Run the target-minimising flow estimate on the 913 network, and compare its directions with the ordering of Proposition 9.
3. NCA-grown networks: their clouds against the mesentery clouds, and the widest-is-trunk check with known flows.
4. Whether a rule with context-dependent signal, as in the Secomb code, puts one network on more than one curve, shown on a simulated network.
