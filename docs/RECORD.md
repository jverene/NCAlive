# Record of the work, 2026-12-20 to 2026-12-24

This is the record of how the repository came to be in its present state: every request, what was done in answer, what was found, what went wrong, and how each wrong thing was caught. It is written so that the theory notes do not have to carry the history, and so that nobody has to trust a conclusion without seeing what it went through.

## How to read this record

- **Owner** is the project owner, GitHub account `jverene`. **Assistant** is the model that wrote the notes, the scripts and this record. **Reviewer** is a second model, whose text the owner pastes into the conversation. There were four such pastes that reviewed the assistant's work; they are called the first to the fourth review. The owner also pasted proposals written by other models, which are named where they occur.
- The owner brings the questions, the constraints and the corrections, and leaves the formal mathematics to the assistant. The owner said so: "like idk how to do math so its mostly up to you and im learning as i go".
- **Sources.** The conversation, read back from the session log on 2026-12-22; the git history; and the scripts, all re-run on 2026-12-22. A figure is given here only if one of those three holds it.
- **Quotations from the owner are as typed**, spelling included. Where a passage contains a pasted review, that is said.
- **A scratch number** is one produced during the conversation by code that is not in the repository. Scratch numbers are labelled as such. None is relied on for a conclusion. The rule in `DATASETS.md`, "Keeping data apart", forbids typing one into a result.
- Every proposition mentioned is stated and proved in `theory/NOTES-01` to `NOTES-04`, and indexed in `theory/README.md`. The provenance of every data number is in `docs/DATA.md`.
- **Sources for 2026-12-23 and 2026-12-24.** The conversation, read back on the evening of 2026-12-23 from the transcript the session keeps; the git history; and the scripts, re-run. The assistant's memory of the morning does not reach back that far, because its context was compacted while it worked. Nothing in the entry for that day is written from memory alone. Where a fact about that day could not be found again in the transcript, the entry says so.
- **A tagged run** is a folder under `results/growth/` holding an `origin.json` that says its network is simulated and names the rule, the setting, the lattice, the seed and the commit of the code. Every number from a simulation is read from the summary of tagged runs by a committed script, `python3 -m growth.table`. The runs are not in git; the scripts that make and read them are.

## Timeline at a glance

| When | What happened | Where it lives |
|---|---|---|
| 2026-12-20 | The owner sets out the aim in their own words. `PRD.md` is empty at that moment | `PRD.md` |
| 2026-12-20, 00:19 | `PRD.md` is written, in another tool. It is version 0.1 and 955 lines | `PRD.md` |
| 2026-12-20 | The owner corrects the assistant's framing. The assistant reviews the PRD. The owner raises the morphogenesis question | below |
| 2026-12-21 | The owner asks why existing datasets cannot be used. The dataset survey begins | `DATASETS.md` |
| 2026-12-21 to 22 | The survey is compiled in five parallel searches | `DATASETS.md` |
| 2026-12-22 | The owner brings a theory proposal from another model. The theory programme begins: Notes 01, the first review, Notes 02, the second review | `theory/NOTES-01`, `NOTES-02` |
| 2026-12-22, about 06:00 local time | The git repository is initialised and its first commit made | the git history |
| 2026-12-22 | The owner asks for the repository to be public and for the data to be downloaded. Both are done | `data/MANIFEST.md` |
| 2026-12-22 | First look at the mesentery junctions. The energy idea, the third review, a contest, the fourth review, a second contest. Notes 03 | `theory/NOTES-03` |
| 2026-12-22 | The owner asks that data never be mixed up. An audit finds one slip and two unverified assumptions. All are fixed | `DATASETS.md`, "Keeping data apart" |
| 2026-12-22 | The owner asks for everything to be documented in extreme detail before proceeding | this record, `docs/DATA.md`, `docs/NEXT-PHASE.md`, `README.md` |
| 2026-12-23, 03:19 to 03:27 | The owner says "continue". Before anything is built, the plan's statement of Proposition 13 is corrected | `docs/NEXT-PHASE.md` |
| 2026-12-23, 03:25 to 13:21 | The check of Notes 04 is built, with exact solves. The owner says "continue" again at 13:16. Notes 04 is written section by section | `theory/NOTES-04`, `theory/check_network_growth.py` |
| 2026-12-23, 13:22 to 17:26 | The growth simulation is built module by module. Set to work on the check of Notes 04, it exposes five faults in it. The owner says "continue" at 17:10. The first tagged runs | `growth/` |
| 2026-12-23, 17:26 into the evening | Runs on the lattice with diagonals expose a fault in the measurement and a cycle in the rule. The solver learns three things. A fifteenth proposition. The nudge test. Every run is made again from one commit | `growth/`, `theory/NOTES-04` |
| 2026-12-24, midday | The owner says "continue. and continually document". The runs are found to carry four different commits in their tags, and are made once more. The nudge test shows that some rest states sit in narrow basins: a sixteenth proposition. The notes, the plan's status and this record are brought up to date | `growth/`, `theory/NOTES-04`, `docs/NEXT-PHASE.md` |

## The project and the PRD (2026-12-20)

**What the owner set out.** The first message of the project, sent while `PRD.md` was still an empty file: "if you look at the PRD we have a very general idea of what we want to do. ultimately i think we should be trying multiple ways to make it possible for NCAs to grow to serve one function (real organism that actively trains as it runs without dying kind of) and just keep real world implications in mind in terms of like organ growing, nanobots, things of that nature. but also like if you look at NCA the step up from CA to simulate bio systems more accurately it used math methods to do that. like mordvintsev 2020 added stochastic updating and alive masking (on top of a RRCNN obviously) but you get the point. what do you think"

Three things in that paragraph have guided everything since:

1. An NCA that grows to serve one function, as a real organism does, and keeps training as it runs without dying.
2. More than one mechanism is to be tried.
3. Real-world implications stay in view: organ growth and nanobots.

A fourth is the precedent: the step from cellular automata to NCAs added mechanisms that were mathematically grounded and biologically motivated, stochastic updating and alive masking. The next step should be of that kind.

**The first answer, and a mistake in it.** The assistant answered without a PRD to read. It grounded itself in the owner's earlier project, the neuromodulation paper, and called NCAlive "the natural successor to EvoRobust". It asked whether NCAlive should fork that codebase. That answer also set out three cautions that still stand:

- "Learns during life" is already claimed: Sakana's Petri Dish NCA adapts within a lifetime, and the LNDP paper has experience-dependent plasticity in developmental programs. The assistant had read summaries, not the papers.
- Dying has several modes that pull against each other: diverge, overgrow, go rigid, drift. "Alive" needs a panel of measures, not one.
- In a stationary world a frozen rule is optimal, so plasticity has nothing to earn. It shows only when the world shifts.

**The correction.** The owner wrote: "check prd now. and no neuromodulation was a previous paper and sure obviously we are gonna test from neuromodulations thesis but its not like directly chained to each other". The assistant dropped the fork question and rewrote its notes. NCAlive is its own project, which may test the earlier paper's thesis.

**The PRD.** `PRD.md`, "Persistent Neural Cellular Automata", version 0.1, a master research and implementation specification of 955 lines, generated in another tool. It specifies one canonical organism with one continuous lifetime, learning online by truncated back-propagation through time with Adam, no target morphology and a homeostasis loss. It sets milestones M0 to M7 and three tasks: delayed XOR, cue-response associations and spatial source localisation.

**The assistant's review of the PRD.** Its verdict was that the framework was disciplined and should be built from, but that it fixed the two things the owner wanted to explore, what the organism does and how it learns.

1. **The tasks do not need an organism.** The owner's message described something that grows to serve a function. The PRD went toward a cognitive organism. No body is required: a blob or a plain recurrent network solves all three tasks. So the two comparisons the thesis rests on would probably come back null for a boring reason. If organs and nanobots are the anchor, the first tasks should be ones where shape is the solution. Transport is the obvious one.
2. **The first milestone, "viable organization", is undefined without a function.** With only homeostasis in a range and a cost on active cells, a featureless blob passes every criterion.
3. **The learning rule is where "multiple ways" should live**, and the PRD picks one early. Three suggestions: make the learner swappable from the start; treat stability as a property to compare, not only an engineering matter; and note that elastic weight consolidation anchors its estimate at task ends, which one continuous lifetime never supplies.

Smaller points: the loss signs in one section are inverted; two sections have mangled formulas; and the Petri Dish NCA paper should be read before the second milestone.

What the assistant would keep as is: the single-organism invariant, the failure list, reporting failed seeds, no automatic rewind, and the stop before online learning.

One decision was put to the owner, the anchor, brain or body. It has not been taken in words. The work since has followed the owner's first message and taken transport as the function.

## Function-first morphogenesis: the question and the minimal experiment

