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
