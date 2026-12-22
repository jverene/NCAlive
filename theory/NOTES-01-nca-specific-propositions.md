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

## Proposition 1: influence travels only through live cells

*Standard result used:* a local rule has a finite propagation speed (the "light cone").

**Statement.** Let $X_t$ and $X'_t$ be two trajectories of the same rule with the same firing masks. Let $D_t = \{y : X_t(y) \ne X'_t(y)\}$. Then for every $t$:
$$D_{t+1} \subseteq \big(D_t \oplus B\big) \cap \big(A(X_t) \cup A(X'_t)\big), \qquad D \oplus B = \{y : B(y) \cap D \ne \emptyset\}.$$

**Proof.** If $y \notin D_t \oplus B$, the two trajectories agree on $B(y)$, so they compute the same update at $y$. If $y$ is dead in both, both set it to zero. In either case $y \notin D_{t+1}$. ∎

**Plain reading.** The standard cone says a difference spreads by at most $\rho$ cells per step. The alive mask adds a second restriction: a difference can only persist in a cell that is live in at least one of the two runs. No influence passes through space that stays dead in both runs.

**What it changes.**
- In the earlier paper's recovery rollouts (NOTES, 2026-07-24), detached fragments persisted without reattaching or coordinating. Proposition 1 gives a sufficient condition for that: while the space between fragments stays dead, they cannot influence each other. It is not an impossibility theorem. Fragments can come to coordinate if they grow toward each other and the space between them becomes live, or if an external or global field couples them. What a purely local rule cannot do is coordinate across dead space that stays dead. A fix needs one of those coupling routes.
- Common firing masks are required. With independent masks the two states differ everywhere and the statement says nothing.
- If the environment field fed to the cells is computed by a global solver (as in the transport experiment), a local change alters the field everywhere at once. If the solver instead runs a fixed number $k$ of local relaxation steps per NCA step, the bound holds with radius $\rho + k$.
- In the checks, the live-cell restriction is exercised by the propagation test (it reduced the plain cone in 287 of 336 difference-bearing steps on the zero-padded grid). The fragment-isolation test only covers the distance case: every cell of its distant region already lies outside the plain cone.

## Proposition 2: moving the seed is moving the environment

*Standard result used:* an equivariant map has an equivariant pushforward.

**Statement.** Let $G$ be a group of grid symmetries that preserves neighbourhoods (for example translations on a torus), and suppose the rule is $G$-equivariant. Then for masks $(u_t)$ and any $g \in G$, shifting the state, the environment and the masks by $g$ shifts the outcome by $g$. Since independent firing masks have a $G$-invariant law, the morphology law is covariant: $\nu(g\cdot X_0,\ g\cdot e) = g\cdot \nu(X_0,\ e)$.

**Corollary.** $\nu(g\cdot X_0,\ e) = g\cdot \nu(X_0,\ g^{-1}\cdot e)$. Moving the seed by $g$ and moving the environment by $-g$ produce the same outcome, up to the shift $g$.

**Proof.** Induction over steps: each step commutes with $g$ by equivariance; the mask law is unchanged by $g$. ∎

**Plain reading.** Seed placement and environment placement are not two separate things. An organism can only track where things are relative to itself. It cannot be canalized against seed placement while tracking absolute sink placement.

**What it changes.**
- Any canalization or plasticity measure that compares raw grids reports the symmetry as variation. Measures must compare up to $G$: align seeds first, or use observables that ignore placement.
- In the variance decomposition of a response (seed term, environment term, interaction), the two terms are confounded along the symmetry directions unless the symmetry is quotiented out first.
- On a zero-padded grid the boundary breaks translations. NCAlive's PRD (section 6.2) defaults to zero padding and no wrapping, so there seed placement is genuine variation. On a torus it is not. The boundary convention decides which one it is.
