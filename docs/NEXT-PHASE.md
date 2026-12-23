# The next phase: a network grown by a designed rule

This is the plan for the first growth simulation, written before any of it is built. It states the proposition the simulation tests, defines the environment input by input, fixes what will be measured and how results are labelled, and lists the commits in order.

## Purpose and status

- Written by the assistant on 2026-12-22, at the owner's request: "ok document everythign in extreme detail first before we proceed".
- Nothing in this plan has been built. Nothing here is a result.
- Proposition 13 is stated as planned. Its proof is to be written into a fourth note, `theory/NOTES-04`, and checked by a committed script.
- Three scratch runs were made to make sure the plan can work. They are described under "Evidence that the plan can work". They are not results and no number from them is to be quoted as one.
- The owner has not yet said to start.

## The question this phase answers

Proposition 12 of Notes 03 says what exponent one segment gets from its growth signal, with the segment's flow held fixed. In a growing network every flow moves with every radius. So the question is:

**Does a whole network, grown from demand by one local rule, land on one curve, with the exponent that the physics of the environment predicts?**

If it does, two things follow. The physics of the environment sets the exponent before learning enters at all. And the simulation gives the reference that a trained NCA is then measured against. If it does not, the network version of Proposition 12 needs other hypotheses, and it is better to know that before any training.

## What exists already

- **Propositions 9 to 12** of Notes 03: the junction law without directions, the plane and its bound, the noise model, and the growth rule for one segment.
- **A flow solver** in `theory/check_junctions.py`: over-relaxed relaxation of nodal pressures, verified on twenty networks with loops to reach the minimum of dissipation. It takes fixed pressures, not prescribed flows.
- **Real clouds** for the two mesentery networks, read from the files by a committed script.
- **The rules** for keeping real, synthetic and simulated data apart, in `DATASETS.md`.
- **Not yet existing**: any growth simulation; any NCA code; a distance between two clouds; a note on networks with prescribed flows.

## Proposition 13: one curve for a whole network

**Setup.**

