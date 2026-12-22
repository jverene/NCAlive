# Data: every file, its format, its conventions, and where each number comes from

This document describes the real data in the repository in full. It is written so that nobody has to open a file to know what is in it, and so that no number is ever reported without its source. The rules for keeping data apart are in `DATASETS.md`, under "Keeping data apart". The inventory of what exists in the world, most of which is not downloaded, is in `DATASETS.md` as well.

Contents: principles; the Secomb lab network files; the Secomb brain flow file; the Secomb 3D network files; ImageCAS-X; the Secomb lab code; units and conventions; the provenance of every number; what has not been examined.

## Principles

- Real data lives under `data/`. It is read only. The one file written there is `data/MANIFEST.md`, by `scripts/download.py`.
- Nothing under `data/` is in git except the manifest. Downloads are large and carry their own licences.
- Each real network is its own source, with its own rounding step and its own noise model.
- An assumption about a file is not used until it is an assertion in a committed script.

## How the downloads were made

`scripts/download.py` has four steps, each with a subcommand. Each uses `curl` over IPv4 with retries and resume, hashes what it fetched, and writes or replaces a row in `data/MANIFEST.md`.

| Step | What it does |
|---|---|
| `secomb-networks` | Fetches ten text files linked from six pages of the Secomb lab site |
| `secomb-code` | Shallow clones of four repositories of the Secomb lab, pinning the commit |
| `imagecas-x` | Fetches the ImageCAS-X archive and refuses to record it unless its size and md5 match the Zenodo record |
| `imagecas-x-unpack` | Extracts the verified archive into `data/ImageCAS-X/unpacked/`; nothing in it is run |

All were run on 2026-12-22. One practical note: Zenodo did not answer over IPv6 in this environment and timed out repeatedly; forcing IPv4 fixed it.

## The Secomb lab network files

### Where they come from

Six pages on the Secomb lab site, each linking one or more text files:

| Page | Files | What the page says |
|---|---|---|
| `sites.arizona.edu/secomb/microvascular-networks-3d-structural-information/` | 546-segment, 913-segment, 23-segment | Two rat mesentery networks supplying areas of 27 and 54 mm², with 546 and 913 segments and overall blood flow rates of 402 and 1113 nl/min, plus a hypothetical small asymmetric network of 23 segments. Used in Pries, Reglin and Secomb, Hypertension 46:725–731 (2005) |
| `.../network-data-mesentery-1990/` | mesen90 | "Network A", 913 segments and 652 nodes, from a montage of micrographs. Pries, Secomb, Gaehtgens and Gross, Circulation Research 67:826–834 (1990). Diameters and lengths in microns. Spatial coordinates were not measured |
| `.../3d-network-data-brain-1999/` | brain99, brainflow1 | Rat brain from scanning electron microscopy of corrosion casts (Motti, Imhof and Yasargil 1986). Reconstruction method: Secomb, Hsu, Beamer and Coull, Microcirculation 7:237–247 (2000). The region is 150 × 160 × 140 microns |
| `.../skeletal-muscle-1994/` | skel94 | 3D structure |
| `.../3d-network-data-rat-tumor-low-density-1993/` | rattm93a | 3D structure |
| `.../3d-network-data-rat-tumor-high-density-1993/` | rattm93b | 3D structure |
| `.../three-dimensional-network-data-rat-tumor-1998/` | rattum98 | 3D structure |

The site states its terms: the data may be used for further investigation, and publications should acknowledge the source and cite the relevant publications. There is no licence file.

### Common properties

- All ten files are plain text with Windows line endings (CRLF).
- Columns are separated by runs of spaces or tabs.
- Each has a two- to four-line header above the rows.
- All lengths and diameters are in **microns**, and every diameter in the mesentery files is a **diameter**, not a radius.

### The two mesentery networks

**`913-segment-network-5326404ccfb63684.txt`** (15,893 bytes, 983 lines)

- Four header lines: a title, blank, and column titles `SEGMENT NAME`, `NODE FROM`, `NODE TO`, `SEGMENT DIAMETER`.
- 913 segment rows of four numbers: segment number, node it starts at, node it ends at, diameter.
- The segment numbers run from 1 to 953 with gaps. Numbers absent include 259, 578, 579, 745, 914, 915 and 918 to 923. The last four rows are numbered 916, 917, 952 and 953.
- Then a line `BOUNDARY NODES` and 65 node numbers, one per line, beginning 999, 998, 997.
- Node 999 is listed first. Segment 1 runs from node 999 to node 1 with diameter 35.
- The file does not say which boundary nodes are inlets. The page gives one overall flow rate.
- Diameters: 68 distinct values, all multiples of 0.5 µm, from 6.0 to 68.0.
- No lengths.