**The question, in the owner's words.** Sent on 2026-12-20, after the PRD review: "more ideas: also in a different case cuz im thinking about organ growth and nanobots, morphogenesis is the study of a collective of cells and hwo they know what to grow what and when to stop growing. so can we train NCAs to meet a function/purpose that certain cells do and see if they always grow into a certain shape? like then if we can prove that its similar mathematically (use a proof or a theorem) in hamming distance or something to human organs that we test function for reciprocally (or any organ, i guess we test for all) then we can say the relation between this simulated average morphology and the real world human morphology when mapped to pixels or 3d can be modeled by ___. or something like that what do you think"

The same message carried an answer from another model, which gave the direction its name, function-first morphogenesis, and stated its hypothesis: under a fixed environment, resource budget, cell-rule class and functional objective, does development converge to a reproducible family of morphologies, and does that family resemble the biological structures that perform the same function.

This is the research question that the theory in this repository serves. Its parts are:

1. Train an NCA to a function, with no shape target.
2. See whether the shape it grows into repeats.
3. State, as a theorem, the relation between the simulated shape and the shape of real organs that perform the same function.

**The assistant's first answer: aim for a law, not a distance.** Murray's law is the realistic shape of the blank in the owner's sentence. Minimising pumping power plus the cost of maintaining blood gives flow proportional to radius cubed, so at each branch the parent's radius cubed is the sum of the children's. That is a theorem about a relation between measurements, not about voxel positions, and it holds across species whose vessels differ in detail. NCA voxels do not map to millimetres, so scale-free relations are the only comparison available. Neither of the two bounds in the pasted answer holds at voxel scale: similar function does not imply similar shape, and similar shape does not imply similar function, because flow goes as radius to the fourth and one missing voxel can sever a network. What is provable is narrower, and says nothing about biology. The biological correspondence can only be an empirical comparison of laws. Rediscovering Murray's law would be a validation, not a discovery. The open question is which functions have one anatomy and which have many.

Three things the pasted answer had missed: whether the shape comes from the function or from the convolutional network's inductive bias, which is settled by changing the rule class; damage as the cheapest probe of uniqueness; and that this is development over many runs, not one lifetime, so it is its own experiment sharing the NCA code. On testing all organs: only functions that can be simulated can be tested. Transport is the right start.

**A detour, and the owner's response.** The owner brought the other model's reply. It dropped its two bounds and proposed a "revised research question": can local developmental rules learned from global functional objectives recover known scale-free transport laws, tried as a family of objectives whose predicted exponent changes. The owner rejected the substitution. Their words are recorded in the assistant's notes of 2026-12-21, and the constraint is written into the survey: "take it back to first principles, theres no need to overcomplicate, don't just change the revised research question theres probably a way to make it work".

That instruction has been treated as standing. It is a constraint in `DATASETS.md`. The assistant also keeps it as a rule for its own work: keep the experiment minimal, keep the owner's question, and when a critique says a claim overreaches, prove it as stated rather than rename it.

**The minimal experiment.** A 2D transport task: a source, two or three sinks with demand, and cells that form conduits. Four conditions, each with its reason, each derivable on paper:

- **The reward saturates at demand.** If reward is proportional to delivered flow, the best size is zero or the maximum, because flux through a tube scales with its width and so does cost. A cap makes growth stop when demand is met, so size tracks demand. This is also the beginning of an answer to "when to stop growing".
- **A small background leak.** If only cells conduct, the reward is exactly zero until a complete conduit exists, so there is no learning signal to build one. A small background conductance makes the signal dense without moving the optimum.
- **Two or three sinks.** With one source and one sink the optimum is a straight tube. Branching starts at two sinks, and that is where shape selection becomes a question.
- **Sink positions move during training.** With a fixed layout a rule can learn one shape for that layout, which is target-shape learning in another form.

Then the same rule is regrown many times, and independently trained rules are compared, to see what repeats. The first measurements need no theorem: flux delivered per sink, cell count against demand, and grown masks overlaid on one layout.

It is a sibling of the PRD's one-lifetime work, not a part of it, because learning a rule takes many runs. It shares the NCA code. It has not been built. The plan is in `docs/NEXT-PHASE.md`.

## The dataset survey (2026-12-21 to 22)

**The request.** The owner wrote: "why cant we use existing datasets on this maybe. if there are any i know its probably hard. dont make finalized decisions just report on what is available. and be very thorough diligent and extensive". The assistant accepted the push: it had leaned on "simulate it" without checking what real data existed.

**What was done.** `DATASETS.md` is an inventory in six sections, compiled by five parallel searches, one per category:

1. Static 3D organ shape.
2. Branching transport networks.
3. Developing organs over time.
4. Shape together with measured function.
5. NCA benchmarks, model collections and simulators.
6. What was searched for and not found.

Each entry carries a status: whether the search opened the dataset's own page, read only the record's metadata, saw only third-party lists, or whether the main session rechecked it.

**How the searches ran.** Two went quiet: the one on benchmarks had run 46 minutes with no progress in the last 15, and the one on static organ shape stopped for a time. Three reported first, then four, then all five.

**What the main session rechecked.** It opened fourteen returned records itself. Thirteen matched the search's description. The Cell Tracking Challenge entry needed a correction.

**What could not be reached.** The web search quota ran out partway and is not available again until 2026-12-27. Later entries came from opening pages directly and from the Zenodo, GitHub, arXiv and Dryad indexes, so anything that needed a keyword search to find may be missing. Several hosts were unreachable: LiTS, MM-WHS, Z-Brain, DMDD, CAMUS, COPDGene and the M&Ms site. A kidney-organoid light-sheet deposit in the Image Data Resource timed out twice, so its contents are unconfirmed. One count conflict is unresolved: two searches reported the ACDC dataset as 100 labelled patients and 150 exams.

**The gaps it found.**

- No public network ships geometry with measured flow per vessel. The closest are the Secomb and Pries structural networks with total flow only, velocity maps from one mouse brain, and in-vitro flow phantoms.
- No public 4D image series of a branching organ developing. The papers image them; the data is on request.
- No clinical dataset pairing shape with measured function for coronary flow reserve, kidney function, bone or muscle.
- No standard benchmark for morphogenesis or NCA regeneration.
- No lymphatic or mycelial network datasets.

What is abundant: static organ masks from thousands of CT and MRI scans, whole-embryo time-lapse with lineage for small organisms, vessel and airway segmentations, and one large artificial shape-with-function set.

**The recommendation.** The owner asked: "ok so what do you think is most useful? or can we use a mix of all to sort of compile something and work through it". The assistant's answer was that the most useful single resource is the Secomb lab material: rat mesentery networks, their flow code and their adaptation model, in one place. Mesentery is a flat tissue, the closest real match to a 2D simulation. A small mixture is better than one dataset, with one job per dataset; compiling everything into one corpus would not work. The order proposed: a reference sheet of statistics from real networks; a flow simulator checked against the Secomb code; the minimal NCA experiment; a comparison. It was marked as a recommendation and stayed that way until the owner approved downloading.

**The Purpose section.** The owner wrote: "btw also document the purpose of these like what i told you and what we are tryna do". The survey now opens with the question in the owner's words, where it comes from, the first experiment and the reason for each condition, the owner's constraints, why existing datasets were considered, one job per dataset, the rules for keeping data apart, and the status.

## The theory programme (2026-12-22)

**A proposal from another model.** The owner brought an "NCA Developmental Response Field Theory" and asked "how true do you think this is". It defined a rule-induced response field, a map from the law of the seed, the environment history and the intervention history to the probability law of development, and proposed four theorems.

The assistant's verdict:

- **What holds.** The four theorems are correct under their assumptions. The concepts are used correctly. The cited NCA papers exist; three were checked on arXiv. The central question is a real improvement: can one rule be canalised against seed and perturbation noise while staying plastic to changes in demand.
- **What is weaker than it sounds.** Three of the four theorems are textbook and none is specific to NCAs: measurable maps compose; local rules have finite propagation speed; the variance decomposition of sensitivity analysis. The third theorem's assumption fails on real NCAs, because alive masking is a hard threshold, so the step is not Lipschitz. Its corollary about sharp transitions does not follow in practice. The second does not cover the transport experiment, because a flow solver recomputes the whole field in one step. And response fields of real organs cannot be compared with available data.
- **What to take.** One question and four measurements, run on the planned experiment: canalisation, plasticity, functional adaptability, and whether independently trained rules respond the same way.

The proposal was not developed further in this repository.

**What the owner wants from theory.** In their words: "well to get to what we wanna prove i think we first need a clearer set definition of a good theory paper or a good theorem for the whole field to use yk? like we could get a few solid preprints out of this just so we can recite in the main papers so it doesnt get cluttered yk. separation of contributions. like i dont agree with from textbooks but like maybe just doing some hard raw math putting all these proofs together to get another proof or somethign under another variable. idk is that how math works"

