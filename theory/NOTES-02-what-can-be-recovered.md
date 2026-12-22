# Notes 02: what can be recovered from the variables the datasets provide

## Purpose and status

The datasets give some variables, not the ones the experiment needs. A vessel-tree dataset gives centerlines and radii. The transport NCA needs the demand at each sink as its input, and produces flows as its output. These notes start the theory for getting the second from the first.

The project owner's analogy: stress is not measured directly, sleep is, and stress can be inferred from sleep if the link between them is known and checkable.

- Written by the assistant on 2026-12-22. The proofs are short and were checked by reasoning.
- The statements were checked on synthetic trees by `theory/check_identification.py`, which prints every assertion it makes. A first run failed on three bugs in the script; after fixing them all assertions held.
- Nobody else has reviewed the proofs. These notes are the seed of a preprint, not a preprint.
