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