The assistant's answer: definitions can be the contribution; chaining known results is normal, and counts when the composition produces something an expert could not rebuild in an afternoon; a theorem is judged by tests, not effort. For a companion preprint to earn its place, the main paper should contain about three sentences of the form "by Theorem X of the companion". One theorem that would pass the tests is spatial integral action, with the internal model principle behind it; its novelty was unverified because search was unavailable.

**The owner's reply.** "but thats kind of what im trying to get at. why dont we turn these textbook theorems into something specific for NCAs. like idk how to do math so its mostly up to you and im learning as i go but do you get the gist of what im trying ot say?"

The assistant did the work of specialising instead of describing it: four propositions, each a standard result with something only an NCA has added, each with a proof and a brute-force check. The check ran first with 651 steps carrying a difference and no violation, 300 sub-margin changes that kept the live pattern, 600 of 600 constructed crossings that flipped a cell, and an input difference of two billionths that changed an output by up to one. That is Notes 01.

**What the theorems are for.** The owner, in the message that also carried the first review: "yeah also the important thing is with these datasets that we have we only have certain variables we can input. so we kind of need theorems/proofs that allow us to input that data and turn it into either nca inputs or outputs so we can measure and objectify even when data isnt super clean or direct. like for stress and sleep as an analogy we don't have a direct measure of stress maybe but we do have sleep and we can reverse prove stress from there or something."

That analogy became the schema of Notes 02: a link between what is measured and what is needed, a restriction that can be checked on the observations alone, a recovery of the needed quantity, and a sensitivity to error.

## Notes 01: four propositions for NCAs, and the first review

**Content.** `theory/NOTES-01-nca-specific-propositions.md` states and proves four results about a neural cellular automaton with alive masking.

- **Proposition 1.** Influence travels only through live cells. The difference between two runs stays inside the light cone intersected with the cells live in at least one run.
- **Proposition 2.** Moving the seed is moving the environment. A symmetry of the grid carries a run to the shifted run, so seed placement and environment placement are one variable.
- **Proposition 3.** Alive masking makes development piecewise smooth. Inside a margin from the alive threshold the step is Lipschitz; when the margin is crossed a cell is born or dies and the step can jump. A lemma bounds the growth of a perturbation that stays inside the margin.
- **Proposition 4.** Exact tracking, pruning and a maintenance cost cannot all hold. For a rule that reads only unmet demand, no equilibrium has both exact tracking and a conduit.

**The check script.** `theory/check_propositions.py` builds a 9 by 9 grid with three channels and an alive threshold of 0.1, and tests Propositions 1 to 3 by brute force on a zero-padded grid and on a torus. Proposition 4 is algebra and is not simulated.

**The first review**, pasted by the owner, ran both scripts and made five points.

| The reviewer's point | What was done |
|---|---|
| Proposition 3's second statement did not follow as worded. The difference at a crossing need not stay large, as the live-side output can itself approach zero | Reworded: the step is discontinuous at a crossing whenever the output on the live side is nonzero. The jump test now reports how many rules show a jump, not only the largest one |
| Some failures would still have printed "all checks passed": crossings that do not flip, a zero jump, no completed trial, controls that match | Rewritten as twelve named assertions, including non-vacuity and control conditions |
| The lemma guaranteed the matching live pattern only up to time $T - 1$, not at $T$ | Now stated for times 0 to $T - 1$, and for time $T$ only when the final difference is also inside the margin |
| "Fragments cannot coordinate" was too broad. Fragments can grow toward each other, or be coupled by an external field | Narrowed to a sufficient condition: no influence passes through space that stays dead in both runs |
| Proposition 4 was about one integrator, and broader than its algebra. It should be renamed, and the "oscillation instead of settling" claim should be proved or removed | Not renamed, on the owner's instruction. Proved in a general form under two hypotheses, with a linear corollary, an example showing that the hypothesis is necessary, and a statement of scope. The oscillation claim was removed and listed as an open target |

**The owner's instruction on the last point.** "but its bad adivce to chance the name, dont change who you want to be change who you are. sos just edit it until its right if necessary, if not then ignore".

**The second review confirmed the result.** It checked the general proof of Proposition 4 under its two hypotheses and the necessity example, and re-derived the slope and variance formulas of Notes 02.

**Check results on 2026-12-22.** All twelve assertions held. On the zero-padded grid, 336 steps carried a difference, none violated the bound, and live cells made the bound tighter than the plain cone in 287 of them. On the torus, 315 and 280. Twenty fragment runs all showed a difference somewhere and none in the distant region. Covariance held exactly and all twenty control runs differed. Every constructed crossing flipped its cell. Of 200 sub-margin trials, 195 met the hypothesis throughout and none of those violated the bound. All 20 rules showed a jump at the threshold, the largest being 1.0.

## Notes 02: what can be recovered from radii, and the second review

**Content.** `theory/NOTES-02-what-can-be-recovered.md` takes the variables a vessel dataset has, radii and topology, and recovers the variables the experiment needs, flows and demands.

- **Proposition 5.** Radii give flows up to one scale factor. A measured total inflow fixes the factor.
- **Proposition 6.** Conservation identifies the exponent, and the identification is unique.
- **Proposition 7.** Which junctions carry the information: balanced ones. The slope is $H(p) / (\alpha p)$, where $p$ is the larger child's share, so a junction with a tiny side branch says almost nothing.
- **Proposition 8.** The error budget. Flow error is the exponent times the radius error. One junction's exponent has an error of 15.9 standard deviations of the radius noise when balanced and 226 when nearly degenerate.

**The check script and its bugs.** `theory/check_identification.py` builds synthetic trees with a known law and tests Propositions 5 to 8. Its first run failed. The causes were three bugs in the script and one formatting error, none in the mathematics: a tree with no junction returned a default grid value as its exponent, fixed by requiring at least three junctions; the information formula was compared against an unnormalised derivative; a comprehension used a stale pair of variables. After the fixes all nineteen assertions held. The exponent from 333 junctions was exact; the single-junction error formula matched simulation to within 4%; under absolute radius noise the flow error was 0.068 for large vessels against 0.25 for small ones.

**The second review**, pasted by the owner, ran both suites, confirmed the proofs of Propositions 4 to 8, and made six points.

| The reviewer's point | What was done |
|---|---|
| One real error: the slope in the plain reading of Proposition 7 was given as 0.46 divided by the exponent | Corrected to $2 \ln 2 / \alpha^*$, about 1.39. The old number was the value at an exponent of 3, divided again |
| Trials dropped from the search range at $p = 0.99$ compared a truncated sample with an untruncated formula | Investigated. In all 193 of 1,500 trials the noise had made the parent no wider than its larger child, which makes the residual negative for every exponent. Those junctions have no exponent at all. The script now counts them and the notes say what the figure leaves out. At $p = 0.95$ and below none were dropped |
| The flow-error assertion is an identity by construction | Agreed. It and the table row now say that it checks the noise generator. The stated tolerance moved from 3% to 3.2% |
| The download size of ImageCAS-X did not match: 2.6 GB in the survey against 934 MB in the notes | The record has two parts: 934 MB of data and 1.6 GB of pretrained weights. The download later confirmed which archive is which |
| Risk of circularity with Murray's law | A new section: only terminal demands read from radii enter the NCA's environment, and internal radii and flows never reach the loss |
| Consider the Secomb networks before ImageCAS-X | Recorded as the order of the real-data check, with ImageCAS-X second for cohort statistics |

**Two changes the assistant made on its own.** The status lines of both notes now say "a review by another model" where they had said "an external review", so that they cannot be read as peer review. And the circularity section was corrected again after the fourth review: the leaves of the mesentery networks include inlets, and an inlet is a source, not a sink.

## The repository

**The request.** It came at the end of the second review: "btw under username jverene on github init this repo and commit everythign incrementally like just super small stuff it should be like 50 a day as we continue to work on this".

**How it was done.**

- `git init` with `main` as the default branch. One initial commit on `main`, made at 06:01 local time on 2026-12-22: the PRD and `.gitignore`.
- A working branch, `notes/theory-and-datasets`, for everything else, because the assistant's standing rule is not to commit straight to a default branch. The branch has not been merged. That is the owner's call and it has not been given.
- The three documents that already existed were committed one top-level section at a time. A small scratch script outside the repository wrote each prefix of the file, committed it, and checked at the end that the file was unchanged. Notes 01 took nine commits, Notes 02 twelve, and the dataset survey nine. Each review fix was its own commit. The scripts were one commit each. That made 40 commits before the repository went online.
- Later documents followed the same practice. `docs/DATA.md` took nine commits and Notes 03 twelve, each followed by separate commits for corrections.
- Commit messages follow Conventional Commits, with types such as `docs`, `test`, `fix` and `feat`, and a scope such as `theory`, `data` or `datasets`.
- Commits are authored under the owner's global git identity.
- What is ignored mirrors the owner's earlier repository: Python caches, virtual environments, the tool directories `.zcode/`, `.pair/` and `.v2c/`, everything under `data/` except the manifest, and `results/`, where simulated outputs go and are never mixed with `data/`.