**`mesen90-9da0600123a90183.txt`** (45,734 bytes, 915 lines)

- Header lines `Segment No.`, `Node name`, `Node from`, `Node to`, `diam.`, `length`.
- The same 913 segments as the 913-segment file, in the same numbering, with the same end nodes and exactly the same diameters, plus a length. This identity is asserted by `scripts/inspect_secomb.py`.
- The node-name column holds `*` for every row.
- The last four rows have length 348.9 and diameters 16, 18, 20 and 15.
- No boundary-node list in this file. It is in the 913-segment file.

So the 913 network is complete in every respect except the inlet labels: topology, diameters and lengths are all available.

**`546-segment-network-92a4a277645feabe.txt`** (11,566 bytes, 587 lines)

- The same four-column format as the 913-segment file.
- 546 segment rows, numbered from 1 to 2665 with gaps. Numbers absent include 132, 133 and 141 to 150.
- Then `BOUNDARY NODES` and 36 node numbers, in the 800s.
- Diameters: 373 distinct values, all multiples of 0.01 µm, from 3.1 to 59.2.
- No lengths. The page says lengths are available for the mesentery networks, but no file with lengths for this network was found on the site.

**`23-segment-network-3e18dfece347ba60.txt`** (454 bytes, 32 lines)

- 23 segments, all of diameter 10, numbered 1 to 23. Two boundary nodes, 1 and 16.
- Its title line reads "RAT MESENTERY 546 segments". That is a copy error on the site; the page calls it a hypothetical network of 23 segments.

### What the two mesentery networks contain, as read from the files

| | 913-segment network | 546-segment network |
|---|---|---|
| Segments | 913 | 546 |
| Nodes | 652 | 388 |
| Nodes where three segments meet | 587 | 352 |
| Boundary nodes (degree one) | 65 | 36 |
| Independent loops | 262 | 159 |
| Connected | yes | yes |
| Every node is a boundary or a junction | yes | yes (asserted for the 913 network) |
| Boundary list equals the degree-one nodes | yes | yes |
| Lengths | yes, in the 1990 file | no |
| Overall blood flow, from the page | 1113 nl/min | 402 nl/min |

Both networks are connected and both contain loops. They are not trees. These facts are asserted by `scripts/inspect_secomb.py`.

### The Secomb brain network and its flow file

**`brain99-e3b4e90e0403c235.txt`** (3,736 bytes)

- Eleven numbers per row: segment number, node name, node from, node to, diameter, length, then the $x, y, z$ of the start node and the $x, y, z$ of the end node, in microns.
- 50 segments. Node names are numbers.
- Diameters are whole microns, from 4 to 9.

**`brainflow1-6e72340752302ea3.txt`** (1,768 bytes)

- Four numbers per row: segment number, diameter in microns, flow in $10^{-8}$ cm³/s, velocity in mm/s.
- 50 rows, one for each segment of `brain99`.
- The page calls it "blood flow data for this network". It does not say whether the flows were measured or computed. The geometry comes from corrosion casts, which cannot carry flow, so the flows are almost certainly computed.
- The diameters agree with `brain99` for every segment, and each listed flow is the flow of a tube of that diameter at the listed velocity, within 2%. Both are asserted by `scripts/inspect_secomb.py`.
- The flows are quantised: all are multiples of 0.692, in the file's units.

The slope of log flow on log diameter over these 50 segments is 2.49. It is printed by `scripts/inspect_secomb.py` and deliberately not asserted: whole-micron diameters and quantised flows make it a first look only.

### The Secomb 3D network files

Four files with the same layout as `brain99`: segment number, node name, node from, node to, diameter, length, and the coordinates of both end nodes.

