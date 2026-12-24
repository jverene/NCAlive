# The next phase: a network grown by a designed rule

This is the plan for the first growth simulation, written before any of it is built. It states the proposition the simulation tests, defines the environment input by input, fixes what will be measured and how results are labelled, and lists the commits in order.

## Purpose and status

- Written by the assistant on 2026-12-22, at the owner's request: "ok document everythign in extreme detail first before we proceed".
- On 2026-12-22, when it was written, nothing in this plan had been built and nothing here was a result. The sections below are the plan as it was written and are left as they were. What was built against it is under "Status on 2026-12-23".
- Proposition 13 is stated as planned. Its proof is in `theory/NOTES-04`, with a committed check. The statement in the note is written in the widths, where the one below mixes widths and conductances, and it limits uniqueness to the plain setting. The correction was made on 2026-12-23 and is entry 22 of the ledger of mistakes in `docs/RECORD.md`.
- Three scratch runs were made to make sure the plan can work. They are described under "Evidence that the plan can work". They are not results and no number from them is to be quoted as one.
- The owner said "continue" on 2026-12-23. The assistant took that as leave to carry out the plan in its order. When, and what was then left to the assistant, is under "Status on 2026-12-23".

## Status on 2026-12-23

**The go-ahead.** The owner's word was "continue", three times on 2026-12-23. The first came at 03:19, just after the documentation the owner had asked for was finished and committed, and before anything of this phase was built. The assistant had ended its turn without a summary, and noted at the time that the word might mean only "finish your report". It took it as leave to start, and said so: first with the correction to this plan's statement of Proposition 13, then with Notes 04. The other two came while the phase was under way, at 13:16 and at 17:10, and the work went on each time. Nothing in the plan was approved line by line, and the decisions the assistant took under that word are listed at the end of this section.

**Done, in the order of the plan.**

1. Notes 04, with Propositions 13 and 14 proved and a committed check, `theory/check_network_growth.py`. Two more propositions were added on 2026-12-23 and 2026-12-24, after the simulation showed things the plan had not foreseen: see "Not in the plan".
2. The simulation, in `growth/`: commits 14 to 20 of the plan, as `lattice`, `flow`, `rule`, `measure`, `origin`, `cloud` and `run`, with `table` to read every run. Its check is `growth/check_growth.py`.
3. Commits 21 to 24: both settings on five layouts from six starts each, and the two largest layouts again with diagonals. That is 84 runs. Every run has its tag, and all were made by the package at one commit, with a clean tree.
4. Commit 26, the figure beside the mesentery clouds: the script is `growth/cloud.py`. A figure is made when wanted and is not in git.
5. Commits 27 and 28: the record, the readmes and this section.

**Not done.** Commit 25, the fixed-pressure setting. It is the next phase.

**Where the build departed from the plan.**

| The plan said | As built | Why |
|---|---|---|
| The pressure solve by relaxation, with conjugate gradients if that was too slow | Over-relaxed relaxation from a warm start, with the segments at the floor out of the solve | Fast enough: a 24 by 24 lattice in seconds. Conjugate gradients were not needed |
| Euler's step, halved when $F$ would rise | A damped step toward the width each segment wants at its present flow, halved when $F$ would rise | Euler's step crept for tens of thousands of steps along a direction in which $F$ is flat. The damped step is the same rule with a time step of its own for each segment. It has the same rest points, and it is exact in one step on a tree |
| Stop when the largest $\lvert S_e \rvert$ inside the box is small | Stop when every segment inside the box is on the curve to $10^{-8}$, relative | In the tube-like setting the signal falls with the width, so it is small on a thin segment that is far from the curve |
| A floor $\varepsilon$ on the width, small | $10^{-14}$, and a segment at it takes no part in the flow problem | At $10^{-7}$ a dying segment stopped shunting its neighbours, and the cost jumped by more than the guard allows |
| Two or three drain cells | Five layouts: three drains, two corners, twelve drains, twelve drains with graded shares, and a 24 by 24 lattice with twenty-four drains. Diagonals on the two largest | The plan's remedy for too few junctions |
| The mean of $\kappa_e$ among what is reported | The least, the greatest and the spread | At rest $\kappa_e$ is the same on every segment, so a mean would say no more |
| A run with fewer than ten junctions is not used for the cloud | Applied. In the tube-like setting only the twelve runs on the 24 by 24 lattice qualify, with and without diagonals | |
| The report checks that $F$ does not fall when a path is nudged | Every tube-like run is nudged twice, by 0.05 up or down at random on every segment, and the rule is taken on from there. The saddle of two parallel segments is the control in the check | As planned, for the tube-like setting. The plain setting is convex |
| Nothing on the length of a segment | Every segment is of unit length, a diagonal one too | The setup of Notes 04 gives a segment no length |

