# Notes 01: four NCA-specific propositions

## Purpose and status

The project owner asked to turn standard ("textbook") results into statements that are specific to neural cellular automata, so that the main experiment papers can cite them instead of carrying the theory inline. These notes are the first pass.

- Written by the assistant on 2026-12-22 and revised the same day after an external review. The proofs are short and were checked by reasoning.
- Propositions 1 to 3 were checked by brute force on a small grid: `theory/check_propositions.py`. It prints every assertion it makes, including the non-vacuity and control conditions. Proposition 4 is algebra and is not simulated.
- Nobody else has reviewed the proofs. These notes are the seed of a preprint, not a preprint.

Each section gives the statement, the proof, a plain reading, and what it changes in the experiments.
