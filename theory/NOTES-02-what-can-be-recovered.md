# Notes 02: what can be recovered from the variables the datasets provide

## Purpose and status

The datasets give some variables, not the ones the experiment needs. A vessel-tree dataset gives centerlines and radii. The transport NCA needs the demand at each sink as its input, and produces flows as its output. These notes start the theory for getting the second from the first.

The project owner's analogy: stress is not measured directly, sleep is, and stress can be inferred from sleep if the link between them is known and checkable.

- Written by the assistant on 2026-12-22. The proofs are short and were checked by reasoning.
- The statements were checked on synthetic trees by `theory/check_identification.py`, which prints every assertion it makes. A first run failed on three bugs in the script; after fixing them all assertions held.
- A review by another model on the same day found the proofs sound and the nineteen assertions holding, and caught one arithmetic slip in the plain reading of Proposition 7, now corrected. Its two smaller points are recorded under Check results. These notes are the seed of a preprint, not a preprint, and have not been through peer review.
- The propositions here assume a tree. Real networks have loops. What still holds on them, read without flow directions, and what a growth rule implies for the exponent, are in `NOTES-03-junctions-and-growth-signals.md`.

## The schema

Every recovery in these notes has four parts.

1. **Link.** An assumed relation between what is observed and what is wanted.
2. **Checkable restriction.** Something the link implies about the observations alone. If it fails on real data, the link is rejected for that dataset.
3. **Recovery.** If the restriction holds, the wanted quantity follows.
4. **Sensitivity.** How measurement error in the observations turns into error in the recovered quantity.

The link plays the part of the stress-to-sleep relation. The restriction is the test that the relation holds. The sensitivity says how far the inference can be trusted.

## Setup

- A rooted tree. The root is the source. Every other node has one incoming edge with radius $r_e > 0$ and flow $q_e \ge 0$.
- Flow is conservative: at every node with children $c_1, \dots, c_k$, $q_v = \sum_i q_{c_i}$. At a leaf, $q$ is the amount delivered.
- **Growth law (the link).** There are $\alpha > 0$ and $\kappa > 0$ such that $q_e = \kappa\, r_e^{\alpha}$ on every edge. This is the steady state of a flow-driven remodelling rule. Murray's law is the case $\alpha = 3$. The exponent is not assumed to be 3.

Notes 01, Proposition 4, says the steady-state relation between conductance and flow depends on which local signal drives growth. The growth law is that relation, read from real data.

## Proposition 5: radii give flows, up to one scale factor

**Statement.** If the growth law holds with exponent $\alpha$, then $q_e / \kappa = r_e^{\alpha}$ on every edge. The flow in every edge, and the demand delivered at every terminal, are read from the radii alone, up to the common factor $\kappa$. If the total inflow $Q$ is measured, then $\kappa = Q \big/ \sum_{\text{leaves}} r^{\alpha}$ and every flow is absolute.

**Proof.** Immediate from the link. ∎

**Plain reading.** This turns a shape dataset into an environment for the NCA: the root is the source and each terminal is a sink with a known demand. No boundary conditions are needed. The network need not be a tree: where there are loops, conservation at a node becomes a check instead of a definition.

## Proposition 6: conservation identifies the exponent

**Statement.** Consider a node whose incoming edge has radius $r_p$ and whose children have radii $a_1, \dots, a_k$ with $k \ge 2$. Let $a$ be the largest child radius and define the normalised residual
$$g(\alpha) = \left(\frac{r_p}{a}\right)^{\alpha} - \sum_i \left(\frac{a_i}{a}\right)^{\alpha}.$$
If the growth law holds with exponent $\alpha^*$, then $g(\alpha^*) = 0$, and that is its only zero.

**Proof.** $r_p^{\alpha^*} = \sum_i a_i^{\alpha^*} > a^{\alpha^*}$, so $r_p/a > 1$ and the first term is strictly increasing in $\alpha$. Every ratio $a_i / a$ is at most 1, so the sum is non-increasing in $\alpha$. A strictly increasing function has at most one zero, and it has one at $\alpha^*$. ∎

**Plain reading.** With exact radii, a single branching point pins down the exponent. With noisy radii, combine branching points. If no single exponent makes the residuals small across a network, the growth law is rejected for that network. That is a finding about the organ, obtained from radii alone.

