# Record of the work, 2026-12-20 to 2026-12-22

This is the record of how the repository came to be in its present state: every request, what was done in answer, what was found, what went wrong, and how each wrong thing was caught. It is written so that the theory notes do not have to carry the history, and so that nobody has to trust a conclusion without seeing what it went through.

## How to read this record

- **Owner** is the project owner, GitHub account `jverene`. **Assistant** is the model that wrote the notes, the scripts and this record. **Reviewer** is a second model, whose text the owner pastes into the conversation. There were four such pastes that reviewed the assistant's work; they are called the first to the fourth review. The owner also pasted proposals written by other models, which are named where they occur.
- The owner brings the questions, the constraints and the corrections, and leaves the formal mathematics to the assistant. The owner said so: "like idk how to do math so its mostly up to you and im learning as i go".
- **Sources.** The conversation, read back from the session log on 2026-12-22; the git history; and the scripts, all re-run on 2026-12-22. A figure is given here only if one of those three holds it.
- **Quotations from the owner are as typed**, spelling included. Where a passage contains a pasted review, that is said.
- **A scratch number** is one produced during the conversation by code that is not in the repository. Scratch numbers are labelled as such. None is relied on for a conclusion. The rule in `DATASETS.md`, "Keeping data apart", forbids typing one into a result.
- Every proposition mentioned is stated and proved in `theory/NOTES-01`, `NOTES-02` or `NOTES-03`, and indexed in `theory/README.md`. The provenance of every data number is in `docs/DATA.md`.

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