**Visibility.** The repository was created private, because the owner had not said. The owner then wrote "public. and yeah just download whatever", and it was made public on 2026-12-22.

**What is not settled.** There is no licence file, and a public repository without one is all rights reserved by default. And `main` holds one commit while the work is on the branch.

## The downloads

**The request.** "public. and yeah just download whatever".

**What was fetched**, all on 2026-12-22 and all listed with hashes in `data/MANIFEST.md`:

- ten network files from the Secomb lab site, 108 KB in all, the largest 46 KB;
- four Secomb lab code repositories, as shallow clones, 8.6 MB in all, the largest 6.4 MB;
- the ImageCAS-X archive, 934,098,702 bytes, downloaded in 13 minutes 24 seconds, verified against the size and the md5 in the Zenodo record, then unpacked to 2.69 GB.

**What was not fetched.** The pretrained weights in the ImageCAS-X record, 1.6 GB, which the experiment does not need. OCTA-500, which needs an IEEE login and a password from the authors. Access-controlled clinical sets such as UK Biobank and NLST.

**One practical finding.** Zenodo timed out over IPv6 and answered at once over IPv4. The download script forces IPv4.

**What the archive's own change log said.** Version 2 fixed surfaces at bifurcations, extended centrelines to the ostium, and removed centreline loops in six named cases. So any loop found in these trees is suspect until checked.

**Details.** Every file, its size, its format and its terms is in `docs/DATA.md`.

## What the files showed

Reading the downloaded files corrected the survey and changed the plan.

1. **The 546- and 913-segment files hold no lengths.** The page says the files give topology, lengths and diameters. They give end nodes and diameters, and a list of boundary nodes. Lengths exist only for the 913-segment network, in the separate 1990 file.
2. **The 1990 file is the same network as the 913-segment file**, with the same end nodes and diameters for all 913 segments, and lengths.
3. **Both mesentery networks contain loops.** 262 independent loops in the 913 network and 159 in the 546. They are not trees, so flow directions cannot be read from radii by conservation alone.
4. **The brain page ships a flow per segment** for its 50-segment network, in a second file. The page does not say whether the flows are measured or computed. The geometry is from corrosion casts, so they are almost certainly computed. Each listed flow matches the flow of a tube of that diameter at the listed velocity to within 0.2%.
5. **The leaves include inlets.** Each network has boundary leaves, 65 and 36, and the files do not say which are inlets. The widest segment touching a boundary node is 65.0 µm in the 913 network and 58.8 µm in the 546.
6. **The two mesentery files have different rounding.** 0.5 µm in the 913 file, 0.01 µm in the 546. The same noise model cannot be used for both.
7. **Diameters are diameters.** Every threshold and every error in the notes refers to a diameter.
8. **Inside the Secomb code**: its flow solver is an iterative relaxation; its diameter rule reads shear stress, pressure and a conducted metabolic signal, so the signal depends on context; and one of its repositories estimates flows where boundary conditions are incomplete.

The survey was corrected for the first, second and fourth points, and the limits they imply were written into Notes 02 and Notes 03.

## The first look at the mesentery junctions

**What was done.** The assistant noticed that Murray's relation has the same form at a bifurcation and at a confluence, with the widest vessel as the trunk in both. So the junction test could run on a loopy network if the widest vessel were taken as the trunk. `scripts/secomb_junction_first_look.py` does that. At each junction with one widest vessel it solves for the exponent that makes the trunk's diameter to that power equal to the sum for the other two. It prints medians by trunk size and asserts only the junction counts. It says in its own output that it is a first look.

**What it showed.**

| Trunk size | 913 network | 546 network |
|---|---|---|
| 25 µm and over | 2.23, 66 junctions | 1.88, 72 junctions |
| 15 to 25 µm | 2.41, 168 junctions | 1.86, 58 junctions |
| 10 to 15 µm | 3.38, 178 junctions | 2.42, 107 junctions |
| under 10 µm | 2.99, 17 junctions | 3.53, 113 junctions |

The wider junctions gave an exponent near 2, below Murray's 3, and the centre moved with vessel size, toward 3 for the smallest. Of the 587 junctions of the 913 network, 158 have two tied widest vessels and no exponent; in the 546 network, 2 of 352.

**Then the spread was tested against rounding.** The owner asked how the data helped make the core theorems. The assistant's answer rested on one number: whether the spread from junction to junction is only rounding of the diameters. For trunks of 15 µm and over it reported a robust spread of 0.83 in the 913 network and 0.81 in the 546, against 0.13 and about 0 predicted from rounding. Those four figures were scratch. The reviewer reproduced the observed spread independently at 0.82 and 0.80, and simulated rounding of law-abiding junctions at about 0.11 on the 0.5 µm grid and about 0.002 on the 0.01 µm grid. The committed values, printed by `theory/check_junctions.py`, are 0.83 and 0.81. The rounding predictions are not reproduced by any committed script, and are not relied on. The committed test of the same thing is the calibrated residual of Proposition 11.

**How this look should be read now.** Its exponents drop every tied junction and weight all junctions alike. Notes 03 supersedes it as a reading of the data. It is kept because its counts are asserted and because it records what was seen first.

**The four statements the assistant proposed.** In the same answer: radii alone are enough, loops or not; the spread is real and can be proved; the exponent is the sum of how the sensed signal scales with radius and how much the set point drifts with size, which radii cannot separate; and the comparison is between distributions by vessel size, not between constants. All four are in Notes 03 as Propositions 9 to 12.

## The energy idea and the third review

**The owner's idea.** "i feel like there has to be some super elegant engineering solutions to work around this. like you need to be super clear on the inputs and what the outputs are and then how you're gonna translate them. theres probably some way engineering wise to just score it like energy wise maybe even i fyou dont have direction or you do idk. like for the flow solver"

**The assistant's proposal.** One energy, the power dissipated by the flow, with three uses. It was a design, not yet coded or checked.

| Want | Real network | NCA network | Translation |
|---|---|---|---|
| Shape score | three radii at each junction | widths of the grown conduits | the same score on both sides, no direction needed |
| Flows | minimise dissipation, with one stated assumption about the drains | simulated flows | the same energy |
| Predicted exponent | not applicable | two numbers from the environment's rules | $\alpha = (\gamma + \beta) / 2$ |

1. **A score that needs no directions.** At each junction take shares of diameter to a power. The law says one share is one half. The misfit is the squared distance of the largest share from one half, and the exponent is the value that minimises its mean over a network.
2. **Flows.** The real flow split minimises dissipation subject to conservation, and is reached by a local rule: each node sets its pressure to the conductance-weighted average of its neighbours.
3. **The law.** Minimising dissipation plus a material cost over radius gives an exponent of $(\gamma + \beta) / 2$. A 3D tube with volume cost gives 3, which is Murray.

The proposal stated what the energy does not remove: flows still need one assumption about the drains, or everything leaves by the cheapest one. It carried one caution: an exponent near 2 for wide vessels would need a cost scaling with a lower power than volume. A lead, not a result.

**The third review**, pasted by the owner, confirmed the state of the repository, that the spread is real, and that the 1990 file carries lengths for the whole 913 network. It then separated the proposal into three parts.

- **The direction-free score: good instinct, wrong equivalence.** Per junction the zero is the same as before; pooled over a network it is not. The reviewer's table, on trunks of 15 µm and over:

| Network | Median exponent per junction | Exponent minimising the mean squared residual | Exponent minimising the mean squared share misfit |
|---|---|---|---|
| 913, 0.5 µm grid | 2.38 | 1.82 | 2.00 |
| 546 | 1.86 | 1.34 | 1.51 |

  It proposed one network-level loss, evaluated at a fixed candidate exponent, which would keep the tied junctions and avoid solving junction by junction. It also said that "widest is the trunk" is standard practice in morphometry and should be a lemma, and that radii recover the local shape law on loops, not the terminal demands.
- **Pressure relaxation: sound, but not free of boundary conditions.** Verified on a small loopy network as a strictly convex problem. Running it on the 913 network needs lengths, which exist, and the inlet and outlet labels, which do not. Equal pressure at every other leaf is an extra assumption about unseen downstream resistance.
- **The exponent $(\gamma + \beta) / 2$: right algebra, overclaimed role, and a catch on an exponent near 2.** It predicts the optimum of the environment's cost, not what a trained NCA reaches. The better question is how far a trained NCA lies from that optimum, and whether the gap depends on its local growth signal. And with Poiseuille conductance, an exponent of 2 needs a cost exponent of 0; a surface cost gives 2.5 and volume 3.

It recommended keeping three things: a theorem linking the local signal to the radius law, a direction-free network loss with noise-calibrated rejection, and $(\gamma + \beta) / 2$ as the analytic optimum.

