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