## Proposition 7: which junctions carry the information

**Statement.** Take a node with two children. Let $a$ be the larger child radius and let $p = a^{\alpha^*} / r_p^{\alpha^*}$ be its share of the flow, so $1/2 \le p < 1$. Then
$$g'(\alpha^*) = \frac{H(p)}{\alpha^*\, p}, \qquad H(p) = -p \ln p - (1-p)\ln(1-p).$$

**Proof.** Differentiate: $g'(\alpha) = \ln(r_p/a)\,(r_p/a)^{\alpha} - \ln(b/a)\,(b/a)^{\alpha}$. At $\alpha^*$ the two powers are $1/p$ and $(1-p)/p$, and the two logarithms are $\tfrac{1}{\alpha^*}\ln\tfrac1p$ and $\tfrac{1}{\alpha^*}\ln\tfrac{1-p}{p}$. Substituting and simplifying gives the stated expression. ∎

**Plain reading.** The exponent is read where a vessel splits into two of comparable size. A junction with a tiny side branch says almost nothing. At $p = 1/2$ the slope is $2 \ln 2 / \alpha^* \approx 1.39 / \alpha^*$. At $p = 0.95$ it is 6.6 times smaller, and at $p = 0.99$, 24 times smaller.

## Proposition 8: the error budget

**Statement (a), flow.** If a radius is measured with a small relative error $\epsilon$, the flow read from it has relative error $\alpha \epsilon$. If the radius error is absolute, an uncertainty $\delta$ in the same units as $r$, the relative flow error is $\alpha \delta / r$. Large vessels give reliable flows. Small ones do not.

*Proof.* $\ln q = \ln\kappa + \alpha \ln r$. ∎

**Statement (b), exponent.** For a two-child junction with larger child's share $p$, and independent radius errors with log standard deviation $\sigma$, the exponent read from that one junction has an error of standard deviation
$$\frac{\alpha^{*2}\, \sigma \sqrt{1 + p^2 + (1-p)^2}}{H(p)}$$
to first order in $\sigma$.

*Proof.* The residual moves by $\delta g = \tfrac{\alpha^*}{p}(\epsilon_p - \epsilon_a) - \tfrac{\alpha^*(1-p)}{p}(\epsilon_b - \epsilon_a)$, whose variance is $\tfrac{\alpha^{*2}}{p^2}\sigma^2\,(1 + p^2 + (1-p)^2)$. The zero moves by $\delta g / g'(\alpha^*)$. ∎

**Plain reading.** At $p = 1/2$ the error is $15.9\, \sigma$, at $p = 0.95$ it is $62.5\, \sigma$, and at $p = 0.99$ it is $226\, \sigma$. With 1% noise on the radii, one balanced junction gives the exponent to about $\pm 0.16$. Pooling is always needed.

For the pooled estimate over a whole tree, these notes give simulation numbers, not a formula.

| Radius noise (log sd) | Exponent error, balanced trees | Exponent error, unbalanced trees |
|---|---|---|
| 0.01 | 0.035 | 0.055 |
| 0.03 | 0.12 | 0.25 |
| 0.10 | 0.68 | 1.03 |

The true exponent is 3. Each cell is 60 trees, each with at least three junctions. From one tree, the exponent is usable only when radius noise is a few percent.

## What this gives for each dataset

| Dataset | Observed | Recovered through Propositions 5 to 8 | Main limit |
|---|---|---|---|
| Secomb mesentery networks | Topology and diameters for two networks, lengths for the 913-segment one; total inflow for both | A demand at each terminal; flows where a flow solution gives the directions | Rat mesentery. Both networks contain loops (cycle ranks 262 and 159), so a junction cannot be oriented from radii alone, and conservation does not derive the flows from the terminal demands |
| ImageCAS-X | Centerlines and lumen masks of 800 coronary trees | Radii, then the exponent and relative flows per tree; the spread of junction shares across patients | CT resolution limits radius accuracy, most for small vessels; smallest vessels missing |
| VesselGraph | 12 mouse brain graphs with radii | The same, across individuals | Extracted from light-sheet microscopy; non-commercial licence |
| OCTA-500 | Retinal projections with vessel masks | Widths and topology; the exponent only where the projection has no false junction | Overlapping layers; no radii supplied |
| HIRROS | Root graphs over time | Growth rates and order of branching; not flows | Widths would be needed |

