# Theory notes: index

Four notes hold sixteen propositions. Each proposition has a statement, a proof, a plain reading, and a brute-force check or a reason for having none. This page indexes them so that a reader can find a result, its hypotheses and its limits without reading the notes in order.

## How to read the index

- **Needs** lists the hypotheses. A proposition says nothing outside them.
- **Says** is one line. The statement in the notes governs.
- **Checked by** names the script and what it exercises. Each script prints every assertion it makes, with non-vacuity and control conditions, and exits non-zero if one fails.
- **Limit** is what the proposition does not say, as the notes state it.

## The propositions

| No. | Note | Needs | Says | Checked by | Limit |
|---|---|---|---|---|---|
| 1 | [01](NOTES-01-nca-specific-propositions.md) | A local rule, and the same firing masks in both runs | A difference between two runs stays inside the light cone intersected with the cells live in at least one run | `check_propositions.py`: 9 by 9 grid, zero-padded and torus; 336 and 315 steps with a difference, no violation | A sufficient condition. Fragments can coordinate if the space between them becomes live, or through an external field. A global solver in the environment breaks locality unless it runs a fixed number of local steps |
| 2 | 01 | A rule equivariant under a symmetry of the grid | Shifting the seed, the environment and the masks shifts the outcome | `check_propositions.py`: 20 runs on a torus, exact; 20 controls differ | Zero padding breaks translations, so there seed placement is genuine variation |
| 3 | 01 | An alive threshold | Lipschitz inside the margin; a jump at a crossing whenever the live-side output is nonzero; a sub-margin bound | `check_propositions.py`: 300 margin trials, 600 constructed crossings; 200 sub-margin trials | The live pattern at the last time is covered only if the final difference is also inside the margin |
| 4 | 01 | Growth reading only unmet demand, and a conduit that shrinks without signal | No equilibrium has both exact tracking and a conduit | Not simulated. It is algebra; a second model checked the proof | Designed rules in expected-update form, not every trained NCA. A rule that also reads flux escapes it |
| 5 | 02 | The growth law on a tree, $q = \kappa r^{\alpha}$ | Flows and terminal demands are read from radii up to $\kappa$; a measured total inflow fixes $\kappa$ | `check_identification.py`: 20 trees, to $10^{-16}$ | On real networks with loops it is approximate: a median violation of conservation of 12.2% and 16.5% |
| 6 | 02 | The growth law | The normalised residual has one zero, at the true exponent | `check_identification.py`: 333 junctions | Noisy radii need pooling. A junction whose parent is no wider than its larger child has no exponent |
| 7 | 02 | The growth law, two children | The slope at the true exponent is $H(p) / (\alpha p)$ | `check_identification.py`: 330 junctions, to $6 \times 10^{-10}$ | A junction with a tiny side branch says almost nothing |
| 8 | 02 | The growth law, independent radius errors | Flow error is $\alpha$ times radius error; one junction's exponent error is $15.9\sigma$ when balanced and $226\sigma$ near degeneracy | `check_identification.py`: 1,500 trials at each of four shares | First order. The flow-error assertion checks the noise generator, not the proposition |
| 9 | 03 | The link and conservation, on any network | The widest segment is the trunk, there is no tie, and $x^{\alpha} + y^{\alpha} = 1$ | `check_junctions.py`: 20 random networks with loops, 35 junctions; 2,642 circulations all raised dissipation | Junctions carrying under 1% of the largest flow are left out as unresolvable |
| 10 | 03 | The link | Every junction is a point of the plane, and $\alpha \le \ln 2 / (-\ln y)$, with equality exactly when $x = y$ | `check_junctions.py`: 500 random junctions | A bound built into the coordinates. A summary of exponents in bands of $y$ can report the bound as if it were a finding |
| 11 | 03 | Independent errors of standard deviation $\sigma$ on each radius | $\operatorname{Var}(u)$ for the residual, and a calibrated rejection | `check_junctions.py`: mean calibrated residual 195 and 1.7 million on the two mesentery networks | Needs the noise model of each file. The mesentery files are rounded on different grids |
| 12 | 03 | One segment, its flow held fixed | The exponent is $-(r\,\partial H/\partial r)/(q\,\partial H/\partial q)$. A shear set point gives 3, the gradient of work $(\gamma + \beta)/2$, a drifting set point $3 + \beta$ | `check_junctions.py`: six growth rules settled numerically and compared with the formula | The flow is held fixed. The network version is Proposition 13 |
| 13 | [04](NOTES-04-network-growth.md) | The rule of Proposition 12 on every segment, prescribed flows, widths on a box | The rule is a gradient flow of dissipation plus cost. Every segment inside the box is on one curve at a minimum, with exponent $(\gamma + \beta)/2$, so the junction law holds across the network. The plain setting is convex. When $\beta < \gamma$, two parallel segments make a saddle | `check_network_growth.py`: the derivative by finite differences, convexity over 40 pairs, the parallel saddle, and 18 settled runs on three lattices with exact solves | Says nothing about a trained NCA or about a cell variable. The rest state is unique only in the plain setting with a cost of degree above one |
| 14 | 04 | Fixed pressures at some nodes, the rule written in the conductances | The dissipation is concave in the conductances, and the rule climbs dissipation minus cost. A stationary point is on the same curve, and a global maximum when the cost is convex | `check_network_growth.py`: concavity over 30 pairs, the derivative, small steps raising the function, and one tube in series with a resistor at its closed-form rest point | A different landscape from prescribed flows. Not concave when the cost is concave in the conductance, as in the tube-like setting |
| 15 | 04 | The cost with the exponent of the conductance, one feed, no length on a segment | The cost is at least $\kappa$ times the total flow, and the total flow is at least the reach, each drain's share times its least segment count from the feed. In the plain setting every rest state has that cost, and the start decides only which flow of least total flow is reached | `check_network_growth.py`: three lattices from two starts, the cost at rest against $\kappa L$ to $10^{-13}$, the flow at rest of least total flow, and forty random flows never below the reach. `check_growth.py`: five layouts by hand, and the cost at rest equal to $\kappa L$ on three lattices | The rest state has that cost only in the plain setting. For other exponents the bound holds and nothing more |
| 16 | 04 | The cost of lower degree than the conductance, a tree inside the box that joins the feed to every drain, on the curve | A tree at rest is a strict local minimum of the cost. A segment at the floor revived below $\kappa / \Delta$, with $\Delta$ the largest pressure difference there, costs more than it saves | `check_growth.py`: a path of four thin segments with a dead chord, which costs more than it saves up to $\kappa / \Delta$ and less beyond; and a lattice rest state that comes back from a nudge of 0.02 and leaves from one of 0.05 | Nothing for a cost of degree at or above the conductance. Says nothing about which minimum is reached, nor how wide its basin is in the widths of the tree |