**Not in the plan.** Two propositions.

- Proposition 15. In the plain setting every run on a lattice came to the same cost from six starts. The reason is elementary. When the cost has the exponent of the conductance, the cost of a segment is at least $\kappa$ times its flow, and the total flow is at least each drain's share times its least count of segments from the feed. So the layout alone sets the cost at rest, and the start decides only which combination of shortest paths is reached.
- Proposition 16. The nudge test found that some rest states in the tube-like setting sit in narrow basins: nudged by 0.05, the rule came back to another tree at a lower cost in 11 of 84 nudges. Every rest state in that setting is a tree. When the cost is of lower degree than the conductance, a tree at rest is a strict local minimum. So these are minima with narrow basins, and not saddles.

**What was found.** In `theory/NOTES-04-network-growth.md`, under "The simulation". In one line: in all 84 runs every segment inside the box came to rest on the curve of the setting's own exponent, and the junction law held at every junction. In the plain setting the layout alone set the cost. In the tube-like setting every rest state is a tree, and which tree, and what cost, depends on the start.

**Decisions the assistant took under the go-ahead.** Notes before simulation. Nearest neighbours first, with diagonals as the remedy. Segments before cells. The five layouts, six seeds, and the lattice with diagonals on the two largest. The size of the nudge. One that the plan did not pose: a floor segment that wants to grow is asked what it would carry before it is allowed to. And what the tag of a run names as its code: the last commit that changed the package, not the head of the repository.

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

- A network of segments $e$ joining nodes. Each segment has a radius-like width $w_e > 0$ and conductance $c_e = w_e^{\gamma}$, with $\gamma > 0$.
- Prescribed flows at the boundary nodes: $s_v$, with $\sum_v s_v = 0$. A source has $s_v > 0$, a sink $s_v < 0$.
- The flows $q(w)$ are the unique minimiser of the dissipation $\tfrac12 \sum_e q_e^{2} / w_e^{\gamma}$ over all $q$ that conserve flow: at every node $v$, the flow in minus the flow out equals $s_v$.
- **The rule.** Each segment follows the gradient of its own work at its frozen flow, with a cost $\lambda w^{\beta}$ per unit of width. This is the rule of Proposition 12, applied segment by segment:
$$\dot w_e = k\, S_e(w), \qquad S_e = \frac{\gamma q_e^{2}}{2 w_e^{\gamma + 1}} - \lambda\beta\, w_e^{\beta - 1}, \qquad \beta > 0.$$

**Statement.**

1. **The rule is a gradient flow.** $F(w) = \tfrac12 \sum_e q_e(w)^{2} w_e^{-\gamma} + \lambda \sum_e w_e^{\beta}$ is continuously differentiable where every width is positive, and its partial derivative is $\partial F / \partial w_e = -S_e(w)$. So the rule is gradient descent on $F$, and $F$ does not increase along any trajectory. The same holds for the rule written in logarithmic form.
2. **Every interior equilibrium is on one curve.** At a stationary point of $F$, $|q_e| = \kappa\, w_e^{\alpha}$ on every segment, with $\alpha = (\gamma + \beta) / 2$ and $\kappa = \sqrt{2 \lambda \beta / \gamma}$. By Proposition 9, at every junction the widest segment is the trunk, there is no tie, and $x^{\alpha} + y^{\alpha} = 1$.
3. **On a closed box.** With every width between a floor and a cap, $F$ attains its minimum. There, every segment strictly between the floor and the cap is on the curve. A segment at the floor has $S_e \le 0$, and one at the cap has $S_e \ge 0$.
4. **Unique in the plain setting.** If $\gamma = 1$ and $\beta \ge 1$, $F$ is convex in $w$. Its set of minima is convex, and a single point if $\beta > 1$.
5. **Not unique in general.** For $\gamma > 1$, $F$ is not convex. Two parallel segments have a symmetric stationary point, and when $\beta < \gamma$ it is a saddle: along the direction in which one grows and the other shrinks, the second derivative of $F$ there is $2 \lambda \beta (\beta - \gamma) w^{\beta - 2}$, which is negative. So the tube-like setting makes parallel paths compete, and the curve holds at every local minimum without the minimum being unique.