- A network of segments $e$ joining nodes. Each segment has conductance $c_e > 0$.
- Prescribed flows at the boundary nodes: $s_v$, with $\sum_v s_v = 0$. A source has $s_v > 0$, a sink $s_v < 0$.
- The flows $q(c)$ are the unique minimiser of the dissipation $D(q, c) = \sum_e q_e^{2} / (2 c_e)$ over all $q$ that conserve flow: at every node $v$, the flow in minus the flow out equals $s_v$.
- **The rule.** Each segment follows the gradient of its own dissipation at its frozen flow, plus the gradient of a cost:
$$\dot c_e = k\left(\frac{q_e^{2}}{2 c_e^{2}} - K'(c_e)\right),$$
with $K$ differentiable, increasing and convex, and $k > 0$.

**Statement.**

1. **The rule is a gradient flow.** $F(c) = D(q(c), c) + \sum_e K(c_e)$ is convex in $c$, and its partial derivative is $\partial F / \partial c_e = -q_e^{2} / (2 c_e^{2}) + K'(c_e)$. So the rule is gradient descent on $F$, and $F$ does not increase along any trajectory.
2. **Every interior equilibrium is on one curve.** At a stationary point of $F$ with every $c_e > 0$, $q_e^{2} = 2 c_e^{2} K'(c_e)$ on every segment.
3. **The exponent.** With $c = r^{\gamma}$ and $K = \lambda r^{\beta}$, for $\gamma > 0$ and $\beta > 0$: $|q_e| = \kappa\, r_e^{\alpha}$ on every segment, with $\alpha = (\gamma + \beta) / 2$ and $\kappa = \sqrt{2 \lambda \beta / \gamma}$. By Proposition 9, at every junction the widest segment is the trunk, there is no tie, and $x^{\alpha} + y^{\alpha} = 1$.
4. **Unused segments shrink.** A segment that carries no flow has $\dot c_e = -k K'(c_e) < 0$. The minimum of $F$ may lie on the boundary $c_e = 0$ for such segments. Segments above zero satisfy part 2.

**Proof, in outline.** For a fixed $q$, each term $q_e^{2} / (2 c_e)$ is convex in $c_e$, and the sum over segments is jointly convex in $(q, c)$. The minimum over $q$ of a jointly convex function on an affine set is convex, so $F$ is convex. Because $q(c)$ is the unique minimiser in $q$, the derivative of $F$ in $c$ is the partial derivative at frozen $q$, which is $-q_e^{2} / (2 c_e^{2})$. Then $\dot F = \sum_e \frac{\partial F}{\partial c_e} \dot c_e = -k \sum_e \left(q_e^{2} / (2 c_e^{2}) - K'(c_e)\right)^{2} \le 0$. A convex function has no stationary point that is not a minimum, and at a stationary point every bracket is zero. For part 3, $K'(c) = \lambda (\beta / \gamma) c^{\beta / \gamma - 1}$, so $q^{2} = (2 \lambda \beta / \gamma) c^{\beta / \gamma + 1} = (2 \lambda \beta / \gamma) r^{\beta + \gamma}$. Part 4 is immediate.

The full proof, with the uniqueness of the minimum when $K$ is strictly convex, goes into Notes 04.

## What Proposition 13 does not say

- **That a simulation reaches the equilibrium.** The statement is about stationary points. A time step that is too large can oscillate. The simulation counts any rise of $F$.
- **Where the junctions are, or how many.** That comes from the layout of sources and sinks, not from the rule.
- **Anything about a trained NCA.** The proposition is about a designed rule. It gives the reference that a trained rule is measured against, which is the question Notes 03 already poses: how far the trained cloud lies from the rewarded optimum, and whether that gap depends on the local signal.
- **Anything under fixed pressures.** See the next section.
- **The same for a cell variable.** If the width is a property of a cell and each edge's conductance is made from the two cells it joins, the cell's equilibrium condition is a sum over its edges, and the per-segment curve does not follow. So the first simulation gives each segment its own variable. The cell form is the NCA's environment and is a later step, with its own reference measured by the same method.

## Boundary conditions: flows first

The owner's design has sinks with demand. In the simulation demand is a prescribed outflow at each sink and a prescribed inflow at the source. That is also the boundary condition under which Proposition 13 holds as stated.

**Why not fixed pressures.** With the pressures at the boundary held fixed, the rule is not a gradient flow of dissipation plus cost. One tube between two reservoirs shows it. With a pressure difference $\Delta p$ and conductance $c$ the flow is $c \Delta p$, the dissipation is $c \Delta p^{2} / 2$, and the total cost $c (\Delta p^{2} / 2 + \lambda)$ increases with $c$. Yet the rule grows the tube whenever $\Delta p^{2} / 2 > \lambda$. The envelope argument fails because the boundary flows move with $c$.

Fixed pressures are not abandoned. By the Dirichlet principle the dissipation is the minimum over potentials of a function linear in the conductances, so it is concave in $c$, and the rule then climbs the concave function $D - \sum_e K$. An interior stationary point satisfies the same curve. This is left for Notes 04 to state and prove, and for a second setting to simulate.

## The environment, input by input

| Quantity | Real mesentery network | Simulation | How the two are compared |
|---|---|---|---|
| Source | one or more inlets among the boundary leaves; the files do not say which | one feed cell with a prescribed inflow | inflow sets the scale, which is never compared |
| Sinks | outlets among the leaves | two or three drain cells with prescribed outflows | |
| Topology | as published | a square lattice with nearest-neighbour edges | not compared |
| Segment radius | diameters as published, in microns | $r_e = c_e^{1/\gamma}$ for each edge | as ratios $x$ and $y$ at a junction |
| Conductance | Poiseuille with length, an approximation at these diameters | $c_e = r_e^{\gamma}$ | $\gamma$ is the setting, not a measurement |
| Flows | need a solution and inlet labels | found by relaxation | known exactly in the simulation |
| Cost | not observed | $K = \lambda r^{\beta}$ per edge | $\beta$ is the setting |

**Definition.**

- **Lattice.** An $n \times n$ square lattice with edges between nearest neighbours. The feed is a cell on the left boundary; the drains are cells on the right boundary. A lattice with diagonals is an option if staircase paths dominate the shapes. The lattice changes the shapes, not the proposition.
- **State.** One conductance $c_e$ per edge, between a floor $\varepsilon$ and a cap of 1. The floor is the background leak of the first experiment: it makes the flow problem solvable from the first step and keeps unused segments at a small conductance instead of zero.
- **Boundary.** Inflow 1 at the feed. Outflows $d_i$ at the drains with $\sum_i d_i = 1$.
- **Width.** $r_e = c_e^{1/\gamma}$.

## Two settings with the same demand

The same lattice, layout and demand in both. Only the physics changes.

| Setting | Conductance | Cost | Predicted exponent | Predicted $\kappa$ | In words |
|---|---|---|---|---|---|
| Plain | $c = r$ | $K = \lambda r$ | 1 | $\sqrt{2 \lambda}$ | the trunk is as wide as its branches together |
| Tube-like | $c = r^{4}$ | $K = \lambda r^{2}$ | 3 | $\sqrt{\lambda}$ | Murray's law |

**The cost coefficient.** It must place the equilibrium below the cap. The segment that carries the whole inflow $Q$ has radius $(Q / \kappa)^{1/\alpha}$ at equilibrium. Choose $\lambda$ so that this radius is at most 0.8. The tube-like setting of the scratch run below was run without this rule and its conduits sat at the cap.

If the two clouds come out on their two predicted curves, that is the first result: the physics sets the exponent, before learning enters at all.

## The growth rule and its time step

- Each step: solve the pressures with the current conductances, then update every edge by
$$c_e \leftarrow \min\big(\max\big(c_e \exp(\rho\, s_e),\ \varepsilon\big),\ 1\big), \qquad s_e = \frac{q_e^{2}}{2 c_e^{2}} - K'(c_e).$$
- The step is in the logarithm of the conductance. It keeps every conductance positive and it has the same stationary points as the differential rule, because $s_e = 0$ is the condition in both. Its rate $\rho$ is stated with each run.
- **One assertion per run.** $F$ after a step is not above $F$ before it, beyond a stated tolerance. The count of steps that break it is written into the summary, and the run is rejected if the count is not zero.
- **Stopping.** When the largest $|s_e|$ over edges above the floor is below a stated tolerance, or after a stated number of steps. Both numbers go into the summary.
- **The pressure solve.** Warm-started from the previous step, to a stated tolerance relative to the total inflow. The first version uses relaxation, as in the committed check script. If it is too slow, conjugate gradients, which is also standard library. NumPy only if neither is enough, and then as a stated dependency.

## What will be measured

1. **One curve.** For every edge above the floor, $\kappa_e = |q_e| / c_e^{\alpha / \gamma}$. The report gives the least, the greatest, the mean and the spread, against the predicted $\kappa$.
2. **The junction law, with known flows.** At every interior node with exactly three edges above the floor: that the widest is the trunk, checked against the signs of the flows and not only against the widths; that there is no tie; and the residual $|x^{\alpha} + y^{\alpha} - 1|$.
3. **The cloud.** Every such junction as a point $(x, y)$ of the plane of Proposition 10, with the curve of the predicted exponent and Murray's curve drawn on the same figure.
4. **The approach.** $F$ against the step, the number of edges above the floor, and the largest $|s_e|$ at the end.
5. **Repetition.** Several layouts, and several initial conductances for each layout. The initial condition is the only source of randomness, and its seed is recorded.
6. **Side by side with the real clouds**, each read from its own file by its own function, labelled, with no distance until one is defined.

## Where results go, and how they are labelled

```
results/growth/<setting>/<layout>/<run>/
  origin.json     rule, settings, lattice, layout, seed, code commit, date
  edges.csv       conductance, flow, width, kappa for every edge
  junctions.csv   x, y, residual, trunk check for every junction
  trace.csv       F and edge counts against the step
  summary.json    the measurements above
  cloud.svg       the cloud with both curves
```

- `results/` is not in git. A number quoted in a note is produced by a committed script and read from a summary file.
- Nothing from `data/` is copied into `results/`. A figure that shows a real cloud and a simulated one is made by a script that reads both at run time, and its title names both files.
- A run without an `origin.json` is not a result.

## Evidence that the plan can work

Three scratch runs on 2026-12-22, in code that is not in the repository. They are recorded here so that the plan's numbers are not a guess, and for no other purpose.

1. **Random networks with loops, fixed pressures.** Ten runs of the committed `random_network`, 1,500 steps. The total cost never rose, and most segments shrank throughout. None had settled. This is the case the section on boundary conditions explains.
2. **The same networks, prescribed flows.** Four completed runs of 4,000 steps, three in the plain setting and one in the tube-like one. The total cost settled by step 2,000 and never rose. On every segment above the floor, $\kappa$ was the same to five decimals and equal to the predicted value: 0.44721 in the plain setting and 0.31623 in the tube-like one, for $\lambda = 0.1$. Each network collapsed to a minimal tree of 6 to 18 segments, with no interior junction, so the junction law was not exercised. The tube-like run took 35 minutes, because without a floor the relaxation is badly conditioned.
3. **A 12 by 12 lattice, one feed, three drains, floor $10^{-4}$.** With $\gamma = \beta = 2$, which predicts an exponent of 2: 195 edges above the floor, $\kappa$ equal to 0.447214 on all of them, and 32 interior junctions. The widest was the trunk at every one, with the flow signs agreeing, and the largest residual was $6 \times 10^{-4}$. The total cost never rose. With the tube-like setting and the same $\lambda$, the conduits sat at the cap, $\kappa$ lay between 0.333 and 0.334 against a predicted 0.316, and there was no interior junction. Each run took about 26 minutes in pure Python.

What these runs say for the plan: the per-segment curve holds at equilibrium under prescribed flows; the junction law holds where there are junctions; the cost coefficient has to keep the equilibrium below the cap; and the pressure solve needs a floor and a faster method than a full relaxation at every step.

## Plan of work, in commits

Notes first, so that the simulation has something to test.

1. `NOTES-04`: title and purpose.
2. Setup: prescribed flows, the rule.
3. Proposition 13, statement.
4. Proposition 13, proof.
5. What it does not say.
6. Fixed pressures: the concave function the rule climbs, stated and proved.
7. `theory/check_network_growth.py`: convexity and the envelope derivative on random networks.
8. The same script: the curve at equilibrium, by settling the rule numerically.
9. The same script: the junction law at equilibrium, with known flows.
10. The same script: the fixed-pressure case.
11. Notes 04: check results.
12. Notes 04: open targets.

Then the simulation, one piece at a time.

13. `growth/lattice.py`: the lattice, edges, feed and drains. With a check.
14. `growth/flow.py`: the pressure solve with prescribed flows, warm start, conjugate gradients. With a check against the committed relaxation on a fixed-pressure problem.
15. `growth/rule.py`: one step, the floor and the cap. With a check that $F$ does not rise.
16. `growth/measure.py`: $\kappa$ per edge, junctions, residuals. With a check on a network built to lie on a curve.
17. `growth/origin.py`: the origin tag and the summary writer. With a check that a run without one is refused.
18. `growth/cloud.py`: the figure, as SVG with the standard library.
19. `growth/run.py`: the command line.
20. One run, plain setting, one layout. Numbers into Notes 04.
21. The tube-like setting on the same layout.
22. A second and a third layout.
23. Several seeds for one layout.
24. The fixed-pressure setting.
25. A side-by-side figure with the two mesentery clouds, by a script that reads both.
26. `docs/RECORD.md`: the phase's entry, with anything that went wrong.
27. `theory/README.md` and `README.md`: updated.

## Risks, and what would change the plan

- **Too few junctions.** The equilibrium may be a minimal tree, as in the second scratch run. Then the layouts move the drains further apart and change their demands, so that a trunk must branch. The number of interior junctions is reported, and a run with fewer than ten is not used for the cloud.
- **The cap binds.** Then the run is repeated with a larger cost coefficient, by the rule in the section on settings.
- **Too slow.** A full relaxation at every step took 26 minutes for a 12 by 12 lattice. Warm starts, a looser inner tolerance and conjugate gradients come first; NumPy only after those.
- **Oscillation.** A step that is too large shows as a rise of $F$, and the run is rejected. The rate is then halved.
- **Lattice artefacts.** Staircase paths on a square lattice. Diagonals are the first remedy, and the lattice is stated in the origin tag either way.
- **Small flows.** Edges near the floor carry small flows that double precision resolves poorly. Every threshold is stated before the run, and the thresholds of Notes 03 are the starting point.
- **Scope.** No training in this phase. The learned NCA needs the cell form of the environment, a training framework, and this phase's reference first.

## What follows this phase

1. **The learned NCA in the same environment**, with the cell form of the state. The question is the gap from the rewarded optimum, and whether it depends on the local signal: unmet demand alone, or flux. This needs PyTorch, as the PRD specifies.
2. **`FlowEstimateV1`, when real directions are needed.** Its shear target builds Murray-like scaling into the flows it estimates, so it can label inlets and give directions but cannot test the junction law. Its program is non-commercial only, so the published method is implemented here and cited.
3. **A distance between two clouds**, by band of trunk size, with law-abiding clouds under rounding as the null.
4. **A rule with context-dependent signal**, as in the Secomb code, on a simulated network: whether one network then lies on more than one curve.

## Decisions for the owner

1. Whether to start this phase.
2. Whether notes before simulation is the right order, or both at once.
3. The lattice: nearest neighbours first, with diagonals as the remedy. This is the assistant's choice unless the owner prefers another.
4. Segments before cells: the first simulation gives each edge its own variable, and the cell form comes with the NCA. This is the assistant's choice, for the reason under "What Proposition 13 does not say".
5. The two decisions still open from before: merging the working branch into `main`, and adding a licence.