**The owner's instruction.** "this is what the agent said but dont just take it for granted, you gotta fight for it."

## The first contest: the plane

**What the assistant did.** It reproduced the reviewer's table before answering. On the way it ran two wrong scratch computations, both caught by inspecting their output: a coarse grid over an unnormalised residual, which gave a median of 0.05, and a noise-weighted column with an absolute error where a relative one belongs.

**Where the assistant conceded.**

- "The same test" was wrong. The two scores agree only per junction.
- The spread is real.
- The idea that an exponent near 2 could come from a slightly cheaper cost is dead. Any cost with a finite minimum gives an exponent above 2. A radius-independent cost has no minimum at all, so it is not a cheap cost; it is no optimum.
- $(\gamma + \beta) / 2$ is the optimum the environment rewards, not what training reaches.

**Where the assistant held.**

- "Removes boundary conditions" was never claimed. The proposal had said the opposite.
- Pooling residuals does not weight junctions by information automatically. The choice of normalisation decides which junctions dominate. The assistant's own weighted numbers, 2.71 for the 913 network and none for the 546, were scratch and were later withdrawn.
- Estimator disagreement alone is not evidence against a single exponent. Estimators disagree under pure noise too. The calibrated evidence is the rounding null, which both sides agreed on.
- Terminal demands do not need a flow solution. Proposition 5 needs the link, not a tree. The reviewer checked this with its own definition of the violation and reported a median of 0.146 on the 913 network and 0.186 on the 546. The committed definition gives 12.2% and 16.5%.
- The Fåhræus–Lindqvist effect pushes small vessels above 3 and does not bring wide vessels below it.

**What both had missed.** The exponent depends on the shape of the junction. For trunks of 15 µm and over, split by how much of its width the trunk keeps:

| Trunk keeps | 913 network | 546 network |
|---|---|---|
| 90 to 100% | 2.72, over 199 junctions of which 93 are ties and have no exponent | 2.10, over 74 junctions, one a tie |
| 75 to 90% | 2.38, 91 junctions | 1.54, 42 junctions |
| 55 to 75% | 1.61, 37 junctions | 1.14, 13 junctions |

A pooled number is a weighted average across these classes, so different weightings average them differently. The reviewer reproduced this table exactly.

**The resolution proposed.** Stop estimating a network exponent. Each junction is one point in a plane: the side branch's share of the trunk width against how much width the trunk keeps. Murray's law is one curve in that plane, its generalisations a family. A real network is a cloud, and so is a simulated one.

**A caution the assistant raised on itself.** The Secomb code's parameter file has a three-parameter entry labelled "bifurcation law". The assistant read it as a diameter law and suspected that the lab had already replaced Murray's law with a fitted one. That reading was wrong.

## The second contest: Notes 03

**The fourth review**, pasted by the owner, checked each disputed claim against the Secomb files and code.

Where it agreed: a cost exponent of 0 or less gives no interior minimum, so the whole family lies strictly above $\gamma / 2$; estimator spread alone is not evidence; link-implied demands work as a noisy environment, with the caveat that inlets must be assigned; the viscosity direction was the assistant's, and the reviewer's earlier guess was wrong; and on disk was the energy-style solution the owner had asked for, `FlowEstimateV1`.

Where it said the assistant was wrong:

- `bifpar` in the Secomb parameter file is the red-cell splitting law, not a diameter law.
- The departure from a single-exponent Murray's law in microvessels is published: Pries, Secomb, Gaehtgens and others, 1995 and 1998, and Secomb's review of 2011. It should not be sold as new.
- The inverse-noise numbers, 2.71 and "off the scale", did not reproduce. The reviewer's replacement, with weights evaluated at a fixed reference exponent of 2.5, gave 2.15 and 1.76, with 202 effective junctions of 234 and 115 of 130.
- The junction-shape table reproduces, but its trend is mostly a geometric identity: on any curve $x^{\alpha} + y^{\alpha} = 1$ the exponent is at most $\ln 2 / (-\ln y)$, and in the lowest band the observed median sits on that bound.

It proposed a clean construction of the plane, with trunk size kept visible by bands and with a two-sample distance between clouds, and a bridge theorem by implicit differentiation, grounded in the lab's own adaptation rule.

**The owner's instruction.** "ok this is what they said. stand on business as usual. try to prove what we were originally trying to prove and only buckle if you are genuinely uncapable".

**What the assistant verified, on disk and by recomputation.**

- `bifpar` is used in the lab's code to split red cells between daughters. Conceded. The assistant had misread the label.
- The README of `FlowEstimateV1` states non-commercial use with acknowledgement. Conceded. The manifest was corrected.
- The lab's adaptation rule grows the diameter in proportion to a shear term, a pressure term and a conducted term. Confirmed as described.
- The weighted numbers. The reviewer's figures imply almost uniform weights, which is what an error proportional to radius gives. The 913 file is rounded in absolute steps, so its narrow trunks are measured far worse than its wide ones. With that noise model the figures are 2.38 and 2.25, with 60 and 59 effective junctions. Held.
- The geometric identity. In the lowest band the exponent sits at 87% of the bound on the 913 network and 64% on the 546. In the other bands it sits at 12 to 57% of the bound. Split: conceded in part.
- The viscosity law. The reviewer ran the lab's own code: the effective conductance power is 5.19 at 6 µm and 3.98 at 50 µm, which would give exponents of 3.60 and 2.99. It pushes small vessels above 3 and leaves wide vessels near it.

**What was then written.** `theory/NOTES-03-junctions-and-growth-signals.md`, with proofs.

- **Proposition 9.** The junction law needs no directions and no tree. The widest segment is the trunk, there is no tie, and the curve equation holds. A tie rejects the law at that junction for every exponent.
- **Proposition 10.** The plane, and the bound: the exponent is at most $\ln 2 / (-\ln y)$, with equality exactly when the two narrower vessels are equal. Murray's curve cannot go below a trunk keeping 79.4% of its width.
- **Proposition 11.** How noise blurs the curve, with an explicit variance, and a calibrated rejection.
- **Proposition 12.** What a growth rule implies for the exponent, by implicit differentiation. A shear set point gives 3. The gradient of the work gives $(\gamma + \beta) / 2$. A set point drifting with size gives 3 plus the drift. With Poiseuille conductance every admissible cost gives an exponent above 2, and with a cost exponent of 0 or less there is no equilibrium.

**The check script, and its faults.** `theory/check_junctions.py` tests the four propositions on twenty random networks with loops, on random points of the plane, on growth rules, and on the two mesentery networks. Nineteen of its first twenty-four assertions passed. The failures, and the ones found after them, were all in the tests:

- the pressure relaxation was too loose for the tolerance set, because the residual was small in flow units while the conductances were about a million; the conductances are now normalised and the relaxation over-relaxed;
- the random networks were too small, so there were too few junctions;
- the tie test used the wrong pair of ratios, two equal ratios below one, which do have an exponent; a tie is a ratio of one;
- an energy rise of about $10^{-11}$ was lost in the rounding of a base energy near 40,000, so the change is now computed term by term;
- some random networks held a closed loop attached at a single node, which carries no flow;
- five junctions sat where the flows were a millionth of the largest, which double precision cannot resolve to one part in a billion, so the test is restricted to resolvable junctions;
- two junctions had a third segment with zero flow, a blind end, which the proposition excludes because it has no radius under the law;
- a sum of one and $5 \times 10^{-53}$ rounded to exactly one.

All twenty-six assertions held.

**On novelty.** Notes 03 says that the failure of Murray's law with a single exponent is published work by Pries, Secomb and co-workers, which the reviewers found and the assistant has not read. It is not claimed as new. What is offered is the reading without directions, the calibration, the plane as a benchmark shared by real and simulated networks, and the link from the growth signal to the law.

## What comes next, and the audit for mixed data

**The next step, proposed.** The owner asked what came next naturally. The assistant proposed the first growth simulation: grow a network from demand on the 2D grid with a designed local rule, before any training. It is the cheapest thing that produces a simulated cloud of junctions. It tests Proposition 12 at network scale, where every flow moves with every radius. It defines the environment the NCA will inherit. It needs no training framework. One design choice matters: the physics of the environment decides the exponent, and a plain 2D grid gives a different one from a tube.

| Environment | Conductance scales as | Cost scales as | Predicted exponent |
|---|---|---|---|
| Plain 2D grid, parallel cells | width | width | 1 |
| Tube-like vessels | radius to the fourth | radius squared | 3 |

After it would come the learned NCA in the same environment, which needs a training framework, and `FlowEstimateV1` when real directions are needed. The assistant noted that `FlowEstimateV1` is the "score it as an energy" answer the owner had asked for, and that its shear target builds Murray-like scaling into the flows it estimates, so it can label inlets and give directions but cannot test the junction law. Its program is non-commercial only, so the published method would be implemented here and cited. None of this was approved or started.

