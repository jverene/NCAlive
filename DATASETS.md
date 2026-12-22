# NCAlive dataset survey: what exists for comparing simulated morphology with real organs

Compiled 2026-12-21 to 22. Sections 1 to 6 are an inventory of what is publicly available, and nothing in them is a selection. This Purpose section records why the inventory was made and how the data is meant to be used. Its shortlist and working order are a recommendation, not a decision.

## Purpose

### The question we are trying to answer

Can neural cellular automata (NCAs) be trained to perform a function, with no shape blueprint, and do they then reliably grow into a particular shape? And if something about that shape repeats, does the same relation hold in real organs that perform the same function, in a form that can be stated mathematically?

As the project owner put it: "can we train NCAs to meet a function/purpose that certain cells do and see if they always grow into a certain shape? ... then we can say the relation between this simulated average morphology and the real world human morphology when mapped to pixels or 3d can be modeled by ___."

### Where it comes from

- NCAlive asks for NCAs that are never trained and then deployed, but keep learning during one continuous lifetime without losing their organization. The broader aim is to find multiple ways to make an NCA that grows to serve one function, the way a real organism does.
- Real-world implications stay in view: organ growth and nanobots.
- The precedent is the step from cellular automata to NCAs, which came from adding mathematically grounded, biologically motivated mechanisms (stochastic updating, alive masking). We are looking for the next step of that kind.
- Morphogenesis is the study of how a collective of cells knows what to grow, and when to stop growing. This experiment treats function as the candidate answer: the shape is whatever development finds that serves the function under resource limits.
- This morphogenesis experiment is separate from NCAlive's one-lifetime invariant, because learning the rule takes many runs. It shares the NCA code.

### The first experiment

Keep it minimal and at first principles:

- 2D grid. The function is transport: a source, two or three sinks with demand, and cells that form conduits.
- No shape target anywhere in the objective.
- Reward saturates at demand, so growth has a finite stopping point and size tracks demand.
- A small background leak, so there is a learning signal before any conduit exists.
- A material cost, so the organism does not fill the grid.
- Sink positions move during training, so the rule cannot just learn one shape for one layout.
- Then repeat: the same rule regrown many times, and independently trained rules. Observe what repeats.
- The first measurements need no theorem: flux delivered per sink, cell count against demand, and overlaid grown masks on the same layout.

Constraints set by the project owner: take it back to first principles, don't overcomplicate, and keep the original research question rather than replacing it with a narrower one.

### Why existing datasets

The project owner asked why existing datasets could not be used. Sections 1 to 6 answer that: what is publicly available, on what access terms, and what was looked for and not found.

### How the data is meant to be used

Each dataset has one job:

| Job | Datasets | What it gives the experiment |
|---|---|---|
| Real 2D networks to compare against | Secomb mesentery; OCTA-500; HIRROS | The reference numbers for what real networks look like, and how much they vary between individuals |
| Real 3D networks, for when the NCA goes 3D | ImageCAS-X; VesselGraph | The same, in 3D |
| Run the simulator on real geometry | Secomb networks plus their flow code | A check that the simulated function behaves like known results |
| Hand-designed growth from demand | VascuSynth; Secomb AngioAdapt; Hu and Cai | What a designed local rule produces for the same function, to compare with the learned rule |
| Validate the analysis code | Simple Synthetic Angiography; simulated root library | Known answers, so the measurement code is trusted before it touches real or NCA data |
| Growth over time | HIRROS; brain organoid sizes over days; organ volumes by stage in the human embryo atlas | Real size trajectories, for the "when to stop growing" half of the question |

Proposed order: (1) a reference sheet from real networks, (2) the flow simulator checked against the Secomb code, (3) the minimal NCA experiment, (4) comparison against the reference sheet.

### Keeping data apart

The project owner asked that data never be mixed up. These are the rules.

- Real data lives in `data/` and is read only. No script writes there, apart from the download script's manifest.
- Each real network is its own source. A number is reported with its network. The two mesentery networks differ in size and in rounding (0.5 µm against 0.01 µm), and their noise models differ with them.
- Synthetic networks made inside a check script, and networks grown in a simulation, are always labelled as such. Simulated outputs go in `results/`, with an origin tag naming the rule, the settings and the seed.
- A comparison names both sides and reads each from its own file. Nothing is typed in from an earlier run or from a scratch computation.
- When an NCA is trained, the real networks it is compared with are not used for training.
- Conventions are part of the data. The mesentery files are in diameters, and an error or threshold is stated for a diameter.

### Status

The inventory is factual. On 2026-12-22 the project owner asked for the data to be downloaded and for the repository to be public. The ten Secomb network files and four Secomb lab code repositories are in `data/`, and so is the ImageCAS-X archive, checked against the Zenodo record and unpacked (2.69 GB). All are listed with hashes in `data/MANIFEST.md`. The shortlist and the order above are still a recommendation. The mesentery networks have been read as clouds of junctions in `theory/NOTES-03-junctions-and-growth-signals.md`. No network exponent is estimated. `scripts/secomb_junction_first_look.py` remains a first look.

## How it was compiled, and its limits

- Five parallel searches: static organ shape (section 1), branching transport networks (section 2), developing organs over time (section 3), shape together with measured function (section 4), and NCA benchmarks and simulators (section 5). Section 6 lists what was searched for and not found.
- The web search quota ran out partway through. Later entries were found by opening pages directly and through the Zenodo, GitHub, arXiv and Dryad indexes, so anything that needed keyword search to find may be missing.
- Status column: **page** means the search opened the dataset's own page, repository or paper. **metadata** means it read the record's own Zenodo metadata but not the page. **secondary** means it saw only third-party lists or search results. **rechecked** means the main session also opened the page.
- "Function" lists only measured functional data shipped with the dataset. "None" means shape only.
- Counts, licences and access terms are as those pages stated at the time. Sites that were unreachable are flagged.
- One count conflict: the two searches that looked at ACDC reported 100 labelled patients and 150 exams. The official page was unreachable for both. Both may be right (labelled training set against full cohort), but that is unconfirmed.