**Proof, in outline.** The flows are the solution of a linear system that depends smoothly on the widths, so $F$ is smooth. The derivative of $F$ in the widths has a part through the change of the flows and a part at frozen flows. The first part vanishes: conservation holds for every choice of widths, so the change of the flows adds to no node, and the derivative of the dissipation in the flows is a difference of pressures. What remains is the derivative at frozen flows, which is $-S_e$. Then $\dot F = \sum_e \frac{\partial F}{\partial w_e} \dot w_e = -k \sum_e S_e^{2} \le 0$. At a stationary point every $S_e$ is zero, which is $\gamma q_e^{2} = 2 \lambda \beta w_e^{\gamma + \beta}$. Part 3 is the Kuhn–Tucker condition for a box. For part 4, $q^{2} / (2 w)$ is jointly convex in $(q, w)$, $w^{\beta}$ is convex for $\beta \ge 1$, and the minimum over $q$ of a jointly convex function on an affine set is convex. For part 5, two parallel segments carrying a prescribed flow $Q$ have $F = \tfrac{Q^{2}}{2 (w_1^{\gamma} + w_2^{\gamma})} + \lambda (w_1^{\beta} + w_2^{\beta})$; at the symmetric point $w_1 = w_2 = w$ with $Q = 2 \kappa w^{\alpha}$, its second derivative along $(1, -1)$ is $2 \lambda \beta (\beta - \gamma) w^{\beta - 2}$.

The full proof goes into Notes 04. An earlier version of this section claimed convexity in the conductances for every setting. That was wrong for the tube-like setting, where the cost is a square root of the conductance, and it was corrected on 2026-12-23 while the proof was being written.

## What Proposition 13 does not say

- **That a simulation reaches the equilibrium.** The statement is about stationary points. A time step that is too large can oscillate. The simulation counts any rise of $F$.
- **That the equilibrium is unique.** Only the plain setting is convex. In the tube-like setting parallel paths compete, one wins and the others die. A layout with a symmetry can rest on a saddle if the initial condition has the same symmetry, so the simulation breaks symmetry with its seed.
- **Where the junctions are, or how many.** That comes from the layout of sources and sinks, not from the rule.
- **Anything about a trained NCA.** The proposition is about a designed rule. It gives the reference that a trained rule is measured against, which is the question Notes 03 already poses: how far the trained cloud lies from the rewarded optimum, and whether that gap depends on the local signal.
- **Anything under fixed pressures.** See the next section.
- **The same for a cell variable.** If the width is a property of a cell and each edge's conductance is made from the two cells it joins, the cell's equilibrium condition is a sum over its edges, and the per-segment curve does not follow. So the first simulation gives each segment its own variable. The cell form is the NCA's environment and is a later step, with its own reference measured by the same method.

## Boundary conditions: flows first

The owner's design has sinks with demand. In the simulation demand is a prescribed outflow at each sink and a prescribed inflow at the source. That is also the boundary condition under which Proposition 13 holds as stated.

**Why not fixed pressures.** With the pressures at the boundary held fixed, the rule is not a gradient flow of dissipation plus cost. One tube between two reservoirs shows it. With a pressure difference $\Delta p$ and conductance $c$ the flow is $c \Delta p$, the dissipation is $c \Delta p^{2} / 2$, and the total cost $c (\Delta p^{2} / 2 + \lambda)$ increases with $c$. Yet the rule grows the tube whenever $\Delta p^{2} / 2 > \lambda$. The envelope argument fails because the boundary flows move with $c$.

Fixed pressures are not abandoned. By the Dirichlet principle the dissipation is the minimum over potentials of a function linear in the conductances, so it is concave in the conductances. The rule written in the conductances then climbs dissipation minus cost, and any stationary point satisfies the same curve. That function is concave, with a single maximum, only when the cost is convex in the conductances: the plain setting is, the tube-like setting is not. This is left for Notes 04 to state and prove, and for a second setting to simulate.

## The environment, input by input

