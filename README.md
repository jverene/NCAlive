# NCAlive

Neural cellular automata that keep learning while they run, and a study of whether function alone produces a reproducible shape.

Two lines of work share this repository:

- **NCAlive**, specified in `PRD.md`: an NCA that is never trained and then deployed, but learns during one continuous lifetime without losing its organization.
- **Function-first morphogenesis**: train an NCA to a function with no shape target, see whether the shape it grows into repeats, and state the relation between that shape and the shape of real organs that perform the same function.

What is here on 2026-12-22 is the theory and the data for the second line, and the proof work it needs. No NCA has been trained yet.

## Status on 2026-12-22

- Three theory notes with twelve propositions, each with a proof and a brute-force check or a reason for having none. A fourth note is planned.
- The first real-data result: on two rat mesentery networks, Murray's law with a single exponent is rejected far beyond what rounding of the diameters can explain. The junctions of each network are read as a cloud in a plane, without flow directions.
- Real data downloaded, hashed and documented: Secomb lab microvascular networks, Secomb lab code for reference, and ImageCAS-X.
- A plan for the first growth simulation, written before any of it is built: `docs/NEXT-PHASE.md`.
- A complete record of how the work reached this state, including every mistake and correction: `docs/RECORD.md`.