| File | Segments | Bytes | Node names |
|---|---|---|---|
| `rattm93a-fe489962e7258168.txt` | 15 | 1,233 | none (eleven numbers per row) |
| `rattm93b-ee029dc63c66914d.txt` | 28 | 2,151 | none (eleven numbers per row) |
| `skel94-6b9e148bafa3ede8.txt` | 35 | 2,805 | text, such as `A2a` (twelve tokens per row) |
| `rattum98-ffab1d1a873244ec.txt` | 104 | 8,049 | text, such as `A1` (twelve tokens per row) |

No script reads these four files yet. Their counts above were read by hand on 2026-12-22 and are not asserted anywhere.

## ImageCAS-X

- Zenodo record 23562647. Coronary CT angiography with centreline, lumen, segment and surface annotations, and scan-level descriptors. Licence CC BY 4.0.
- The record holds two files. `ImageCAS-X_dataset_v2.zip`, 934,098,702 bytes, md5 `d8fb4a91cd2d494af8db9153bf774e12`, is downloaded. `pretrained_weights.zip`, 1,644,854,246 bytes, is not: the experiment does not need it.
- Version 2 was released on 21 October 2026. Zenodo's own metadata carries the note "Total uncompressed size limit exceeded" on both files, which is a processing note by Zenodo, not a finding of ours.
- The archive holds 3,206 files, 2.69 GB uncompressed, under one folder `ImageCAS-X_dataset_v2/`:

| Folder or file | Count | Content |
|---|---|---|
| `centerlines/` | 1,600 `.vtk` | One `<n>.coronary_left_centerline.vtk` and one `<n>.coronary_right_centerline.vtk` per scan |
| `surfaces/` | 800 `.vtk` | `<n>.coronary_surface.vtk` |
| `segmentations/` | 800 `.nii.gz` | `<n>.coronary.nii.gz` |
| `filelist/` | 4 text files | `train.txt` with 560 entries, `val.txt` with 80, `test.txt` with 160, `exclude.txt` with 200 |
| `Descriptors.xlsx` | 1 | Scan-level descriptors |
| `ImageCAS-X_log_of_changes.txt` | 1 | Change log |

- The change log for version 2 says: surfaces were regenerated because the old algorithm eroded thin branches and broke vessels near bifurcations; centreline starts were extended to the boundary of the segmentation mask, so that they reach the coronary ostium; and six named cases were corrected (scans 8, 84, 272, 350, 510 and 776), including the removal of centreline loops.
- It is unpacked at `data/ImageCAS-X/unpacked/ImageCAS-X_dataset_v2/`.
- No script reads it yet. `Descriptors.xlsx` has not been opened. The contents of the `.vtk` files have not been inspected.

## The Secomb lab code

Four public repositories under `github.com/secomb`, cloned shallowly into `data/secomb-code/`, at the commits the manifest records.

| Repository | Commit | What it is |
|---|---|---|
| `NetFlowV2` | `9c83a5ebe6` | Simulation of microvascular network haemodynamics |
| `FlowEstimateV1` | `97a45fe9de` | Estimation of blood flows in a network with incomplete boundary conditions |
| `AngioAdaptRetina` | `73206548bd` | Development of retinal vasculature |
| `AngioAdapt20` | `e359ab9119` | Angiogenesis, remodelling and pruning in three dimensions |

- None of the four has a licence file. The README of `FlowEstimateV1` states terms: free for non-commercial use with acknowledgement; commercial users should make contact. The other three state none.
- None of this code has been compiled or run. It has been read. The intention is to write our own implementation of any published method and cite the paper.

### `FlowEstimateV1`

- Method of Fry, Lee, Smith and Secomb, Microcirculation 19:530–538 (2012).
- Purpose, in the README's words: estimate flows in a network of known geometry with incomplete boundary conditions, by finding flows that satisfy conservation at all internal nodes and any known boundary conditions while minimising the sum of squared deviations of pressures and flows from target values.
- It sets up an objective in the unknown nodal pressures, introduces conservation with Lagrange multipliers, and solves the resulting linear system.
- `FlowEstParams.dat` ships these targets and settings: target pressure 31.0 mmHg; a varying target shear option, on; a fixed target shear of 63.5 dyn/cm²; and a weight of 10 for enforcing known flow directions.
- A routine `flowtest()` removes segments with identically zero flow, such as loops attached at a single node.
- The consequence that matters for us: with a shear target, the estimated flows are pulled towards a shear law. They can give directions and separate inlets from outlets. They cannot be used to test a junction law, because the answer is partly built in.

### `AngioAdapt20`