**The request.** "be very very careful to not mix up data. because its not really a model and testing theorems i dont think its gonna matter but make sure".

**What was checked.** Every committed script, to see which real files it reads and whether anything writes into `data/`. Every assumption behind a number in the notes.

**What it found.**

- **One real slip.** In the committed check script the rounding error had been entered as an error on the radius while the data are diameters. That made the calibrated residual four times too large. The notes said 780 and 6.7 million. The correct figures are 195 and 1.7 million. The conclusion, that the law is rejected far beyond rounding, is unchanged. The inverse-variance weights were not affected, because a uniform scale cancels in them.
- **Two assumptions taken on trust**, both since verified and made into assertions: that the 1990 file is the same network as the 913-segment file, and that each file is rounded on the grid its noise model assumes.
- **What was clean.** No script writes into `data/` except the manifest. Each real file is read by its own function with its own rounding step. Synthetic and real results come from separate functions and are labelled.

**What was done.** The slip was fixed, the notes corrected, the two assumptions asserted, and six rules written into `DATASETS.md` under "Keeping data apart". The assistant also saved them as a standing instruction for itself.

**What was proposed after the audit.** The plain-grid growth simulation, under those rules, starting with a proof: if flows stay at their dissipation minimum and conductances follow the gradient of dissipation plus cost, then at any interior equilibrium every segment carries the same flow-to-conductance relation, so Proposition 9's law should hold across a whole network with exponent $(\gamma + \beta) / 2$. That is the network version of Proposition 12. The statement, the hypotheses and the plan are in `docs/NEXT-PHASE.md`, with three scratch runs made while the plan was written. Those runs are not results and are described only there.

## Notes 04 and the growth simulation (2026-12-23 and 2026-12-24)

**The request.** The owner's word was "continue", three times. The first came at 03:19, just after the documentation the owner had asked for was finished and committed, and before anything of the planned phase existed. The assistant had ended its turn without a summary, and noted at the time that the word might mean only "finish your report". It took it as leave to carry out the plan of `docs/NEXT-PHASE.md`, and said so. The other two came while the work was under way, at 13:16 and at 17:10. Nothing in the plan was approved line by line, and the decisions the assistant took under that word are listed in the status section of the plan.

**Notes 04: Proposition 13.** The first act was the correction to the plan that is entry 22 of the ledger. The proof was then written. With prescribed flows, the rule is a gradient flow of dissipation plus cost. At every stationary point each segment is on one curve, with the exponent $(\gamma + \beta) / 2$. On a box the same holds at a minimum. The plain setting is convex. Two parallel segments make a saddle when $\beta < \gamma$, so the tube-like setting is not convex and its rest state is not unique.

**Proposition 14.** With fixed pressures the rule is not a gradient flow of dissipation plus cost. Written in the conductances it climbs dissipation minus cost, which is concave when the cost is convex. Proved, and checked on one tube with a series resistor against its closed form. Not simulated.

**The check of Notes 04.** `theory/check_network_growth.py` solves every linear system exactly. Its first descent, by steepest descent, stalled on a 3 by 4 lattice, and a segment at the floor made the elimination singular. Both were replaced: a segment at the floor is left out of the solve, and the descent takes damped steps. It was committed with 123 assertions. Later the same day, with the simulation built on it, it showed five faults in how it treated the floor, one hiding the next. They are listed in Notes 04. None touched a statement. The tube-like costs in its table fell by the material of the segments at the floor.

**The simulation.** `growth/`, in the order of the plan: the lattice, the solver, the rule, the measurement, the tag, the figure and the command line, each with its check. What the assistant decided on the way, and why:

- **Relaxation, not conjugate gradients.** The plan allowed conjugate gradients if relaxation was too slow. Over-relaxed relaxation from a warm start, with the segments at the floor out of the solve, was fast enough: the 12 by 12 lattice in the tube-like setting took 26 minutes in a scratch run of the day before and takes under a second now. Convergence is judged by whether any flow still changes, because the pressure level of a region cut off from the sources drifts for hundreds of thousands of sweeps without moving a flow.
- **A floor of $10^{-14}$ on the width.** At $10^{-7}$ a dying segment stopped shunting its neighbours when it left the solve, and the cost jumped by $7.8 \times 10^{-8}$, which the guard refused. The first trial had not shown it, because it kept the floor segments in the solve as leaks.
- **The damped step, not Euler's.** Euler's step ran to its limit of 20,000 steps on a 3 by 4 lattice, with the worst segment still at $10^{-5}$ from the curve. Each segment now moves by half the way to the width at which its own signal vanishes at its present flow. It is the same rule with a time step of its own for each segment, it has the same rest states, and it is exact in one step on a tree.
- **Stopping on the curve, not on the signal.** In the tube-like setting the signal falls with the width, so it is small on a thin segment that is far from the curve.
- **Five layouts.** The plan's remedy for too few junctions. Three drains, two corners, twelve drains, twelve drains with graded shares, because equal shares give ratios of small whole numbers and so a cloud with few points, and a 24 by 24 lattice with twenty-four drains. Diagonals on the two largest.
- **What counts as a junction.** A node without a source where exactly three segments are strictly inside the box. A node where four meet is counted apart, as fourfold: a tree on a lattice branches there, and it is not a junction in the sense of Notes 03. With the whole square lattice alive, the threefold nodes lie on the boundary of the lattice.

**What the first runs showed, and what was done about it.**

- **One cost in the plain setting, from every start.** Explained by Proposition 15, below.
- **A cycle on the lattice with diagonals.** In the plain setting the run never came to rest. Two segments at the floor hanging off the feed want to grow by the flux interpolated to them, at a drop of 1.49 against $\kappa = 1.25$. Revived, each is a dead end and carries nothing, so the next step sends it back. They went between the floor and a width of $1.1 \times 10^{-14}$ forever, at a cost the guard cannot see. A segment at the floor that wants to grow is now asked what it would carry if it were revived with every other such segment, and one that would carry nothing stays at the floor.
- **A revived segment given a flow of about $10^{-14}$.** The solver judges convergence by flows, and cannot see the pressure of a node whose links are all at the floor. The solver now peels tendrils from the graph: a node without a source that is a leaf carries nothing, whatever its conductance.
- **An interpolation that did not converge.** A tube-like run taken on from a nudged rest state failed after 200,000 sweeps. A dying segment of an island cut off from the sources made the interpolation of the dead nodes' pressures ill conditioned. A segment that carries no flow now shorts its ends there, as it would in the limit of a vanishing floor.
- **A division by zero in the measurement**, on the same lattice: the spread of $\kappa$ was taken relative to the least $\kappa$ over the live segments, which is zero when a live segment carries nothing. Taken relative to the predicted $\kappa$.

**Proposition 15, which the plan did not pose.** When the cost has the exponent of the conductance, the cost of a segment is at least $\kappa$ times its flow, and the total flow is at least each drain's share times its least count of segments from the feed. So in the plain setting, which is convex, the layout alone sets the cost at rest, and the start decides only which combination of shortest paths is reached. Proved, and checked: in the committed check of Notes 04 on three lattices from two starts, and in the simulation on every layout, to nine decimals. It is the classical least-cost flow with unit costs, and is not offered as new.

**The nudge test.** Under its risks, the plan asked the report to check that the cost does not fall when a path is nudged. Built for the tube-like setting, where the saddle is: twice from each rest state, by 0.05 up or down at random on every segment, with the rule taken on from there. The control is two parallel segments started equal: they rest at once on the curve, at a cost of 4.613968689, which the stopping rule cannot tell from a minimum, and nudged apart they fall to 3.662109375.

**The relaxation against an exact solve.** Because the solver now does three things that the naive problem does not, it was set against the naive problem: at a rest state of the plain setting with 229 dead segments, the same lattice was solved exactly by elimination with every segment live at its conductance, the floor ones included. Over the live segments the drops agree to $10^{-12}$, over the dead ones to the tolerance the interpolation was given, and the dead segments that want to grow are the same two by both.

**2026-12-24.** The owner wrote "continue. and continually document". Before writing into the notes that every run came from one commit, the assistant counted the tags and found four commits among them (entry 47). The tag was corrected and the runs were made once more, 84 of them. Reading what the nudges had come to, the assistant found that 11 of the 84 did not come back: they rested in another tree at a lower cost. The states they had left are trees, so Proposition 16, written that day, says they are local minima with narrow basins and not saddles. The assistant's first account of the barrier was wrong (entry 46).

**What was found.** In `theory/NOTES-04-network-growth.md`, under "The simulation". In one line: in all 84 runs every segment inside the box came to rest on the curve of the setting's own exponent, and the junction law held at every one of the 1,564 junctions. In the plain setting the layout alone set the cost, and it was the same from every start. In the tube-like setting every rest state is a tree, and which tree, and what cost, depends on the start: six starts gave six trees with six costs on every layout but the two with fewest junctions.

