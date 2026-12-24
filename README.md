# NCAlive

Neural cellular automata that keep learning while they run, and a study of whether function alone produces a reproducible shape.

Two lines of work share this repository:

- **NCAlive**, specified in `PRD.md`: an NCA that is never trained and then deployed, but learns during one continuous lifetime without losing its organization.
- **Function-first morphogenesis**: train an NCA to a function with no shape target, see whether the shape it grows into repeats, and state the relation between that shape and the shape of real organs that perform the same function.

What is here on 2026-12-23 is the theory and the data for the second line, the proof work it needs, and the first growth simulation, by a designed rule. No NCA has been trained yet.

## Status on 2026-12-23

- Four theory notes with sixteen propositions, each with a proof and a brute-force check or a reason for having none. The fourth says what holds when a whole network is grown by a designed local rule.
- The first real-data result: on two rat mesentery networks, Murray's law with a single exponent is rejected far beyond what rounding of the diameters can explain. The junctions of each network are read as a cloud in a plane, without flow directions.
- Real data downloaded, hashed and documented: Secomb lab microvascular networks, Secomb lab code for reference, and ImageCAS-X.
- The first growth simulation, built as planned in `docs/NEXT-PHASE.md`: `growth/`. In both settings a network grown by the designed rule comes to rest on the curve that the physics of the setting predicts. The numbers are in Notes 04, under "The simulation".
- A complete record of how the work reached this state, including every mistake and correction: `docs/RECORD.md`.

## Layout

```
PRD.md                 the NCAlive specification, version 0.1
DATASETS.md            what public data exists for comparing simulated and real organs, and why
docs/DATA.md           every downloaded file: format, units, conventions, provenance of every number
docs/RECORD.md         the record of the work, 2026-12-20 to 23
docs/NEXT-PHASE.md     the plan for the first growth simulation, and its status now that it is built
theory/                four notes with propositions and proofs, an index, and four check scripts
growth/                the growth simulation: lattice, solver, rule, measurement, tag, figure, command line
scripts/               download, inspect, and a first look at the mesentery junctions
data/                  downloaded data, not in git, except data/MANIFEST.md
results/               simulated outputs, not in git; never mixed with data/
```

## Reproduce the checks

Python 3.12 and nothing else. The scripts use only the standard library.

```
python3 theory/check_propositions.py      # 12 assertions, about 3 seconds
python3 theory/check_identification.py   # 19 assertions, about 1 second
python3 scripts/inspect_secomb.py        # 12 assertions; needs the Secomb network files
python3 theory/check_junctions.py         # 26 assertions; needs the Secomb network files
python3 theory/check_network_growth.py    # 141 assertions, about 2 seconds
python3 growth/check_growth.py            # 137 assertions, about 15 seconds; needs the Secomb network files
```

Each script prints every assertion with PASS or FAIL and exits non-zero if one fails. `docs/RECORD.md` records which assertions failed on the way to these versions and why.

The two mesentery files that the last three scripts read are small. Fetch just them and their companions:

```
python3 scripts/download.py secomb-networks
```

## Run the growth simulation

The same Python and nothing else. A run takes from half a second on a 12 by 12 lattice to half a minute on a 24 by 24 one with diagonals. A tube-like run is then taken on twice more from its rest state, nudged, to ask whether that state is a minimum.

```
python3 -m growth.run tube-like twelve-drains 1     # one run, to results/growth/tube-like/twelve-drains/seed-1
python3 -m growth.run plain three-drains 2 --diagonals
python3 -m growth.table                              # every tagged run under results/growth, read from its summary
python3 -m growth.cloud results/growth/tube-like/twelve-drains/seed-1   # its cloud beside the two mesentery clouds
```

The settings are `plain` and `tube-like`; the layouts are in `growth/lattice.py`; `--diagonals` joins diagonal neighbours too. Each run folder holds its tag, its summary, its segments, its junctions, its trace and its cloud. Nothing goes into it without a tag that says the network is simulated, and a folder without a tag is refused on reading. `results/` is not in git.

## Get the data

`scripts/download.py` needs curl and git on the path. Run one step at a time:

```
python3 scripts/download.py secomb-networks    # ten network files from the Secomb lab site
python3 scripts/download.py secomb-code        # shallow clones of four Secomb lab repositories
python3 scripts/download.py imagecas-x         # the ImageCAS-X archive, 934 MB, md5 checked
python3 scripts/download.py imagecas-x-unpack  # unpack it; nothing in it is run
```

Each step records what it fetched, with a SHA-256 hash, in `data/MANIFEST.md`. Nothing under `data/` is committed except that file.

| Data | What it is | Terms |
|---|---|---|
| Secomb lab networks | Rat mesentery, 546 and 913 segments, with end nodes and diameters; five small 3D networks with coordinates and lengths; one brain network with a flow per segment | Open; cite the papers |
| Secomb lab code | Four repositories, cloned for reference only | No licence file. `FlowEstimateV1` states non-commercial use with acknowledgement in its README. None has been compiled or run |
| ImageCAS-X | 800 coronary CT angiography scans with centrelines, lumen masks and surface meshes | CC BY 4.0 |

What each file contains, line by line, is in `docs/DATA.md`.

## Theory at a glance

The notes turn standard results into statements specific to NCAs and to vessel networks. `theory/README.md` indexes all sixteen propositions with their hypotheses and limits.

- **Notes 01, NCA-specific propositions.** Influence travels only through live cells. Moving the seed is moving the environment. Alive masking makes development piecewise smooth. A rule that reads only unmet demand cannot keep a conduit and track demand at the same time.
- **Notes 02, what can be recovered from radii.** Radii give flows up to one scale factor. Conservation identifies the exponent. Balanced junctions carry the information. The error budget follows.
- **Notes 03, junctions and growth signals.** The junction law needs no flow directions and no tree. Each junction is a point in a plane, with a bound not to mistake for a finding. Noise blurs the curve in a way that can be calibrated. A growth rule's local signal decides the exponent.
- **Notes 04, growth of a whole network.** A network grown from demand by that rule comes to rest on one curve, with the exponent the physics of the environment predicts. The plain setting is convex. In the tube-like setting parallel paths compete, and which one wins depends on the start. With a cost of the same exponent as the conductance, the layout alone sets the cost at rest. In the tube-like setting a tree at rest is a strict local minimum. Under fixed pressures the rule climbs a different function.

The notes are seeds of preprints and have not been through peer review. Notes 01 to 03 were reviewed four times by a second model.

## Data at a glance

Two facts shaped the theory and the plan.

- **The real networks have loops.** 262 independent loops in the 913-segment network and 159 in the 546-segment one. Flow directions cannot be read from radii by conservation alone. That forced the direction-free reading of Notes 03.
- **No single exponent fits.** Pooled estimates move by half a unit to nearly a whole unit with the choice of weighting. This failure is published work by Pries, Secomb and co-workers and is not claimed as new. The mesentery networks are used as a benchmark cloud, not as a law.

## Conventions

- **Keep data apart.** Real data is read only, in `data/`. Simulated outputs go in `results/` with an origin tag naming the rule, the settings and the seed. Every number is reported with the network it came from. Each real file has its own noise model. The rules are in `DATASETS.md` under "Keeping data apart".
- **Diameters are diameters.** The mesentery files are in diameters, in microns. Every threshold and every error in the notes refers to a diameter.
- **Nothing is typed in from a scratch run.** A number in a note comes from a committed script.
- **Small commits.** One commit per section, fix or script change, with Conventional Commit messages.

## Open decisions

These are the owner's to make.

1. Whether to merge the working branch `notes/theory-and-datasets` into `main`. `main` holds the initial commit.
2. Which licence to add. The repository is public and has none, which leaves it all rights reserved by default.
3. Which setting to carry into the NCA's environment. In the plain setting the rest states form a continuum, any combination of shortest paths from the feed to the drains, at one cost that the layout sets. In the tube-like setting the rest states are trees, and which tree is reached depends on the start.
4. Whether to go on to the fixed-pressure setting, which is proved and checked but not simulated.

## Where to read next

- The question in the owner's words and the first experiment designed for it: `DATASETS.md`, Purpose.
- How the data is meant to be used: `DATASETS.md`, "How the data is meant to be used".
- What was tried, what failed, and what was corrected: `docs/RECORD.md`.
- What comes next and why: `docs/NEXT-PHASE.md`.
- What the simulation showed: `theory/NOTES-04-network-growth.md`, "The simulation".