| Quantity | Real mesentery network | Simulation | How the two are compared |
|---|---|---|---|
| Source | one or more inlets among the boundary leaves; the files do not say which | one feed cell with a prescribed inflow | inflow sets the scale, which is never compared |
| Sinks | outlets among the leaves | two or three drain cells with prescribed outflows | |
| Topology | as published | a square lattice with nearest-neighbour edges | not compared |
| Segment radius | diameters as published, in microns | the state $w_e$ of each segment | as ratios $x$ and $y$ at a junction |
| Conductance | Poiseuille with length, an approximation at these diameters | $c_e = w_e^{\gamma}$ | $\gamma$ is the setting, not a measurement |
| Flows | need a solution and inlet labels | found by relaxation | known exactly in the simulation |
| Cost | not observed | $\lambda w_e^{\beta}$ per segment | $\beta$ is the setting |

**Definition.**

- **Lattice.** An $n \times n$ square lattice with edges between nearest neighbours. The feed is a cell on the left boundary; the drains are cells on the right boundary. A lattice with diagonals is an option if staircase paths dominate the shapes. The lattice changes the shapes, not the proposition.
- **State.** One width $w_e$ per edge, between a floor $\varepsilon$ and a cap of 1. The floor is the background leak of the first experiment: it makes the flow problem solvable from the first step and keeps unused segments at a small conductance instead of zero.
- **Boundary.** Inflow 1 at the feed. Outflows $d_i$ at the drains with $\sum_i d_i = 1$.

## Two settings with the same demand

The same lattice, layout and demand in both. Only the physics changes.

| Setting | Conductance | Cost | Predicted exponent | Predicted $\kappa$ | In words |
|---|---|---|---|---|---|
| Plain | $c = r$ | $K = \lambda r$ | 1 | $\sqrt{2 \lambda}$ | the trunk is as wide as its branches together |
| Tube-like | $c = r^{4}$ | $K = \lambda r^{2}$ | 3 | $\sqrt{\lambda}$ | Murray's law |

**The cost coefficient.** It must place the equilibrium below the cap. The segment that carries the whole inflow $Q$ has radius $(Q / \kappa)^{1/\alpha}$ at equilibrium. Choose $\lambda$ so that this radius is at most 0.8. The tube-like setting of the scratch run below was run without this rule and its conduits sat at the cap.

If the two clouds come out on their two predicted curves, that is the first result: the physics sets the exponent, before learning enters at all.

## The growth rule and its time step

- Each step: solve the pressures with the current widths, then update every segment by the rule of Proposition 12, $w_e \leftarrow w_e + k \Delta t\, S_e$, clipped to the box $[\varepsilon, 1]$.
- The step is Euler's. It has the stationary points of the differential rule, because $S_e = 0$ is the condition in both. Its size $k \Delta t$ is stated with each run, and halved for that step whenever $F$ would rise.
- **One assertion per run.** $F$ after a step is not above $F$ before it, beyond a stated tolerance. The count of steps that break it is written into the summary, and the run is rejected if the count is not zero.
- **Stopping.** When the largest $|S_e|$ over segments strictly inside the box is below a stated tolerance, or after a stated number of steps. Both numbers go into the summary.
- **The pressure solve.** Warm-started from the previous step, to a stated tolerance relative to the total inflow. The first version uses relaxation, as in the committed check script. If it is too slow, conjugate gradients, which is also standard library. NumPy only if neither is enough, and then as a stated dependency.

## What will be measured

1. **One curve.** For every segment strictly inside the box, $\kappa_e = |q_e| / w_e^{\alpha}$. The report gives the least, the greatest, the mean and the spread, against the predicted $\kappa$.
2. **The junction law, with known flows.** At every interior node with exactly three segments strictly inside the box: that the widest is the trunk, checked against the signs of the flows and not only against the widths; that there is no tie; and the residual $|x^{\alpha} + y^{\alpha} - 1|$.
3. **The cloud.** Every such junction as a point $(x, y)$ of the plane of Proposition 10, with the curve of the predicted exponent and Murray's curve drawn on the same figure.
4. **The approach.** $F$ against the step, the number of segments strictly inside the box, and the largest $|S_e|$ at the end.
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

