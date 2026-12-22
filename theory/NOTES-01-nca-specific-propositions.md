# Notes 01: four NCA-specific propositions

## Purpose and status

The project owner asked to turn standard ("textbook") results into statements that are specific to neural cellular automata, so that the main experiment papers can cite them instead of carrying the theory inline. These notes are the first pass.

- Written by the assistant on 2026-12-22 and revised the same day after a review by another model. The proofs are short and were checked by reasoning.
- Propositions 1 to 3 were checked by brute force on a small grid: `theory/check_propositions.py`. It prints every assertion it makes, including the non-vacuity and control conditions. Proposition 4 is algebra and is not simulated.
- A second review by another model on the same day re-ran the script with all twelve assertions holding and found the proof of Proposition 4 sound. It brought no correction for these notes.
- These notes are the seed of a preprint, not a preprint, and have not been through peer review.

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

## Proposition 3: alive masking makes development piecewise smooth

*Standard result used:* Lipschitz maps compose, and a finite composition of Lipschitz maps is Lipschitz (the "finite-horizon continuity" theorem of the earlier proposal).

**Statement (a). Within one live pattern.** If $y$ is live in both $x$ and $x'$, then $\|\Phi_u(x)(y) - \Phi_u(x')(y)\|_\infty \le (1 + u(y)\lambda)\,\|x - x'\|_{B(y),\infty}$, where $\lambda$ is the Lipschitz constant of $f_\theta \circ P$ in the sup norm.

