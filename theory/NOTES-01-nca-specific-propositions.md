# Notes 01: four NCA-specific propositions

## Purpose and status

The project owner asked to turn standard ("textbook") results into statements that are specific to neural cellular automata, so that the main experiment papers can cite them instead of carrying the theory inline. These notes are the first pass.

- Written by the assistant on 2026-12-22 and revised the same day after an external review. The proofs are short and were checked by reasoning.
- Propositions 1 to 3 were checked by brute force on a small grid: `theory/check_propositions.py`. It prints every assertion it makes, including the non-vacuity and control conditions. Proposition 4 is algebra and is not simulated.
- Nobody else has reviewed the proofs. These notes are the seed of a preprint, not a preprint.

Each section gives the statement, the proof, a plain reading, and what it changes in the experiments.

## Setup

- A finite grid of cells with $C$ channels. A cell's state lies in $[0,1]^C$ (states are clipped). Channel 0 is alpha.
- Perception radius $\rho \ge 1$: the update of a cell $y$ reads the state on $B(y)$, the square of radius $\rho$ around $y$.
- Alive threshold $\theta$. Define $a(x)(y) = \max_{z \in B(y)} \alpha(x)(z)$ and the live set $A(x) = \{y : a(x)(y) > \theta\}$. Every other cell is dead.
- A firing mask $u \in \{0,1\}^{\text{grid}}$.
- Update with rule $f_\theta$ shared by all cells:
  - if $y \in A(x)$: $\Phi_u(x)(y) = \operatorname{clip}\big(x(y) + u(y)\, f_\theta(Px(y))\big)$, where $Px(y)$ is computed from $x$ on $B(y)$;
  - if $y \notin A(x)$: $\Phi_u(x)(y) = 0$. Dead cells are zeroed.
- A trajectory is $X_{t+1} = \Phi_{u_t}(X_t)$.

Growing Neural Cellular Automata (Mordvintsev et al. 2020) is the case $\rho = 1$, perception by identity, Sobel and Laplacian filters, and a two-layer perceptron for $f_\theta$.