Three scratch runs on 2026-12-22, in code that is not in the repository. They are recorded here so that the plan's numbers are not a guess, and for no other purpose. They used the conductance as the variable and a logarithmic step, which has the same stationary points as the rule of Proposition 13, since the two gradients vanish together.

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
7. `theory/check_network_growth.py`: the envelope derivative by finite differences, and convexity in the plain setting, on small networks with exact solves.
8. The same script: two parallel segments and their saddle in the tube-like setting.
9. The same script: the curve at a minimum, by descending $F$ to a stationary point.
10. The same script: the junction law at a minimum, with known flows.
11. The same script: the fixed-pressure case on one tube with a series resistor, whose stationary point is known in closed form.
12. Notes 04: check results.
13. Notes 04: open targets.

Then the simulation, one piece at a time.

14. `growth/lattice.py`: the lattice, edges, feed and drains. With a check.
15. `growth/flow.py`: the pressure solve with prescribed flows, warm start, conjugate gradients. With a check against the committed relaxation on a fixed-pressure problem.
16. `growth/rule.py`: one step, the floor and the cap. With a check that $F$ does not rise.
17. `growth/measure.py`: $\kappa$ per segment, junctions, residuals. With a check on a network built to lie on a curve.
18. `growth/origin.py`: the origin tag and the summary writer. With a check that a run without one is refused.
19. `growth/cloud.py`: the figure, as SVG with the standard library.
20. `growth/run.py`: the command line.
21. One run, plain setting, one layout. Numbers into Notes 04.
22. The tube-like setting on the same layout.
23. A second and a third layout.
24. Several seeds for one layout.
25. The fixed-pressure setting.
26. A side-by-side figure with the two mesentery clouds, by a script that reads both.
27. `docs/RECORD.md`: the phase's entry, with anything that went wrong.
28. `theory/README.md` and `README.md`: updated.

## Risks, and what would change the plan

- **Too few junctions.** The equilibrium may be a minimal tree, as in the second scratch run. Then the layouts move the drains further apart and change their demands, so that a trunk must branch. The number of interior junctions is reported, and a run with fewer than ten is not used for the cloud.
- **The cap binds.** Then the run is repeated with a larger cost coefficient, by the rule in the section on settings.
- **Too slow.** A full relaxation at every step took 26 minutes for a 12 by 12 lattice. Warm starts, a looser inner tolerance and conjugate gradients come first; NumPy only after those.
- **Oscillation.** A step that is too large shows as a rise of $F$, and the step is halved until $F$ falls.
- **A symmetric layout.** If the layout and the initial widths share a symmetry, a run can rest on a saddle where two parallel paths stay equal. The seed breaks the symmetry. The report then checks that the largest $|S_e|$ is small and that $F$ does not fall when either path is nudged.
- **Lattice artefacts.** Staircase paths on a square lattice. Diagonals are the first remedy, and the lattice is stated in the origin tag either way.
- **Small flows.** Edges near the floor carry small flows that double precision resolves poorly. Every threshold is stated before the run, and the thresholds of Notes 03 are the starting point.
- **Scope.** No training in this phase. The learned NCA needs the cell form of the environment, a training framework, and this phase's reference first.

## What follows this phase

1. **The learned NCA in the same environment**, with the cell form of the state. The question is the gap from the rewarded optimum, and whether it depends on the local signal: unmet demand alone, or flux. This needs PyTorch, as the PRD specifies.
2. **`FlowEstimateV1`, when real directions are needed.** Its shear target builds Murray-like scaling into the flows it estimates, so it can label inlets and give directions but cannot test the junction law. Its program is non-commercial only, so the published method is implemented here and cited.
3. **A distance between two clouds**, by band of trunk size, with law-abiding clouds under rounding as the null.
4. **A rule with context-dependent signal**, as in the Secomb code, on a simulated network: whether one network then lies on more than one curve.

## Decisions for the owner

1. Whether to start this phase. Taken on the owner's "continue".
2. Whether notes before simulation is the right order, or both at once. Taken: notes first.
3. The lattice: nearest neighbours first, with diagonals as the remedy. Taken as the assistant's choice.
4. Segments before cells: the first simulation gives each edge its own variable, and the cell form comes with the NCA. Taken as the assistant's choice, for the reason under "What Proposition 13 does not say".
5. The two decisions still open from before: merging the working branch into `main`, and adding a licence.
6. Which setting to carry into the NCA's environment, now that both have been simulated.
7. Whether to go on to the fixed-pressure setting as the next phase.
