# Notes 02: what can be recovered from the variables the datasets provide

## Purpose and status

The datasets give some variables, not the ones the experiment needs. A vessel-tree dataset gives centerlines and radii. The transport NCA needs the demand at each sink as its input, and produces flows as its output. These notes start the theory for getting the second from the first.

The project owner's analogy: stress is not measured directly, sleep is, and stress can be inferred from sleep if the link between them is known and checkable.

- Written by the assistant on 2026-12-22. The proofs are short and were checked by reasoning.
- The statements were checked on synthetic trees by `theory/check_identification.py`, which prints every assertion it makes. A first run failed on three bugs in the script; after fixing them all assertions held.
- Nobody else has reviewed the proofs. These notes are the seed of a preprint, not a preprint.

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