## How to use it without circularity

The experiment asks whether function alone produces a branching structure. So only what Proposition 5 gives at the terminals may enter the NCA's environment: each visible terminal of the real network is a boundary node, with its demand read from its radius. A leaf that is an inlet is a source, not a sink, and the Secomb files do not say which leaves are inlets. That has to be settled before the environment is built. The radii and flows of the internal segments stay on the scoring side and never reach the loss. If they did, the NCA would be rewarded for copying Murray's law and the test would be circular. The exponent estimated from a real network is a comparison target, not an input.

Propositions 5 to 8 also set the order of the real-data check. The Secomb mesentery networks come first. They are small text files with the topology and diameters of every segment and a measured total inflow, and the group's published flow code can compute segment flows from the same geometry without any growth law. That lets Proposition 5 be tested against something it did not assume: flows read from radii against flows from the code. Only the 913-segment network has segment lengths, which a flow solution needs, and both networks contain loops, so the comparison is between flow magnitudes, not the derivation of flows from terminal demands. ImageCAS-X comes second, for the spread of the exponent and of the junction shares across its 800 trees.

## What it does not give

- **It is a model.** The growth law assumes a steady state and a radius that depends on flow alone. The restriction is checkable, and failing it is informative.
- **Exponents do not transfer across physics.** A 3D tube and a 2D sheet give different exponents. Values can be compared between an NCA and real data only when the physics match. The structure, one exponent plus conservation, can be compared regardless.
- **Visible terminals are not true terminals.** CT and light-sheet data stop before the smallest vessels. The demand recovered at a visible terminal is everything downstream of it.
- **Projections create false junctions.** Where two layers overlap, a crossing looks like a branching point. Its residual should fail conservation. That could separate crossings from branchings. It is not tested.
- **Sizes over time (organoids).** The growth rate as a function of size is recoverable along the sizes visited. Which mechanism produced it is not, unless individuals were grown in different environments.

## Check results

`python3 theory/check_identification.py` ran on 2026-12-22 and all nineteen assertions held.

| Check | Result |
|---|---|
| Proposition 5, 20 trees | Flows reproduced to $10^{-16}$; leaf demands too, once total inflow is given |
| Proposition 6, 333 junctions | Each residual crosses zero exactly once, at the true exponent; the total residual is near zero at exactly one grid point |
| Proposition 7, 330 junctions | Slope formula matches numerical differentiation to $6 \times 10^{-10}$ |
| Proposition 8 (b), one junction, 1,500 trials each | Error sd against prediction: 0.0315 vs 0.0318 at $p = 0.5$; 0.046 vs 0.047 at $p = 0.8$; 0.129 vs 0.125 at $p = 0.95$; 0.469 vs 0.452 at $p = 0.99$. At $p = 0.99$, 193 trials had no root inside the search range, and the 0.469 is for the other 1,307 (note below) |
| Proposition 8 (a), multiplicative noise | Not an independent test. The script forms the flow error as $\alpha$ times the drawn radius error, which is the proposition itself. The six conditions only confirm that the noise has the sd it was drawn with, to within 3.2% |
| Proposition 8 (a), absolute noise of 0.02 | Flow log-error sd 0.068 for large vessels (206) against 0.25 for small ones (660) |
| Pooled exponent | Larger error for unbalanced trees at every noise level |

At $p = 0.95$ and below, every trial had a root. At $p = 0.99$, in all 193 trials without one the noise had made the parent no wider than its larger child, $r_p / a \le 1$. Then $g(\alpha) = (r_p / a)^{\alpha} - 1 - (b/a)^{\alpha} < 0$ for every $\alpha > 0$, so the junction has no exponent at all, whatever the search range. The 0.469 therefore describes the 87% of trials in which a strongly unbalanced junction still carries an exponent. It is not the error of reading such a junction at random.

## Open targets

1. Boundary conditions from partial flow measurements, such as the mouse-brain velocity maps.
2. Separating crossings from branchings by the conservation residual.
3. The same propositions on NCA-grown networks. There the flows are known, so the exponent can be estimated twice, from radii and from flows, and the two should agree.
4. What sizes over time identify about the stopping rule.