**Statement (b). Across the threshold.** Fix $x$ with $y$ dead, so $\Phi_u(x)(y) = 0$. Let $x'_k \to x$ be a sequence of states with $y$ live. Then $\|\Phi_u(x)(y) - \Phi_u(x'_k)(y)\|_\infty = \|\Phi_u(x'_k)(y)\|_\infty \to \|\Phi_u^+(x)(y)\|_\infty$, the norm of the live-side limiting output. The step map is discontinuous at the threshold crossing whenever that limit is nonzero. Not every crossing produces a jump: if the live-side output also tends to zero, the map is continuous there.

**Margin.** For a state $x$ define $\mu(x)$ as the smallest distance from $\theta$ of any cell's local maximum $a(x)(y)$, on either side.

**Lemma (sub-margin stability).** Let $\varepsilon_s = \|X_s - X'_s\|_\infty$ for two trajectories with the same masks. If $\varepsilon_s < \mu(X_s)$ for every $s = 0, \dots, T-1$, then both trajectories have the same live pattern at times $0, \dots, T-1$, and $\varepsilon_T \le (1 + \lambda)^T \varepsilon_0$. The live pattern at time $T$ is covered only if $\varepsilon_T < \mu(X_T)$ also holds.

**Proof.** Clipping is 1-Lipschitz and the residual update adds the states, which gives (a). For (b), the dead side outputs zero and the live side outputs the cell's next state. For the lemma: $\varepsilon_s < \mu(X_s)$ means no local maximum can cross $\theta$, so the live pattern at time $s$ is unchanged, and then (a) applies at every cell to pass from $s$ to $s+1$. ∎

**Plain reading.** There are two regimes of response to a perturbation. Inside the margin, the response is continuous and bounded. When the margin is crossed, a cell is born or dies and the outcome can jump by the full state range. The margin is the canalization quantity for an NCA.

**What it changes.**
- The finite-horizon Wasserstein continuity theorem of the earlier proposal is false as stated for NCAs with alive masking. The lemma above is the correct version, and it is conditional on the margin.
- Abrupt changes in morphology can be births and deaths of cells. In the language of piecewise-smooth dynamical systems these are discontinuity-induced (border-collision) events.
- Canalization should be measured as the margin along a trajectory, not as a Lipschitz constant of the whole map.
- The half-alpha cells seen at wound sites in the earlier paper are low-margin cells.
- A testable prediction, not a consequence: rules trained with damage or with modulation during training may hold a larger margin than rules trained without. This can be checked on the stored rollouts by plotting alpha against $\theta = 0.1$.

## Proposition 4: exact tracking, pruning and a maintenance cost cannot all hold

*Standard result used:* a leaky integrator has a steady-state offset (elementary integral control).

**Theorem (general form).** Let $c(y,t) \in [0, c_{\max}]$ be the conductance of a growth channel, evolving by
$$\dot c(y) = G\big(w(y;c),\, c(y)\big),$$
under two hypotheses.

- (H1) Signal-only growth. The rule reads one functional signal, the unmet-demand signal $w(y;c) \ge 0$, and $w(y;c) = 0$ for every $y$ whenever demand is met exactly.
- (H2) Maintenance. $G(0, r) \le -\kappa(r)$ for every $r > 0$, with $\kappa(r) > 0$. A conduit that receives no signal shrinks.

Then no equilibrium has both exact tracking and a conduit. If $c^*$ is an equilibrium and demand is met exactly, then $c^*(y) = 0$ for every $y$.

**Proof.** At exact tracking $w = 0$, so $\dot c(y) = G(0, c^*(y)) \le -\kappa(c^*(y)) < 0$ wherever $c^*(y) > 0$. That contradicts $\dot c = 0$. ∎

Under H1 and H2, pruning (H2 acting on a conduit that has lost its signal) and exact tracking exclude each other.

**Corollary (linear model).** For $\dot c(y) = \gamma\, w(y;c)\, \pi(y) - \mu\, c(y)$ with $\pi > 0$ and $\gamma > 0$:

1. $\mu = 0$: $c$ never decreases, and it stops changing at a site only when the signal there is zero. Nothing is pruned.
2. $\mu > 0$: at an equilibrium $c^*$, $w(y;c^*) = \mu\, c^*(y) / (\gamma\, \pi(y))$. The signal left over at equilibrium is proportional to the cost rate. If $w = K\sigma$ with $K$ invertible, the unmet demand left over is $\sigma^* = (\mu/\gamma)\, K^{-1} \mathrm{diag}(1/\pi)\, c^*$, also proportional to $\mu$.

*Proof.* Read off the equation in each case. ∎

**The hypothesis is necessary.** If the rule also reads flux, all three can hold. Take one tube with conductance $c$, a sink of demand $d$ that absorbs $\min(\beta c, d)$, and the rule $\dot c = \gamma \min(\beta c, d) - \mu c$ with $\gamma\beta > \mu$. Then:

- $c^* = \gamma d / \mu$ is the only nonzero equilibrium, and it lies above $d/\beta$;
- it is stable: the right-hand side is positive below $c^*$ and negative above;
- it delivers exactly $d$, for every $d > 0$;
- a tube with no flux decays to zero;
- the cost rate $\mu c$ is present.

*Proof.* For $c < d/\beta$ the right-hand side is $(\gamma\beta - \mu)c > 0$. For $c \ge d/\beta$ it is $\gamma d - \mu c$. ∎

So the trilemma holds for signal-only rules, and the way out is a signal that stays informative when demand is met. In the example that signal is the demand-capped flux, which equals the demand at exact tracking.

**Scope.** This is a statement about designed growth rules in their expected-update form. It is not a theorem about every NCA trained on a reward with a material cost, because training can find rules that read other local quantities. It tells the experiment what to look for: a trained NCA that both tracks demand and prunes must be reading a signal that is still informative when demand is met.

**Plain reading.** A conduit that grows only where demand is unmet cannot keep itself alive once demand is met, unless it is free to keep. Free conduits are never pruned.

**What it changes.**
- The first-experiment design pairs a reward that saturates at demand with a material cost. Proposition 4 says a rule driven only by unmet demand cannot have exact tracking and pruning at once. Under leak, the residual error is proportional to cost over gain.
- In the NCA the removal rule is the alive mask of Proposition 3: a cell leaves the organism when alpha falls below the threshold. So "decays to zero" becomes "is removed" once the growth channel is tied to alpha.
- The steady-state relation between conductance and flow depends on which local signal drives growth. Flux-driven growth gives one relation, unmet-demand-driven growth another. So a branching law is a signature of the growth signal, not of the function alone. The NCA experiment can test this by training with different local growth signals for the same function.
- A switched decay (decay only while demand is met) is not analyzed here.

## Check results

`python3 theory/check_propositions.py` ran on 2026-12-22 after the revision and all twelve assertions held.

| Check | Result |
|---|---|
| Proposition 1, zero-padded grid | 336 steps with a difference, 0 violations; in 287 of them live cells reduced the cone |
| Proposition 1, torus | 315 steps with a difference, 0 violations; in 280 of them live cells reduced the cone |
| Fragment isolation (distance case) | 20 runs, all with a difference somewhere, 0 violations |
| Proposition 2, torus | 20 runs, exact match with masks shifted; all 20 control runs differed with masks not shifted |
| Margin | 300 trials: 0 sub-margin changes altered the live pattern; 600 of 600 constructed crossings flipped their cell |
| Sub-margin bound | 200 trials, 195 met the hypothesis throughout, 0 violations |
| Jump at the threshold | input difference $2 \times 10^{-9}$; 20 of 20 rules showed a nonzero jump, the largest being 1.0 |

## Open targets

Harder results that these notes do not contain:

1. A contraction exponent for trained rules, and its relation to the margin. This would turn the lemma into a statement about regeneration: which lesion sizes are repaired.
2. A classification of border-collision events during regeneration, matching the lesion-radius curves of the earlier paper.
3. Selectivity: conditions under which a rule is insensitive to seed and noise but responds linearly to demand.
4. Response susceptibility: the first-order response of an observable to a small environmental change.
5. The switched-decay rule of Proposition 4: whether it settles, oscillates, or slides along the boundary where demand is met.