**Not done at the end of that day.** The fixed-pressure setting, commit 25 of the plan. The cell form of the state. Any training.

## The ledger of mistakes

Every mistake the assistant made that it knows of, in order, with where it was caught.

1. **Called NCAlive the successor to the neuromodulation paper** and asked about forking its codebase. Caught by the owner on 2026-12-20.
2. **Proposed a simulated transport experiment without checking what real data existed.** Caught by the owner on 2026-12-21, and led to the dataset survey.
3. **Notes 01, first draft.** Proposition 3 overstated, the lemma's time index off by one, Proposition 1's consequence too broad, Proposition 4 broader than its proof, an unproved oscillation claim, and a script that could pass while a check failed. Caught by the first review.
4. **The Notes 02 check script, first run.** Three logic bugs and a formatting error. Caught by running it.
5. **Notes 02.** The slope in a plain reading wrong; one mistyped word; a tolerance stated as 3% that is 3.2%. Caught by the second review and by re-running.
6. **A scratch junction script** solved for the exponent with an inverted bisection and returned the search bound for every junction. Caught by reading the output. Not written anywhere.
7. **The same kind of script, rerun,** searched a coarse grid over an unnormalised residual and returned 0.05 as a median. Caught the same way. Not written anywhere.
8. **A scratch weighting** passed an absolute error to a formula for a relative one and produced a false "rounding explains everything". Caught by recomputing with the right variance.
9. **"The same test".** True per junction only. Caught by the third review and reproduced.
10. **A lead that an exponent near 2 would need a cheaper cost.** Dead: no admissible cost gives 2. Caught by the third review.
11. **"A prediction for the NCA before training"** for $(\gamma + \beta) / 2$. It is the rewarded optimum. Caught by the third review.
12. **The junction-shape table read as physiology.** Its lowest band sits on a bound built into the coordinate. Caught by the fourth review, in part; the other bands do not.
13. **The scratch numbers 2.71 and "off the scale".** From estimators with no justification. Withdrawn after the fourth review, and the reviewer's replacement shown to rest on a noise model that does not fit the file.
14. **`bifpar` read as a diameter law.** It is the red-cell splitting law. Caught by the fourth review and verified on disk.
15. **"External review"** in the status lines, which could be read as peer review. Changed by the assistant itself.
16. **"Each visible terminal is a sink"** in Notes 02. The leaves include inlets. Caught by the fourth review.
17. **The licence term of `FlowEstimateV1`** missing from the manifest. Caught by the fourth review.
18. **The Notes 03 check script, on its way to passing.** The eight faults listed in the second contest. All caught by running the script and inspecting the failures. None touched a proposition.
19. **A radius error applied to diameters in the committed check script**, and the phrase "about 300 times the rounding noise" in conversation. The calibrated residual was four times too large. Caught by the audit, after the owner's caution.
20. **In the first draft of this record**, figures were written from memory before being checked against the transcript and recomputed. They reproduced, but only a scratch script produced the per-junction spread and the band counts, so those were added to the committed check script first. One figure was wrong: the median violation of conservation is 12 to 17%, not 12 to 18%.
21. **A factor of two inconsistent in the proof of Proposition 12.** The statement defines the work with a half, and two intermediate expressions in the proof were computed without it. The exponent is a ratio and was never affected, and the script's checks are numerical. Found by the assistant on 2026-12-22, while deriving the network version, and corrected.
22. **The first version of the plan claimed too much.** `docs/NEXT-PHASE.md` said that dissipation plus cost is convex in the conductances for every setting. That fails for the tube-like setting, where the cost is a square root of the conductance, and two parallel segments make a saddle. Found by the assistant on 2026-12-23, while writing the proof for Notes 04, and corrected the same day. The curve at every stationary point was never in doubt; what changed is the claim of uniqueness.

One process note: a background download was started without silencing its progress meter, and its log ran to hundreds of lines. Later background commands are silent.

The rest were made on 2026-12-23, while Notes 04 and the growth simulation were built. Each was checked on the evening of that day against the transcript or the git history, except where it says otherwise.

23. **The lattice was committed with a check that failed.** The commit `a7c446a` expected 41 segments on a 3 by 4 lattice with diagonals. There are 29. Caught by running the check after the commit, against the rule that a commit is made only with its check passing. Corrected seconds later, in `8f9a3c5`.
24. **The first trial of the rule ran for ten minutes and was stopped by the clock.** Its output was buffered, so nothing showed. The cause was in the solver. It fixed the pressure level by pinning the first free node, the top-left corner, whose segments died at step 10. From then on the live network held its level only through segments of conductance $10^{-7}$, and every sweep moved it. Caught by running unbuffered and printing the sweeps a step. The solver was rebuilt.
25. **A draft of the rebuilt solver did not run.** Names used before they were defined, and the parts numbered one too many. Caught by running it.
26. **The floor was too high.** At $10^{-7}$ a dying segment stopped shunting its neighbours when it left the solve. The cost jumped by $7.8 \times 10^{-8}$, and the guard refused every step. The first trial had hidden it by keeping the floor segments in the solve as leaks: what had looked like convergence was leakage. Caught by a probe that printed the trial cost at several step sizes: higher by the same $7.8 \times 10^{-8}$ whatever the step, which is a discrete effect and not a step too large. The floor became $10^{-14}$ on the width, where the jump is $8 \times 10^{-15}$.
27. **The pressure levels of live parts cut off from every source went stale.** A floor segment next to such a part looked as if it would carry a large drop, and wanted to grow. Grown, it was a dead end. Caught while tracing the refusals of the guard. The pressures of the nodes outside the solved parts are now interpolated to them.
28. **Euler's step crept.** With the floor right, a 3 by 4 lattice in the plain setting ran to its limit of 20,000 steps, with the worst segment between $9 \times 10^{-6}$ and $2 \times 10^{-5}$ from the curve. The drop of a bridging segment is fixed by the rest of the network, so the cost is flat in its width. Caught by reading the trace. Replaced by the damped step toward the width a segment wants.
29. **A shell loop passed a variable unquoted**, which this shell does not split into words. Six probe runs failed at once. Caught by reading the log.
30. **Five faults in the committed check of Notes 04**, one hiding the next. Found when the simulation was built on the check and disagreed with it. They are listed in Notes 04. None touched a statement.
31. **Twelve faults in the check of the simulation on its way to passing:** a list of dead segments that did not match the lattice; a line about held pressures that tested nothing; a count of sweeps required where the plain setting kills no segment; a harmonic test that needed a tighter interpolation; a demand that the cost never rise at all, which round-off breaks; a curve drawn too coarsely at its ends; a figure without a legend; a test trace that fell where it was meant to rise; a test of the command line pointed at a folder that did not exist; a table assertion that could not fail; a sum of shares compared with zero without taking one away; and a count that could not fail, read from a run after a loop had replaced it. One more is in the assistant's own summary of that hour, a comparison with a run after a loop, and was not found again in the transcript. All the others were. All were caught by running the check and reading the failures.
32. **Three scratch scripts did not run**: a conditional written over another, a name never defined, and a method called by its old name after a rename. Caught by the interpreter. None was committed.
33. **An edit meant to append the layouts deleted three methods of `lattice.py`.** Caught by the diff before committing, and restored.
34. **First versions of three modules did not run.** The command line defined no arguments. The tag writer bound a conditional to half of a pair of positions. The table compared a tuple without its brackets. Caught by running them.
35. **A timing that did not reproduce.** The corrected check of Notes 04 was timed at 817 seconds. Run again at once, it took 1.65. The load average of the machine was 8. No fault was found, and the number is not used.
36. **"About a second" was written into Notes 04 before the check had been timed.** Corrected to "about two seconds" when it had.
37. **The count of assertions was misstated in conversation**, as 108 where the check printed 106, and the readme was left at 102 in between. Caught by counting the lines the check prints.
38. **A division by zero in the measurement.** The spread of $\kappa$ was taken relative to the least $\kappa$ over the live segments, which is zero once a live segment can carry nothing. Found by the first runs on the lattice with diagonals. Now taken relative to the predicted $\kappa$.
39. **A cycle on the lattice with diagonals.** Two segments at the floor hanging off the feed wanted to grow by their interpolated flux, and carried nothing once grown. The run went between two states forever, at a cost the guard cannot see. Found because the plain setting, which is convex, failed to settle. A segment at the floor that wants to grow is now asked what it would carry.
40. **A revived segment was given a flow of about $10^{-14}$.** The solver judges convergence by flows and cannot see the pressure of a node whose links are all at the floor. Found by a test built to show the fix for entry 39, which failed for this reason instead. The solver now peels tendrils from the graph.
41. **The constructor of a run reset the count of dead ends** after its first solve had set it. Caught by a test that expected one and found zero.
42. **Two commits were made that could not pass the check on their own.** A fix to the measurement was left out of the commit that needed it, and then put into the commit before the one that needed it. Caught by running the check on each commit in a clean checkout, before anything was pushed. The commits were rebuilt as three, each of which passes alone.
43. **An interpolation that did not converge.** A tube-like run taken on from a nudged rest state failed after 200,000 sweeps, because a dying segment of an island cut off from the sources made the interpolation ill conditioned. Found by trying the nudge before building it. A segment that carries no flow now shorts its ends there.
44. **Two tests were wrong on first writing, and a comparison twice.** One test read the solver's pressures after a trial revival had moved them. One asked for $10^{-9}$ where the interpolation's tolerance is $10^{-9}$ times the pressure scale. The comparison with an exact solve was first made on pressures left by a trial revival, and then with the feed's row of the linear system left holding the inflow. In each case the solver was right and the test was not. Caught by printing the numbers.
45. **A new test in the check of Notes 04 drew from the check's own random stream.** That changed the later starts, and one row of the table in Notes 04 with them: 47 live segments and 22 junctions where the table says 48 and 20. Caught by reading the printed rows against the table. The test now draws from its own stream, and the table is as it was.
46. **A first account of the barrier before a revived segment was wrong.** Reasoning about the nudge results before they were understood, the assistant took the pressure drop over a dead chord to stay at its value at rest while the chord grew, and expected a chord on a two-segment path to pay beyond a width of 0.57. The numbers showed that it never pays: as it grows it shorts the path, and the drop collapses. Corrected by those numbers before anything was written. The proposition that was written uses only a bound that does not depend on the drop holding still. One sentence of its plain reading, on how wide the barrier is for most floor segments, was written without a measurement and removed in the next commit.
47. **The tag of a run named the wrong commit.** It took the head of the repository, which moved while notes were committed during a regeneration, so that 84 runs made by one code carried four different commits between them. Found by counting the tags before writing that all the runs came from one commit. The tag now names the last commit that changed the package, and the runs were made again.

