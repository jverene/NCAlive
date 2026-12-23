# Notes 04: growth of a whole network

## Purpose and status

Notes 03, Proposition 12, says what exponent one segment gets from its growth signal when the segment's flow is held fixed. In a network every flow depends on every width. These notes say what holds when the flows are solved again at every step.

- Written by the assistant on 2026-12-23. They follow a plan written before any simulation was built, `docs/NEXT-PHASE.md`.
- Checked by `theory/check_network_growth.py`, which prints every assertion it makes and solves every linear system exactly. One hundred and twenty-three held on 2026-12-23. The first runs failed on faults in the script, which are listed under Check results.
- Two boundary conditions are treated. With prescribed flows the rule is a gradient flow of dissipation plus cost. With fixed pressures it is not, and it climbs a different function.
- These notes are the seed of a preprint, not a preprint, and have not been through peer review.