## 1. Static 3D organ shape

### 1.1 Multi-organ human CT and MRI

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [TotalSegmentator CT](https://github.com/wasserth/TotalSegmentator) | CT with voxel masks for 104 structures (27 organs, 59 vertebrae and ribs, 10 muscles, 8 vessels and other) | 1,204 scans in the paper (v2 lists 1,228); only the train and validation part is public | None | Zenodo download; tool Apache-2.0; some subtask models non-commercial only | page |
| [TotalSegmentator MRI](https://github.com/wasserth/TotalSegmentator) | MRI with masks for about 50 to 56 structures | 616 subjects listed in the repo | None | Zenodo record 10.5281/zenodo.11367004 | page (README only; Zenodo record not fetched) |
| [AMOS](https://zenodo.org/records/7262581) | CT and MRI with masks for 15 abdominal organs | 600 labelled scans (500 CT, 100 MRI); a larger unlabelled extension is separate | None | Open, CC BY 4.0 | page |
| [BTCV](https://www.synapse.org/#!Synapse:syn3193805) | Abdominal CT with masks for 13 structures | 30 volumes in common use | None | Free Synapse account and data-use terms | page |
| [AbdomenAtlas](https://github.com/MrGiovanni/AbdomenAtlas) | CT with masks for 9 structures (25 in v1.1); labels are AI-assisted and human-reviewed | 8,448 annotated; 5,195 released as 1.0Mini | None | Direct download, no registration | page |
| [FLARE](https://flare.grand-challenge.org) | Abdominal CT masks | 511 training and 90 test scans (FLARE21) | None | Grand Challenge registration; no redistribution | page |
| [CHAOS](https://chaos.grand-challenge.org) | Healthy-subject abdominal MRI (liver, spleen, kidneys) plus liver CT | About 20 public MRI and 40 CT | None | Grand Challenge account; test labels not released | page |
| [Medical Segmentation Decathlon](http://medicaldecathlon.com) | 10 CT and MRI tasks: liver, brain, hippocampus, lung, prostate, left atrium, pancreas, colon, hepatic vessels, spleen | 30 to 750 volumes per task | None | Open, CC BY-SA 4.0 | page |

### 1.2 Single-organ collections (human)

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| ACDC (see section 4) | Cardiac MRI; left ventricle, right ventricle and myocardium masks at two cardiac phases; 5 pathology groups | 150 exams per the mirror; 100 labelled patients per the other search | Ejection fraction, volumes | Official site intermittent; Hugging Face mirror | mirror only |
| [ASOCA](https://asoca.grand-challenge.org) | Coronary CT angiography with lumen masks, three expert annotators per scan | 40 training and 20 test scans | Disease group only | UK Data Service | page |
| [KiTS21](https://kits-challenge.org/kits21/) | Kidney CT with kidney, tumour and cyst masks; each scan segmented three times | About 800 cases; exact count not stated on the page | None stated | Download from the challenge site | page |
| [PROMISE12](https://promise12.grand-challenge.org) | Prostate MRI with whole-gland masks | About 50 training and 30 test scans | None | Zenodo record 8014041; custom attribution licence | page |
| [Mindboggle-101](http://mindboggle.info/data.html) | Manually labelled human brains, volumes and surfaces | 101 brains | None | Open, CC BY 4.0 | page |
| [VerSe](https://verse2020.grand-challenge.org) | Spine CT with per-vertebra masks | 374 scans from 355 patients | None (a companion set adds fracture grades) | Fully open, CC BY-SA 4.0 | page |

### 1.3 Publicly shared statistical shape models

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| Biventricular heart shape model (Zenodo 10.5281/zenodo.4506463) | Mean heart surface mesh plus PCA instance surfaces, built for simulation | 100 instances | None | Open, CC BY 4.0 | page |
| NAKO ribcage shape model (Zenodo 10.5281/zenodo.22237859) | Complete rib cage mean shape, principal modes, demographics-to-shape generator | Built from 26,275 whole-body MRI scans | None | Open, MIT | page |
| Craniosynostosis skull shape model (Zenodo 10.5281/zenodo.10167123) | Head shape model with pathology-class sub-models | 100 generated instances per pathology | Pathology class | Open, CC BY-NC 4.0 | page |
| Scalp-skull coupled shape model (Zenodo 10.5281/zenodo.21534177) | Coupled scalp and skull model | Not read | None stated | CC BY 4.0 | secondary |
| [Cardiac Atlas Project](https://www.cardiacatlas.org) | Heart shape PCA modes plus the underlying cohorts | Several cohorts, terms differ per dataset | Wall motion and function measures attached to shape | Per-dataset; some public domain, some by request | page |

### 1.4 Model organisms

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| Mouse thorax micro-CT segmentation (Zenodo 10.5281/zenodo.5121272) | Heart, spinal cord and lung masks; second-observer annotations on part | 140 native and 35 contrast-enhanced scans | None | Open, CC BY 4.0 | page |
| LAMA mouse embryo atlas (Zenodo 10.5281/zenodo.4559800) | Population-average E14.5 embryo volume with 40 labelled structures; 14 µm voxels | One stage | None | Open, CC BY 4.0 | page |
| eMouseAtlas 3D models ([Edinburgh DataShare archive](https://hdl.handle.net/10283/821)) | Whole-embryo 3D models from histology across Theiler stages, with an anatomy ontology | Stages TS12 to TS23 observed in the listing | None | Open; the original site is retired | page |
| AZBA zebrafish brain atlas (Dryad 10.5061/dryad.dfn2z351g) | Adult zebrafish brain with 200+ segmented regions | 17 fish | None | Dryad login | page |

### 1.5 Embryonic and fetal shape (human and mouse)

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [3D Atlas of Human Embryology](https://github.com/embryogenesis/debakker-2016-3d-atlas) (de Bakker 2016, Science) | Labelled volumes for all organ systems of human embryos, Carnegie stages 7 to 23 | 14 specimens, about 15,000 annotated sections | None | CC BY-NC-ND 4.0 (no redistributing derivatives); raw grey-value files only from the original DOI | page (mirror) |
| [HDBR Atlas](https://hdbratlas.org) | Annotated histology, 3D embryo models, 3D fetal models from 8 to 21 weeks | Not stated | None | Terms not captured | page |
| CS10 and CS9 human embryo reconstructions (Zenodo 10.5281/zenodo.20996248, 10.5281/zenodo.15158457) | 3D reconstructions alongside spatial transcriptomics | One embryo per stage | None | Open, CC BY 4.0 | page |
| Mouse embryo micro-CT (Zenodo 10.5281/zenodo.4034294) | Image volume only | One specimen | None | Open, CC BY 4.0 | metadata |

### 1.6 Organoids, spheroids and reference meshes

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| Cross-lab brain organoid set (Zenodo 10.5281/zenodo.10301912) | Brightfield images of organoids tracked over days across four labs; masks and size per image | 1,400 images, 64 organoids | Size per image (growth over days) | Open, CC BY 4.0 | page |
| 3D cancer organoids by OCT (Zenodo 10.5281/zenodo.15783866) | 3D volumes at several time points; manual and automatic segmentations with tracking | 4.9 GB; count not stated | Growth over time | Open, CC BY 4.0 | page |
| SpheroMix (Zenodo 10.5281/zenodo.22092984) | Brightfield tumour spheroid images with masks | 32,367 images | None | Open, CC BY 4.0 | page |
| SpheroScan test sets (Zenodo 10.5281/zenodo.8211845) | Spheroid images with ground truth | Not stated | None | Open, CC0 | page |
| [Human Reference Atlas 3D organs](https://humanatlas.io/3d-organs) | Expert-refined reference meshes of major organs, ontology-linked | One mesh per organ | None | Open | page |

Searched for and not found in this section: MM-WHS whole-heart set (sites unreachable), LiTS liver set (dead links), Z-Brain zebrafish atlas (host unreachable), the Michigan Multi-Dimensional Human Embryo MRI (unreachable), DMDD mouse embryo images (unreachable), the iOrganoid dataset (only code found), spheroid sets in the Broad Bioimage Benchmark Collection, OAI-ZIB knee (application-based; not verified), a population-scale liver or kidney shape model, and a working primary page for M&Ms.

## 2. Branching transport networks

### 2.1 Microvascular networks

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Secomb lab microvascular networks](https://sites.arizona.edu/secomb/microvascular-networks-3d-structural-information/) | Rat mesentery networks as text files. The 546- and 913-segment files give each segment's two end nodes and its diameter, then the boundary nodes. Lengths are given only for the 913-segment network, in the separate 1990 file. Linked pages hold five 3D networks with coordinates, lengths and diameters: skeletal muscle, rat tumour (two 1993 sets, and 1998) and brain | Mesentery networks of 546 and 913 segments with 36 and 65 boundary nodes, plus a 23-segment hypothetical network; 3D networks of 15, 28, 35, 50 and 104 segments | Total blood flow given for the two mesentery networks (402 and 1113 nl/min); per-segment flow is simulated with the lab's own code. For the brain network (50 segments) the site also gives a flow and a velocity per segment, in a second file | Open; cite the papers | page, rechecked; files downloaded 2026-12-22 |
| [VesselGraph](https://github.com/jocpae/VesselGraph) | Whole-brain vessel graphs from mouse light-sheet microscopy, as node and edge lists; synthetic graphs as well | 12 real and 5 synthetic graphs | None | Data CC BY-NC 4.0; code MIT | page, rechecked (radius appears among node features; the README does not list the schema) |
| [Whole-mouse-brain ultrasound localization microscopy](https://zenodo.org/records/6328308) | Vascular density and blood-velocity maps at 20 µm, registered to the Allen atlas | One released dataset, 78 MB | Velocity magnitude and three components | Open, CC BY 4.0 | page, rechecked |
| [Duke photoacoustic mouse brain microvasculature](https://zenodo.org/records/4042171) | Images only | Not detailed | None | Open, CC BY 4.0 | metadata |
| [Awake mouse deep-brain ultrasound](https://zenodo.org/records/17393921) | Raw ultrasound data, one animal over four weeks | About 50 GB | Velocities derivable after processing | Open, CC BY 4.0 | metadata |

### 2.2 Retinal vessels

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [OCTA-500](https://ieee-dataport.org/open-access/octa-500) | 3D OCT and OCT angiography of the retina with vessel masks (large vessels, artery and vein, capillaries) | 500 subjects (200 healthy, 300 diabetic), about 28 GB | None | IEEE login plus archive password from the authors; CC BY 4.0 | page |
| [DRIVE](https://drive.grand-challenge.org/) | Fundus photographs with manual vessel segmentations | 40 images | None | Free registration | page |
| [COCTA](https://github.com/reckdk/COCTA-dataset) | OCT angiography of mouse cortex with vessel masks | Count not stated | None | Open download; no licence stated | page |
| STARE | Fundus photographs with two manual segmentations per image | 20 images | None | Historically open | secondary (site failed) |
| ROSE and ROSE-2 | OCT angiography vessel segmentation sets | Not confirmed | None | No working host found | unverified |

### 2.3 Coronary and cerebral vessels

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [ImageCAS](https://github.com/XiaoweiXu/ImageCAS-A-Large-Scale-Dataset-and-Benchmark-for-Coronary-Artery-Segmentation-based-on-CT) | Coronary CT angiography with artery labels | About 1,000 scans | None | Email the author for link and password; also on Kaggle | page |
| [ImageCAS-X](https://zenodo.org/records/23562647) | Coronary CT angiography with centerlines, lumen and segment masks, meshes and scan-level descriptors. Version 2 of 21-10-2026: per scan a centerline file for the left tree and one for the right, a NIfTI segmentation and a surface mesh, plus a workbook of descriptors. Its change log says version 2 fixed surfaces at bifurcations, extended centerline starts to the ostium, and removed centerline loops in six named cases | 800 scans, split 560 for training, 80 for validation and 160 for test, with 200 more scans listed as excluded; 934 MB for the dataset archive, 1.6 GB more for the pretrained weights | None | Open, CC BY 4.0 | page, rechecked; archive downloaded and unpacked 2026-12-22 |
| [ARCADE](https://zenodo.org/records/10390295) | X-ray coronary angiography images with branch and stenosis labels; 2D | 2,400 images | None | Open, CC0 | metadata |
| ASOCA (see 1.2) | Coronary CT angiography with lumen masks | 40 training and 20 test scans | Disease group only | UK Data Service | page |
| [IntrA](https://github.com/intra3d2019/IntrA) | Cerebral vessel meshes from MRA with aneurysm labels | 103 models, 1,909 segments | None | Open; no licence stated | page |
| AnXplore | Idealised aneurysm meshes for flow simulation | Not checked | None | Open | secondary |

### 2.4 Velocity fields from 4D flow MRI (in vitro or raw data)

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [4D flow at varied voxel size](https://zenodo.org/records/4882572) | Silicone tubes and a patient-derived aneurysm model | Several acquisitions | 3D velocity fields | Open, CC BY 4.0 | metadata |
| [Aneurysm models with flow diverters](https://zenodo.org/records/14981710) | Four in vitro models | 8 acquisitions | 3D velocity fields | Open, CC BY 4.0 | metadata |
| [Cardiac 3D cine and 4D flow at rest and exercise stress](https://zenodo.org/records/12515230) | Raw k-space | 3 files, 6.6 GB | Velocity encoded in raw data; needs reconstruction | Open, CC BY 4.0 | page |

### 2.5 Airways and pulmonary vessels

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [ATM'22](https://zenodo.org/records/7949582) | Chest CT with airway trees labelled by three radiologists; a later batch includes EXACT'09 cases | 500 scans released in batches | None | Open, CC BY 4.0 | page |
| [ATM'26 (planned)](https://zenodo.org/records/19731649) | Proposal for branch-wise airway labels and structured airway graphs | Not stated | None | Challenge | page |
| [AeroPath](https://zenodo.org/records/10069289) | Airway masks on difficult chest CT | One 5 GB archive | None | Open, CC BY 4.0 | page |
| [VESSEL12](https://vessel12.grand-challenge.org/) | Chest CT lung vessel segmentations | Count not shown | None | Registration | page |
| Crossair1k, AirWSeg | Announced airway sets | Not released | None | Unknown | secondary |

### 2.6 Plant veins and roots

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [CHAMBASA leaf venation](https://zenodo.org/records/15092829) | Cleared-leaf images with hand-traced veins, 179 px/mm | Raw bundle 4.6 GB | None | CC BY 4.0; raw images after contacting the authors | page |
| [Areole measurement data](https://zenodo.org/records/5017654) | Cleared-leaf images and areole measurements | 120 leaves, 118 genera | None | Open | metadata |
| [PRMI](https://zenodo.org/records/5974905) | Minirhizotron root images with pixel masks, six species | 72,567 images | None | Open, CC0 | page |
| [HIRROS](https://zenodo.org/records/20596368) | Arabidopsis root time-lapse with masks and RSML graph files | One 373 MB archive; plant count not stated | Growth over time | Open, CC BY 4.0 | page, rechecked |
| [Simulated root library](https://zenodo.org/records/208214) (synthetic) | Synthetic 2D root systems with RSML graphs | 10,000 systems, 30,000 images | None | Open, CC BY 4.0 | metadata |
| [Other root image sets](https://zenodo.org/records/7482146) (also Zenodo 8083525, 20158020, 266959, 10439866) | Root images with masks or point coordinates | The linked set has 4,015 images | None | Open, CC BY 4.0 | metadata |

### 2.7 Slime mold and fungi

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Fricker lab Physarum analysis and demo data](https://zenodo.org/records/10073085) | Software that measures vein width and topology and predicts flows; ships a demo dataset | Demo 45.7 MB | Predicted flows (model-based) | Open, CC BY 4.0 | page |
| [Physarum exploration videos](https://zenodo.org/records/21908143) | Raw video | 12 videos | None | Open | metadata |
| [Fungal network connectivity method](https://zenodo.org/records/15835301) | Method with sample imagery | Small | None | Open | metadata |

### 2.8 Data from published branching-law tests

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Simple Synthetic Angiography](https://zenodo.org/records/15741230) (synthetic) | Synthetic vessel trees with centerlines and radii set by Murray's law | 19,060 trees | None | Open, CC BY 4.0 | page |
| [Blue crab open circulatory system](https://zenodo.org/records/16250176) | Digitised article; measurements are in-paper tables only | One study | In paper | CC BY-NC-SA 3.0 | metadata |
| [Drosophila dendrite branch scaling](https://zenodo.org/records/5033220) | Raw images from a test that rejects Murray and Rall exponents for neural branching | Not stated | None | CC0 | metadata |
| [Capillary-driven networks and Murray's law](https://zenodo.org/records/22852120) | Code and data | Not stated | Not stated | MIT and CC BY 4.0 | metadata |
| [Series-parallel duality in Murray's law](https://zenodo.org/records/19372366) | Code | Not applicable | None | CC BY 4.0 | metadata |

### 2.9 Generators and solvers (tools, not data)

| Resource | What it is | Function | Access / licence | Status |
|---|---|---|---|---|
| [Vascular Model Repository](http://www.vascularmodel.com/dataset.html) | Simulation-ready cardiovascular models with images, paths, meshes and simulations | Simulation flow results on many entries | Open web app | page exists; contents not confirmed |
| [openBF](https://github.com/INSIGNEO/openBF) | 1D blood flow solver for arterial networks defined by input files | Simulated | Open; licence to check | metadata |
| [Secomb lab code](https://github.com/secomb) | Flow, adaptation, growth and pruning simulators | Simulated | Open; no licence files | page |
| Airway tree generators ([lijuliana](https://github.com/lijuliana/Lung-Airway-Tree-Generator), [brpiperno](https://github.com/brpiperno/Lung_Model_Generator)) | Generate airway trees to about 22 or 23 generations | None | No licence stated | secondary |

Searched for and not found in this section: lymphatic network datasets; mycelial network datasets with topology or widths; a live page for the MICRO'21 mouse-brain microvasculature set; a canonical ROSE download page; raw measurements from the classic Murray's-law and coronary cast studies (Sherman, Zamir, Kassab); an open in-vivo cohort 4D flow MRI dataset; Kitaoka's airway-tree generator download; retinal geometry paired with measured per-vessel flow; microvascular networks with measured per-vessel flow shared as data beyond the Secomb and Pries files; Physarum raw data from other groups.

## 3. Developing organs over time

This search stalled once and then reported from what it had verified before the stall, so its coverage may be thinner than the other sections.

### 3.1 Whole-embryo 3D time-lapse with cell segmentation and lineage

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Cell Tracking Challenge, developmental sets](https://celltrackingchallenge.net/3d-datasets/) | 3D time-lapse of C. elegans, Drosophila and Tribolium embryos. Tracking ground truth is held out for scoring, and no segmentation masks ship with these four sets | 3 to 787 GB | None | Direct ZIP download, no registration; no licence text | page, rechecked |
| CShaper, C. elegans morphological atlas (figshare 10.6084/m9.figshare.12839315) | Cell segmentations, tracks and lineage; atlas of cell shape, volume, surface and contacts | 49 wild-type embryos (46 lineaged, 17 membrane-segmented) | None | Figshare; open | page |
| [EMERGE database, C. elegans](https://zenodo.org/records/23006156) | 3D cell models with 12 morphology features per cell, lineage and fate; gene expression mapped onto lineages | 37 embryos across 7 conditions | None | Open, CC BY 4.0; free for academic non-commercial use | page, rechecked |
| CMap, C. elegans (Nature Communications 2025) | Segmentation, identity, lineage, 3D cell shapes and contact areas; expression of 412 genes | About 400,000 3D cell regions; 8 wild-type plus perturbed embryos | None | Supplementary data files; deposit specifics unverified | page |
| [Phallusia mammillata embryos (ascidian)](https://figshare.com/projects/Phallusiamammillata_embryonic_development/64301) | Multi-view light-sheet with full segmentation, tracking, lineage and meshes; raw and fused images | 10 embryos (8 wild type, 2 drug-treated) | None | Figshare; open; no licence stated | page, rechecked (API listing) |
| MorphoNet 2.0 archive (figshare 10.6084/m9.figshare.30529745) | Curated 3D time-lapse with segmentations for Arabidopsis, C. elegans, Tribolium, bat star and Phallusia, with trained Cellpose models | 28 files | None | Figshare; open; no licence stated | page |
| [Mastodon examples](https://github.com/mastodon-sc/mastodon-example-data) and Drosophila TGMM subset (Zenodo 10.5281/zenodo.3336346) | Nuclei tracks for a Drosophila embryo; lineage-only projects for the ascidian | Small subsets | None | Open (CC BY 4.0 for the Zenodo subset) | page |
| [Zebrahub, zebrafish](https://public.czbiohub.org/royerlab/zebrahub/imaging/) | Whole-embryo light-sheet 3D time-lapse, with a tracking benchmark | About 37 single-objective embryos and 2 multi-view | None | Open file server; no licence stated | page, rechecked (top level only) |
| [Ultrack examples](https://public.czbiohub.org/royerlab/ultrack/) | Zebrafish embryo and neuromast with tracks | A few series | None | Open file server | page |
| NISNet3D, zebrafish (Zenodo 10.5281/zenodo.7671626) | Whole-mount embryos with every nucleus manually segmented. Static volumes at different stages, not one embryo over time | 4 embryos, over 8,000 nuclei each | None | Open, CC BY 4.0 | page |
| Mouse E7.5 light-sheet example (Dryad 10.5061/dryad.nk98sf823) | Raw and fused images of one embryo over 3 hours; no annotations deposited | One embryo, about 26 GB | None | Dryad | page |

### 3.2 Organoid time-lapse

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| Human early brain organoid morphodynamics (Nature 2025) | Light-sheet 3D time-lapse of growing organoids | Not captured | Transcriptomic states tied to morphology | Imaging on request only; processed sequencing data open | page |
| Ex vivo kidney organoid light-sheet (IDR project-354) | Mouse kidney rudiments regenerating branching structures, with live-cell tracking | Not verified | None | IDR; contents not browsed (site timed out twice) | paper verified; page not reached |
| BEHAV3D demo data (Zenodo 10.5281/zenodo.23983133) | Tumour organoids with T cells, 3D live imaging | Demo dataset | T-cell behaviour | Code and demo data open; full imaging destination unverified | page |
| Also in 1.6 | Cross-lab brain organoid set (tracked over days) and 3D cancer organoids by OCT (several time points) | | | | |

### 3.3 Staged atlases and embryo videos

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| eMouseAtlas archives (see 1.4) | Staged 3D models including kidney and limb; spatial gene-expression mappings | Collections per gestational band | Gene-expression patterns | Open (Edinburgh DataShare) | page |
| HDBR Atlas (see 1.5) | Browsing atlas of staged human embryos and fetuses; digital downloads offered | Not stated | Gene expression | Free; terms not captured | page |
| [Human IVF embryo time-lapse videos](https://zenodo.org/records/7912264) | 2D time-lapse of pre-implantation embryos with morphology grades | About 45 GB; embryo count not stated | None | Open, CC BY-NC-SA 4.0; no linked publication | page |

### 3.4 Plant development

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| PlantSeg core datasets (OSF 10.17605/OSF.IO/uzq3w) | Arabidopsis ovule, lateral root, leaf and meristem volumes with manual 3D cell segmentations. Static | Not enumerated | None | Open (OSF); file listing unverified | page |
| HIRROS (see 2.6) | Arabidopsis root time-lapse with graph files | One archive | Growth over time | Open, CC BY 4.0 | page, rechecked |

### 3.5 Regeneration

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| PRISTA4D (planarian) | Spatial transcriptomics across regeneration time points. Not live imaging | Not captured | Gene-expression gradients | Open database | page |
| Hydra regeneration papers, 2025 to 2026 | Live imaging in the papers; no confirmed open image dataset. Simulation code is at Zenodo 10.5281/zenodo.14969575 | Not verified | None | Papers open | papers verified; data not found |

### 3.6 Imaging that exists in papers but with no verified open image data

Mouse pancreas branching (Developmental Cell 2024); pancreatic organoids (Nature Cell Biology 2026, on request); kidney branching modelling (Nature Communications 2019, on request); kidney branching (Science Advances 2026); mammary branching (Nature 2017, terms unverified); human fetal lung light sheet (AJRCCM 2017); kidney organ cultures (bioRxiv 2022, secondary).

Searched for and not found in this section: a public 4D dataset of mouse lung branching morphogenesis; of ureteric-bud or kidney branching; of mammary, salivary or prostate branching; of developing vasculature with tracking ground truth (one unverified lead, Zenodo 10.5281/zenodo.24711447); a medaka whole-embryo lineage dataset; zebrafish or organoid sequences in the Cell Tracking Challenge (verified absent); open light-sheet imaging for brain or pancreatic organoids; axolotl limb regeneration imaging; planarian or Hydra live time-lapse archives.

## 4. Shape together with measured function

### 4.1 Heart

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [ACDC](https://www.creatis.insa-lyon.fr/Challenge/acdc/) | Cardiac MRI with ventricle masks; 5 patient groups | 100 patients per this search | Ejection fraction, volumes, diagnosis per patient | Open; page intermittent | page |
| [EchoNet-Dynamic](https://echonet.github.io/dynamic/) | Apical 4-chamber echo videos with ventricle tracings at two frames | 10,030 videos, 112 x 112 pixels | Ejection fraction and volumes per study | Registration and research agreement; no derivatives, no redistribution | page, rechecked |
| M&Ms and M&Ms-2 (design documents: Zenodo 10.5281/zenodo.3886268, 10.5281/zenodo.4573984) | Multi-vendor cardiac MRI with masks | About 350 studies | Diagnosis class | Registered participants under a data-use agreement | page (Zenodo records) |
| CAMUS | 2D echocardiography with masks | About 500 patients | Ejection fraction, volumes | Site unreachable this session | paper verified; page not reached |
| [UK Biobank](https://www.ukbiobank.ac.uk/about-our-data/types-of-data/imaging-data/) | Cardiac, abdominal and brain MRI; no organ masks supplied | About 100,000 participants imaged; the ejection-fraction field covers 39,645 | Ejection fraction, grip strength, other fields | Application and fees | page |

### 4.2 Lung

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [NLST](https://wiki.cancerimagingarchive.net/display/NLST) | Low-dose chest CT | 26,254 subjects with CT | Public clinical tables; spirometry not listed | Open on TCIA; fuller clinical data by application | page |
| COPDGene | Inspiratory and expiratory chest CT | About 10,000 smokers | Spirometry, diffusing capacity | Controlled (dbGaP and the study data center) | paper verified; site unreachable |
| [Lung CT with perfusion SPECT](https://zenodo.org/records/15650888) | CT with lobe and trachea masks, plus co-registered perfusion SPECT | 100 studies | Regional perfusion (SPECT taken on average 61 days from the CT) | Restricted: access request; CC BY 4.0 once granted | page, rechecked |
| [Regional ventilation by impedance tomography](https://zenodo.org/records/14939011) | Derived measures only | Cohort not stated | Regional ventilation | Open, CC BY-NC-ND 4.0 | page |

### 4.3 Bone

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [spineFE-benchmark](https://github.com/Bonelab/spineFE-benchmark) | Vertebra CT with masks, plus finite-element models | 1,194 vertebral models | Stiffness and strength are computed, not measured | Open, CC BY-SA 2.0; code GPL-3.0 | page |
| [Bone-screw micro-CT](https://zenodo.org/records/8405457) | Micro-CT models of bone with screws | Not stated; 13.2 GB | Measured screw push-in force | Open, CC BY 4.0 | page |
| [Manatee trabecular bone](https://datadryad.org/dataset/doi:10.5061/dryad.j0zpc869n) | Mechanical tests and bone dimensions; no scans | 20 animals | Compressive strength, stiffness, toughness | Dryad login | page |

### 4.4 Liver

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [TRISTAN](https://zenodo.org/records/15610541) | Parameter tables only; no images or masks | 8 volunteers | Uptake and excretion rates from dynamic MRI; liver function labs | Open, CC BY 4.0 | page, rechecked |

### 4.5 Muscle

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [NHANES DXA and grip strength](https://wwwn.cdc.gov/nchs/nhanes/search/datapage.aspx?Component=Examination&CycleBeginYear=2013) | Tabular body composition; no images | Thousands per cycle | Handgrip strength | Open | page |

### 4.6 Plant transport

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Grass leaf veins](https://datadryad.org/dataset/doi:10.5061/dryad.jsxksn0h1) | Vessel diameters along leaves, six prairie grass species | About 5 plants per species | Gas exchange per leaf | Dryad login | page, rechecked |

### 4.7 Organ size against demand or body size

| Dataset | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Mammalian brain and body mass](https://datadryad.org/dataset/doi:10.5061/dryad.5kh0b362) | Species-level table; no imaging | 630 species | None measured; body mass as a demand proxy | Dryad login | page |
| [Island dwarfed deer](https://datadryad.org/dataset/doi:10.5061/dryad.gqnk98stm) | Skull and brain measurements | Not stated | None measured | Dryad login | page |

Searched for and not found in this section: coronary anatomy paired with measured fractional flow reserve; human trabecular or cortical bone micro-CT with compression-to-failure tests; kidney imaging with lab-measured function and masks; liver imaging with ICG clearance; pancreas volume with insulin or beta-cell measures; open muscle MRI with measured strength; hyperpolarized-gas ventilation MRI with spirometry; vascular geometry with measured per-vessel flow; spirometry in the public NLST tables.

## 5. NCA benchmarks, model collections and simulators

### 5.1 NCA datasets and benchmarks

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Growing Neural Cellular Automata](https://distill.pub/2020/growing-ca/) ([code](https://github.com/google-research/self-organising-systems)) | 10 emoji targets plus a planaria image; reference notebooks; the de facto growth benchmark | 10 targets | Regeneration after damage is the only functional criterion | Code Apache-2.0 | page |
| [Self-Organising Textures](https://distill.pub/selforg/2021/textures/) | NCA trained to produce textures | Several textures | None | Code Apache-2.0 | page |
| [DTD](https://www.robots.ox.ac.uk/~vgg/data/dtd/) | Texture images with attribute labels | 5,640 images, 47 categories | None | Download for research; no formal licence | page |
| Self-classifying MNIST digits (notebook in the Google repo) | NCA that grows digit-specific patterns | MNIST | Classification outcome | Code Apache-2.0 | repo listing verified; article not opened |
| [ARC-NCA](https://etimush.github.io/ARC_NCA/) | NCAs used as developmental programs on ARC tasks | 262 public tasks | Solve rate | Open | page |
| [CAX](https://github.com/maxencefaldor/cax) | Library of 25+ CA and NCA systems in JAX | 25+ systems, about 35 notebooks | Task losses in the examples | MIT | page |
| [Lenia](https://github.com/Chakazul/Lenia) | Continuous CA simulator and pattern collection | Dozens of patterns | None | MIT | page |
| [NCA survey, From Cells to Pixels](https://arxiv.org/abs/2506.22899) | Survey; reports that there is no standard morphogenesis benchmark | One paper | Not applicable | Open | page |
| Awesome NCA lists ([dwoiwode](https://github.com/dwoiwode/awesome-neural-cellular-automata), [MECLabTUDA](https://github.com/MECLabTUDA/awesome-nca)) | Paper and code indexes | Dozens of entries | Not applicable | Open | page |

### 5.2 Pretrained NCA model collections

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| Growing NCA models.zip (in the Google repo) | Pretrained weights for the 10 emoji targets | 10 targets, several runs | Regeneration demos | Apache-2.0 | page |
| [3d-artefacts-nca](https://github.com/real-itu/3d-artefacts-nca) | Pretrained voxel NCAs for Minecraft structures, including a Caterpillar and a FlyingMachine | 8 models | Machines move in the simulator | MIT; needs a Minecraft server; last pushed 2021 | page |
| [Hexells](https://github.com/znah/hexells) | Hexagonal-grid texture NCA | One system | None | Apache-2.0 | metadata |
| Hugging Face | No pretrained NCA models found | None | None | Not applicable | page (API queried) |

### 5.3 Artificial platforms that pair morphology with function

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Evolution Gym robot datasets](https://huggingface.co/datasets/EvoGym/robots) ([site](https://evolutiongym.github.io/)) | Voxel soft robots, each with the reward it achieved on one of 32 tasks | 90,563 robots; a second set adds 2,500+ with policies | Reward per robot | Open, CC BY-NC 4.0; simulator MIT | page, rechecked |
| [PhysiGym](https://github.com/Dante-Berth/PhysiGym) | Reinforcement-learning environment on PhysiCell tumour-immune simulations | 2 models | Reward | BSD-3-Clause; beta | page |
| [Revolve2](https://github.com/ci-group/revolve2) | Modular-robot evolution framework | Framework | Locomotion fitness | LGPL-3.0 | page |
| [EvoSo](https://github.com/skriegman/evosoro) | Soft-robot evolution pipeline on Voxelyze | Framework | Locomotion fitness | MIT; older | metadata |
| [Reconfigurable organisms pipeline](https://github.com/skriegman/reconfigurable_organisms) | Evolves cell configurations for locomotion | Per paper | Locomotion fitness | CC0-1.0; Python 2.7; unmaintained | page |
| [NeuroMechFly v2](https://github.com/NeLy-EPFL/flygym) | Biomechanical fly model | One fixed morphology | Locomotion | Apache-2.0 | page |

### 5.4 Cell and tissue simulators

| Resource | What it models | Function output | Access / licence | Status |
|---|---|---|---|---|
| [PhysiCell](https://github.com/MathCancer/PhysiCell) | Agent-based multicellular growth in 3D; 20+ sample projects | Simulated growth, mechanics, substrates | BSD-3-Clause | page |
| [PhysiBoSS 2.0](https://github.com/sysbio-curie/PhysiBoSS) | Intracellular Boolean networks inside PhysiCell cells | Simulated phenotype | Licence not stated | page |
| [CompuCell3D](https://github.com/CompuCell3D/CompuCell3D) | Cellular Potts multiscale tissue simulation | Simulated mechanics | MIT | page |
| [Chaste](https://github.com/Chaste/Chaste) | Cell-based, cardiac and lung models | Simulated electrophysiology and mechanics | BSD-3 | page |
| [Morpheus](https://morpheus.gitlab.io/) | Multiscale Potts, ODE and PDE simulation | Simulated pattern formation | BSD | page |
| [tyssue](https://github.com/vivarium-collective/tyssue) | Epithelial vertex models | Mechanical energies and forces | GPL-3.0; original repo archived November 2026 | page |
| [CellModeller](https://github.com/cellmodeller/CellModeller) | GPU multicellular growth | Simulated growth | Licence not stated | page |
| [BioDynaMo](https://github.com/BioDynaMo/biodynamo) | Agent-based simulator platform | Simulated growth and mechanics | Apache-2.0 | page |
| [BETSE](https://github.com/betsee/betse) | Bioelectric tissue simulation | Voltage and concentration fields | BSD-2 | page |
| OpenWorm [c302](https://github.com/openworm/c302) and [Sibernetic](https://github.com/openworm/sibernetic) | Whole-organism worm models | Simulated locomotion | c302 MIT; Sibernetic not stated | page |

### 5.5 Vascular adaptation and flow-network models

| Resource | What it models | Function output | Access / licence | Status |
|---|---|---|---|---|
| [Secomb lab code](https://github.com/secomb) (also 2.9) | Structural adaptation, haemodynamics, oxygen transport | Simulated flow and oxygen delivery | Open; no licence files | page |
| [Hu and Cai reimplementation](https://github.com/kirkegaardlab/gradnodes) | Adaptive transport networks with node positioning | Energy dissipation | MIT | page |
| [Physarum agent-based model](https://github.com/fogleman/physarum) | Particle system forming transport networks | None scored | MIT | page |
| [VascuSynth](https://github.com/sfu-mial/VascuSynth) | Grows 3D vessel trees from oxygen-demand maps | Perfuses the supplied demand | Apache-2.0 (fork) | page |

### 5.6 Plant growth models with function

| Resource | What it models | Function output | Access / licence | Status |
|---|---|---|---|---|
| [CPlantBox](https://github.com/Plant-Root-Soil-Interactions-Modelling/CPlantBox) | Root, stem and leaf growth with water and carbon dynamics | Water and carbon fluxes | GPL-3.0 | page |
| [OpenSimRoot](https://gitlab.com/rootmodels/OpenSimRoot) | 3D root growth coupled to soil | Water and nutrient uptake | Licence not shown | page |
| [L-Py](https://github.com/openalea/lpy) | L-system plant growth | Shape only | CeCILL | page |
| [GroIMP](https://grogra.de/) | Growth-grammar modelling platform | Light interception in some models | Free | page |
| [LIGNUM](https://github.com/lignumsystem) | Tree growth driven by photosynthesis | Photosynthetic production | Licences not displayed | metadata |

### 5.7 Regeneration models

| Resource | What's in it | Scale | Function | Access / licence | Status |
|---|---|---|---|---|---|
| [Lobo and Levin planarian models](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004295) | Formalised planarian regeneration experiments plus reverse-engineered regulatory network models | 16 experiments | Regeneration outcome per cut | Paper CC BY 4.0; code licence not stated | page |

Searched for and not found in this section: a published platform for comparing morphogenesis models; a standardised NCA regeneration benchmark with fixed damage protocols; the raw Physarum data behind Tero et al. 2010; Jeff Jones' 2010 Physarum implementation; an NCA model zoo on Hugging Face; public EmbryoMaker code; a dataset of all possible planarian cuts; Sage Jenson's Physarum code; a licence file for the Secomb code.

## 6. Gaps across all sections

Things that were searched for and did not turn up as public data:

- A vascular or transport network shipped as geometry together with measured per-vessel flow. The closest items are the Secomb and Pries structural files with total flow only, one 50-segment rat brain network for which the Secomb site gives a flow per segment that is probably computed rather than measured (2.1), the velocity maps from one mouse brain (2.1), and in-vitro 4D flow phantoms (2.4).
- Clinical shape paired with function for the coronary arteries (fractional flow reserve), the kidney (measured clearance with masks), trabecular bone (compression to failure), and muscle (measured strength with images).
- An open in-vivo cohort 4D flow MRI dataset.
- Raw measurement tables from the classic branching-law and coronary cast studies.
- Lymphatic and mycelial network datasets.
- Time-lapse of branching organs: lung, kidney, mammary gland, salivary gland, prostate and developing vasculature are imaged in papers, but no public 4D image dataset was found. What is public over time is whole embryos with cell-level lineage (C. elegans, ascidian, zebrafish, fly, beetle), one mouse E7.5 example, and plant root time-lapse.
- A standard morphogenesis or NCA regeneration benchmark.
- A population-scale shape model for abdominal organs (heart, rib cage and skull models do exist).
- Several atlas hosts were unreachable at the time of the survey: MM-WHS, LiTS, Z-Brain, the Michigan human embryo MRI, DMDD, and the M&Ms challenge site. They may exist; their current access route is unconfirmed.