## Running the checks

```
python3 theory/check_propositions.py       # 12 assertions, about 3 seconds
python3 theory/check_identification.py    # 19 assertions, about 1 second
python3 theory/check_junctions.py          # 26 assertions, about 2 seconds; reads the two Secomb mesentery files
python3 theory/check_network_growth.py     # 141 assertions, about 2 seconds; imports check_junctions.py
python3 growth/check_growth.py            # 137 assertions, about 15 seconds; the simulation, and one figure beside the mesentery clouds
```

Pure Python 3.12, standard library only. `check_junctions.py` and the last two lines of `growth/check_growth.py` need the downloaded Secomb network files, which `python3 scripts/download.py secomb-networks` fetches; without them those two lines are left out.

## What the notes are and are not

- They are the seed of preprints, one per note, written to be cited from the main experiment papers.
- Notes 01 to 03 were reviewed four times by a second model, whose points are incorporated and named where they matter. Notes 04 has been checked by its script and read by nobody else. None of them has been through peer review.
- That Murray's law fails with a single exponent in microvascular networks is published work by Pries, Secomb and co-workers. Notes 03 says so and does not claim it.
- The history, including every mistake and correction, is in `docs/RECORD.md`.

## What is not here yet

- **The simulation under fixed pressures.** The simulation in `growth/` grows networks under prescribed flows, which is Proposition 13. Proposition 14, with nodes held at fixed pressures, is proved and checked on one tube, and not yet simulated.
- **A figure beside the mesentery clouds is not in git.** It is made when wanted, by `python3 -m growth.cloud RUN`, and names the files it reads.
- **The learned NCA.** Notes 01 give what holds for any NCA with alive masking. Nothing here says what a trained rule does.
- **A distance between two clouds** of junctions.
- **The response-field proposal** the owner brought, which is assessed in `docs/RECORD.md` and not developed here.
