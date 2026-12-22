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

### Status

The inventory is factual. The shortlist and the order above were recommended on 2026-12-22 and have not been adopted. Nothing has been downloaded or built.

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
| [Secomb lab microvascular networks](https://sites.arizona.edu/secomb/microvascular-networks-3d-structural-information/) | Rat mesentery networks as text files with topology, segment lengths and diameters; linked pages hold 3D structures for skeletal muscle, rat tumour and brain | Mesentery networks of 546 and 913 segments, plus a 23-segment hypothetical network | Total blood flow given for the two mesentery networks (402 and 1113 nl/min); per-segment flow is simulated with the lab's own code | Open; cite the papers | page, rechecked |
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
| [ImageCAS-X](https://zenodo.org/records/23562647) | Coronary CT angiography with centerlines, lumen and segment masks, meshes and scan-level descriptors | 800 scans; 2.6 GB | None | Open, CC BY 4.0 | page, rechecked |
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