## The ledger of claims

**Standing, with a proof and a passing check.**

- Propositions 1 to 4 of Notes 01, within their stated scope.
- Propositions 5 to 8 of Notes 02, on trees.
- Propositions 9 to 12 of Notes 03, on any network and on single segments.
- Propositions 13 and 14 of Notes 04: the first under prescribed flows, the second under fixed pressures.
- Proposition 15 of Notes 04: its bound in any setting whose cost has the exponent of its conductance, and the cost at rest in the plain setting.
- Proposition 16 of Notes 04, in a setting whose cost is of lower degree than its conductance.

**Standing, with a measured limit.**

- Proposition 5 on real networks with loops: an approximate recovery, with a median violation of conservation of 12.2% on the 913 network and 16.5% on the 546.
- Proposition 15 in the simulation: over 42 plain runs, the costs at rest are above $\kappa L$ by $7.5 \times 10^{-12}$ at most.

**Standing, by simulation on tagged runs.**

- That a whole network grown from demand by the designed rule lands on one curve, with the exponent the setting predicts. 84 runs in the two settings: every segment inside the box on the curve, and the junction law at every one of the 1,564 junctions. For that rule, on lattices of at most 24 by 24, with a width on each segment and the flows solved over the whole lattice at every step. Nothing here is said about a trained NCA or about the cell form.
- That in the tube-like setting every rest state on those lattices is a tree: 42 runs, and no cycle among the live segments in any of them. That the cost there depends on the start. And that six of those 42 rest states are left by a nudge of 0.05 for a tree at a lower cost, which by Proposition 16 makes them local minima with narrow basins.

**Rejected.**

- That the mesentery networks follow Murray's law with one exponent. Published already by others, and confirmed here.
- That an exponent near 2 for wide vessels is a number that needs explaining. It is a weighted average over junction classes.
- That a network has an exponent to estimate at all.

**Withdrawn.** The scratch numbers listed in the ledger of mistakes.

**Open.**

- What exponent a trained NCA shows, and whether its gap from the rewarded optimum depends on the local signal it is given.
- The designed rule with the width on a cell, and with a fixed number of local relaxation steps in place of the solve.
- The designed rule under fixed pressures, on more than one tube.
- Whether every local minimum in the tube-like setting is a tree. The runs found trees only, and Proposition 16 is the other half of that statement.
- What the viscosity law does to the exponent of small vessels. A lead, with the reviewer's figures behind it.
- The directions and inlet labels of the mesentery networks.

## The provenance of this record

- **The conversation.** Read back from the session log on 2026-12-22: 242 messages, of which 21 are the owner's and the rest the assistant's. Seven of the owner's messages contain a pasted text from another model. Read again on 2026-12-23, when it ran to more than eight hundred messages. The owner's messages of that day were three, each the word "continue". On 2026-12-24 the owner wrote "continue. and continually document".
- **The git history.** The commit list of every file was read, to establish what was committed, in how many steps, and in which order. The history held 208 commits before the one that added this sentence.
- **The scripts.** All six were re-run on 2026-12-24 under Python 3.12 and every assertion held: `check_propositions.py` 12, `check_identification.py` 19, `check_junctions.py` 26, `check_network_growth.py` 141, `check_growth.py` 137, `inspect_secomb.py` 12.
- **The runs.** 84 tagged runs under `results/growth/`, made on 2026-12-24 by the growth package at its commit `2d61020`, with nothing uncommitted. They are not in git. Every number taken from them was read from their summaries by `python3 -m growth.table`.
- **Figures quoted from reviews** are the reviewer's, as pasted, and are labelled as the reviewer's where they appear. The ones the record relies on were recomputed with the committed functions and are printed by `theory/check_junctions.py`.
- **Figures not relied on**, because no committed script reproduces them: the rounding predictions of 0.13 and about 0; the reviewer's simulation at about 0.11 and about 0.002; the reviewer's fixed-weight exponents 2.15 and 1.76; the assistant's 2.71; the reviewer's conservation violations of 0.146 and 0.186 under its own definition; the first-pass count of 651 propagation steps, which the rewritten script reports as 336 and 315 on its two grids; and the viscosity table, which is the reviewer's run of the lab's code. The numbers in the ledger of mistakes tell how a fault was found and are not results: the ten minutes of the first trial, the jump of $7.8 \times 10^{-8}$, the 817 seconds.
- **What the record does not contain.** How the owner wrote the PRD, which was done in another tool. The reasoning behind the four reviews, which is the reviewer's; only their conclusions are given.

## Decisions waiting for the owner

1. Whether to merge `notes/theory-and-datasets` into `main`.
2. Which licence to add. None is in place, and the repository is public.
3. Which setting to carry into the NCA's environment, now that both are simulated. In the plain setting the rest states form a continuum, any flow of least total flow, at one cost that the layout sets. In the tube-like setting they are trees with narrow basins, and which tree is reached depends on the start.
4. Whether to go on to the fixed-pressure setting, which is proved and checked and not simulated.
5. Which anchor the PRD should take, brain or body. The work so far has followed the owner's first message, not the PRD's task suite.

## Open technical questions

1. Does the gradient rule put a whole network on one curve, when every flow moves with every radius? Answered for the designed rule: proved in Notes 04, Proposition 13, and seen in 84 tagged runs. Open for a trained NCA and for the width on a cell.
2. How far apart are two clouds of junctions, and what counts as far? No distance is defined. The fourth review proposed a Wasserstein or kernel distance by band of trunk size, with law-abiding clouds under rounding as the null.
3. Which leaves of the mesentery networks are inlets? Not in the files. The fourth review identified the 913 network as network A of the 1990 paper by Pries, Secomb, Gaehtgens and Gross, which is where the boundary pressures come from. The lab's flow estimation can supply directions at the price of two target values.
4. What exponent would a trained NCA show, and does the gap from the rewarded optimum depend on the local signal it is given?
5. Does a rule with context-dependent signal, as in the Secomb code, put one network on more than one curve?
6. What does the ImageCAS-X archive give in the plane, for 800 coronary trees, once its centrelines are read?
7. Does a flow solver in the environment break Proposition 1? Notes 01 already say that a global solver does, and that a fixed number of local relaxation steps per NCA step keeps the bound at a larger radius. The simulation in `growth/` solves the pressure over the whole lattice at each step, which is right for a designed rule and has to be revisited for the learned NCA.
8. Does Proposition 13 hold as stated in `docs/NEXT-PHASE.md`? Answered: the proof is in Notes 04, with the statement in the widths and uniqueness limited to the plain setting. As the scratch runs suggested, the cost coefficient and the pressure solver needed care; so did the floor and the step.
9. Which of the flows of least total flow does the plain setting come to, and does anything select among them beyond the start? Notes 04, open target 3.
10. How wide is the basin of a tree at rest in the tube-like setting, and does a wider basin go with a lower cost? Notes 04, open target 8.
11. Does the designed rule give the same curve under fixed pressures, on a lattice? Proposition 14 says it does at every stationary point. Not simulated.