- Method of Alberding and Secomb, PLoS Computational Biology 17:e1009164 (2021); Secomb, Alberding, Hsu, Dewhirst and Pries, PLoS Computational Biology 9:e1002983 (2013).
- The diameter rule, read from `adapt.cpp`: a shear term $\log_{10}(\tau + \tau_{\text{ref}})$, a pressure term, a conducted metabolic term $k_m$ times the conducted signal divided by the diameter, from upstream and downstream, minus a shrinking term; the diameter grows in proportion to that total, and a vessel is pruned below a diameter threshold.
- The signal therefore depends on context: on pressure and on signals conducted from neighbours.
- `RheolParams.dat`: the first line is labelled `bifpar (bifurcation law)` with values 0.964, 6.98 and −13.29. These are the parameters of the hematocrit phase-separation law, the splitting of red cells between daughters at a bifurcation, used in `dishem_generalized.cpp`. They are not a diameter law. Plasma viscosity is given as 1.0466 cP, with a varying-viscosity law and phase separation both on.
- `AdaptParams.dat` holds the pressure–shear relationship, marked as updated in 2020.
- Its `Network.dat` is a 24-segment hexagonal example for brain angiogenesis. It is not a mesentery network.
- A reviewer ran the lab's viscosity law and reported that apparent viscosity falls from 9.47 at a diameter of 6 µm to 2.16 at 50 µm. We have not reproduced that.

## Units and conventions

| Quantity | Unit | Where |
|---|---|---|
| Vessel diameter and radius | microns, and the files give diameters | all Secomb network files |
| Vessel length | microns | Secomb files that have lengths |
| Blood flow, whole network | nl/min | Secomb pages, for the two mesentery networks |
| Blood flow, one segment | $10^{-8}$ cm³/s | `brainflow1` only |
| Velocity | mm/s | `brainflow1` only |
| Viscosity | cP | Secomb code parameters |
| Pressure | mmHg | Secomb code parameters |
| Shear stress | dyn/cm² | Secomb code parameters |

## The provenance of every number

Every number in the notes and in the other documents comes from one of these rows. A number that is not here is not to be quoted.

| Number | Source file | Produced by | Asserted by |
|---|---|---|---|
| 913 segments, 652 nodes, 262 loops, 65 boundary nodes | 913-segment file | `scripts/inspect_secomb.py` | the same |
| 546 segments, 388 nodes, 159 loops, 36 boundary nodes | 546-segment file | `scripts/inspect_secomb.py` | the same |
| Lengths for all 913 segments, same end nodes and diameters | mesen90 and 913-segment file | `scripts/inspect_secomb.py` | the same |
| Rounding steps of 0.5 µm and 0.01 µm | both mesentery files | `theory/check_junctions.py` | the same |
| Brain: 50 segments, diameters agree, tube consistency | brain99 and brainflow1 | `scripts/inspect_secomb.py` | the same |
| Brain slope of log flow on log diameter, 2.49 | brainflow1 | `scripts/inspect_secomb.py` | not asserted |
| Per-junction exponents by trunk size, medians 2.23 and the rest | both mesentery files | `scripts/secomb_junction_first_look.py` | counts only |
| Junction counts, ties, least-squares and weighted exponents, share of the bound, junctions outside Murray's reach, calibrated residuals, median violations | both mesentery files | `theory/check_junctions.py` | in part |
| Everything on random networks, on the plane and on growth rules | none; synthetic | `theory/check_junctions.py` | yes |
| Weighted exponents 2.15 and 1.76 with 202 effective junctions | 913-segment file, computed by a reviewer | not in this repository | no |
| Apparent viscosity 9.47 to 2.16 | Secomb code, run by a reviewer | not in this repository | no |
| Prior art on Murray's law failing in microvessels | papers found by a reviewer by web search | none | no; not read by the assistant |

## What has not been examined

- `Descriptors.xlsx` in ImageCAS-X, and the contents of any `.vtk` or `.nii.gz` file.
- The four Secomb 3D network files beyond their segment counts.
- Any source file of the Secomb code other than the READMEs and the parameter files named above, `adapt.cpp`, and the lines of `dishem_generalized.cpp` that use `bifpar`.
- The 1990 and later papers of the Secomb group, including the network map that would show which boundary leaves are inlets.
- The flows, if any, published for the mesentery networks.
