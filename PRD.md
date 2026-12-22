# NCAlive

## Persistent Neural Cellular Automata

**Status:** Master research and implementation specification, v0.1
**Primary project name:** NCAlive
**Formal description:** Persistent Neural Cellular Automata
**First implementation target:** A persistent 2D artificial organism with continuous online learning
**Long-term target:** A persistent, regionalized 3D computational organism

> NCAlive is an NCA that is never separately trained and then deployed. It simply lives, and living is how it learns.

More formally: NCAlive investigates neural cellular automata in which perception, activity, development, self-maintenance, and learning occur continuously within one lifetime. The organism's internal state is not reset between tasks, and there is no architectural distinction between a training mode and an inference mode.

---

## 0. Instructions for implementation agents

Read this entire document before writing code.

1. Implement milestones in order. Do not start with the 3D brain, distributed compute, human-brain geometry, or a global prompt interface.
2. Preserve the central invariant: **one canonical organism with one continuous lifetime**.
3. Do not replace online lifelong learning with ordinary episodic training and call it NCAlive.
4. Do not reset the canonical organism's hidden state at task boundaries. Environment episodes may end; the organism's lifetime continues.
5. Do not train toward a target image or target morphology in the initial experiments.
6. Use truncated online credit assignment. Never attempt to backpropagate through the organism's entire lifetime.
7. Diagnostic evaluations may use cloned snapshots with updates disabled. These clones are measuring instruments, not additional canonical lives.
8. Keep checkpoints for scientific analysis and fault recovery. Ordinary task transitions must not restore a checkpoint.
9. Prefer a small, correct, instrumented implementation over a large system whose behaviour cannot be explained.
10. Treat every numerical research target as provisional until baseline experiments justify it. Do not fabricate results or claim novelty in generated documentation.

---

## 1. Naming

### Recommended name

**NCAlive** communicates the intended conceptual shift: an NCA with a continuing life rather than a finite target-production run.

### Formal term

Use **Persistent Neural Cellular Automata** when describing the model class in technical writing.

### Rejected working name

**NCAuto** is less descriptive and could be mistaken for automation, automatic differentiation, or an NCA developer utility.

An exact-name web search did not surface an obvious NCA project already using NCAlive, but this was not an exhaustive trademark or literature search. Recheck before publication or public release.

---

## 2. The research thesis

### One-sentence thesis

**From NCAs that produce targets to NCAs that have lifetimes.**

### Core research question

Can a persistent neural cellular automaton maintain its organization, adapt through continuing experience, retain useful abilities, and become more efficient without a separate training phase?

### Stronger later research question

Can persistent structural plasticity convert slow, expensive problem-solving into fast, cheap skill on novel problem instances while preserving earlier abilities under a fixed resource budget?

### What would make this important

The framework should demonstrate a behaviour that conventional episodic, fixed-topology, or target-morphology NCAs cannot express cleanly. A larger grid, more channels, or a visually impressive organism is not by itself a research contribution.

Potential contributions, in order of priority:

1. A precise framework for persistent NCA lifetimes.
2. A minimal existence proof of online adaptation plus self-maintenance.
3. Evidence of retention and forward transfer across an ongoing curriculum.
4. Evidence of amortized computation: less computation per correct answer on held-out variants at comparable accuracy.
5. Evidence that development and repair can recover function after lesions, potentially with different anatomy.

---

## 3. Non-negotiable conceptual properties

### 3.1 Persistence

The canonical organism retains its cell state, learned parameters, connectivity if applicable, and developmental history across experiences.

### 3.2 Continuous learning

Activity can modify parameters or structure throughout the lifetime. There is no required transition from training to deployment.

Continuous activity does **not** require updating every parameter at every step. Fast activity, slow plasticity, and periodic consolidation are separate timescales.

### 3.3 Self-maintenance

The organism must remain coherent while changing. Unbounded growth, extinction, numerical divergence, and indiscriminate overwriting of old skills are failure modes.

### 3.4 Continuous environmental interaction

Perception, behaviour, feedback, and learning occur in one ongoing loop. The environment may change tasks without reinitializing the organism.

### 3.5 Bounded resources

Cell count, active-cell updates, connectivity, simulation steps, and eventually energy must be measurable and bounded. Merely freezing the outer shape is not a sufficient compute constraint.

---

## 4. Lifetime model

Maintain these conceptual objects explicitly:

- **Canonical organism:** the single persistent NCA instance whose lifetime is being studied.
- **Fast state:** current cell activations, hidden channels, alive masks, and any transient environmental state internal to the organism.
- **Slow state:** shared update parameters, output parameters, optional consolidation parameters, and later synaptic or structural parameters.
- **Environment:** an ongoing process that writes sensory input and interprets output. It may contain episodes, but it does not reset the organism between them.
- **Learner:** an online update mechanism that consumes recent experience and changes slow state while preserving fast-state continuity.
- **Diagnostics:** measurements performed online or on cloned snapshots. Diagnostics must not silently teach the canonical organism.
- **Lifetime clock:** a monotonically increasing step counter that survives task transitions and checkpoint restoration.

### Allowed initialization

A run may begin with:

- initialized shared parameters;
- a small cell seed;
- initialized optimizer state;
- an environment configuration.

This is birth or initialization, not a conventional pretraining phase.

### Allowed evaluation controls

A researcher may pause the canonical loop and clone a snapshot for controlled evaluation with plasticity disabled. This is a measurement intervention. Do not present it as the organism's normal operating mode.

---

## 5. Scope and milestone ladder

| Milestone | Deliverable                                          | Explicitly excluded         |
| --------- | ---------------------------------------------------- | --------------------------- |
| M0        | Reproducible persistent simulation skeleton          | Learning claims             |
| M1        | Viable 2D organism with self-maintenance             | Target morphology           |
| M2        | Online task learning and retention measurements      | Structural synapses         |
| M3        | Compute-aware behaviour and amortization experiments | Human-like cognition claims |
| M4        | Structural plasticity and lesion recovery            | Unbounded connectivity      |
| M5        | Regional signals and 3D organism                     | Brain-shaped decoration     |
| M6        | Regionalized 3D computational brain                  | Distributed training        |
| M7        | Optional distributed research platform               | Required for the core paper |

### Recommended research-paper sequence

- **Paper 1:** Persistent 2D NCAlive framework plus adaptation/self-maintenance existence proof.
- **Paper 2:** Compute amortization and continual structural learning.
- **Paper 3:** Development, regionalization, and lesion recovery in 3D.
- **Separate systems project:** Asynchronous distributed execution of a persistent organism.

Do not force all of these into one submission.

---

## 6. Initial implementation: persistent 2D NCAlive

### 6.1 Technology

Use:

- Python 3.12 or a compatible maintained Python version;
- PyTorch for tensor operations and automatic differentiation;
- CPU support for deterministic tests;
- automatic device selection among CUDA, Apple MPS, and CPU;
- YAML or dataclass-backed configuration;
- pytest for unit and integration tests;
- lightweight CSV/JSONL metrics plus optional plots.

Default to float32 for initial correctness and cross-device debugging. Add mixed precision only after numerical stability has been measured. All core tests must pass on CPU.

### 6.2 Grid and state

Initial defaults:

- 2D grid: 64 x 64;
- channels: 16 initially, configurable;
- channel 0: alpha/life signal;
- remaining channels: hidden, sensory, and output-related state;
- zero-padded fixed outer boundary;
- no wrapping by default;
- small central seed at initialization;
- fixed maximum grid size.

These are engineering defaults, not biological claims. Do not increase channels without a memory and stability rationale.

### 6.3 Shared local update rule

Each cell uses the same base update rule. A suitable initial architecture is:

1. Fixed local perception filters over a 3 x 3 neighbourhood.
2. Concatenation of the cell state and perceived neighbourhood features.
3. A small shared per-cell MLP implemented with 1 x 1 convolutions.
4. A residual state update.
5. Alive masking and stochastic per-cell updates.

Conceptually:

\[

p_i(t) = \operatorname{Perceive}(h_i(t), \mathcal N_i(t))

\]

\[

\Delta h*i(t) = F*\theta(p_i(t))

\]

\[

h_i(t+1) = h_i(t) + m_i(t)u_i(t)\Delta h_i(t)

\]

where:

- \(h_i\) is the cell state;
- \(\mathcal N_i\) is its local neighbourhood;
- \(m_i\) is the participation/alive mask;
- \(u_i\) is a configurable stochastic update mask;
- \(F\_\theta\) is shared across cells.

Exact alive thresholds and update probabilities must be configuration values and recorded with every experiment.

### 6.4 Sensory and output ports

Reserve fixed grid regions for environmental interaction:

- one or more input ports where the environment writes sensory patterns;
- one output port from which task outputs are read;
- optional resource or feedback channels.

Ports are an interface convention, not a target shape. The organism must not be rewarded for reproducing a visual target.

Use a small output head if required. Include its parameters in online learning and checkpointing.

### 6.5 No morphology loss

The initial objective must contain no pixel-wise, occupancy-wise, or brain-shape target.

Permitted losses include:

- task loss;
- viability or homeostasis loss;
- active-cell/resource cost;
- retention regularization;
- numerical safety penalties where necessary.

A homeostasis objective should favour a viable operating range, not maximize alpha everywhere. Pair survival pressure with resource cost to prevent trivial saturation.

---

## 7. Online learning specification

### 7.1 No full-lifetime backpropagation

Use truncated backpropagation through time or a clearly documented local alternative.

Initial TBPTT defaults:

- rollout window: 32 organism steps;
- optimizer update: once per rollout window;
- detach hidden state values at the truncation boundary;
- never reinitialize those hidden state values;
- Adam optimizer with conservative configurable learning rate;
- gradient norm clipping;
- NaN/Inf detection and run diagnostics.

Detaching the computational graph is not a state reset. This distinction must be explicit in code comments and tests.

### 7.2 Canonical update loop

The implementation should follow this conceptual loop:

```python
state = organism.birth(config)
environment = Environment(config)
learner = OnlineLearner(config)

while not experiment_finished():
    observation = environment.observe(state)
    state, activity = organism.step(state, observation)
    feedback = environment.feedback(state, activity)
    learner.record(state, activity, feedback)

    if learner.should_update():
        learner.update()

    metrics.record(state, activity, feedback)
    diagnostics.maybe_run(state)
    checkpoints.maybe_save(state, environment, learner, metrics)
```

There must be no hidden call equivalent to `state = organism.birth(...)` at an environment episode boundary.

### 7.3 Loss structure

Use a configurable objective of the form:

\[

L = L\_{\mathrm{task}}

- \lambda*h L*{\mathrm{homeostasis}}
- \lambda*a C*{\mathrm{active}}
- \lambda*r L*{\mathrm{retention}}
- \lambda*n L*{\mathrm{numerical}}.

\]

Not every term must be active in the first baseline. Record every active coefficient.

### 7.4 Retention mechanisms

Implement in this order:

1. `none`: online updates without a retention mechanism, as a baseline;
2. `ewc` or another parameter-space consolidation method;
3. replay only if its interaction with persistence is carefully defined.

Do not quietly reset or re-simulate the canonical organism from birth to perform replay. If replay uses auxiliary cloned rollouts, label them as such and exclude their cell state from the canonical lifetime.

### 7.5 Stability safeguards

Permitted safeguards:

- gradient clipping;
- conservative learning rates;
- optimizer and model checkpoints;
- run termination on non-finite values;
- stable diagnostic snapshots;
- optional parameter averaging for evaluation clones.

Do not automatically rewind the canonical organism whenever performance decreases. Failure and recovery are scientifically relevant events and must remain visible in the logs.

---

## 8. Initial environment and task suite

The tasks must support continual experience, procedural variation, memory measurements, and held-out evaluation. Environment episodes may change while the organism remains persistent.

### 8.1 Task A: delayed XOR

Purpose: test temporal integration and memory rather than static pattern production.

Protocol:

1. Present the first binary cue at the input port for a fixed number of steps.
2. Wait for a sampled delay.
3. Present the second binary cue.
4. Require the XOR result at the output port after a defined response delay.
5. Begin another environmental episode without resetting organism state.

Vary cue values and delays procedurally. Hold out delay ranges or cue-encoding variations for diagnostic evaluation.

### 8.2 Task B: continual cue-response associations

Purpose: expose forgetting and adaptation.

Protocol:

1. Define several sensory cues and discrete output actions.
2. Present cue-response associations in ongoing curriculum blocks.
3. Change or interleave associations according to a logged schedule.
4. Revisit earlier associations to measure retention and relearning.
5. Keep the organism's fast state intact across every block transition.

Use diagnostic snapshot clones to measure earlier tasks without allowing those measurements to become new canonical training experience.

### 8.3 Task C: spatial source localization

Purpose: provide a task naturally suited to spatial NCAs.

Protocol:

1. Inject a signal into one of several possible source locations.
2. Require the organism to report its direction or class at the output port.
3. Vary location, signal amplitude, and optional noise.
4. Hold out locations or amplitudes for generalization tests.

### 8.4 Curriculum requirements

- Use at least three random seeds per reported experimental condition.
- Log task identity, environmental episode number, and canonical lifetime step separately.
- Ensure task switches are visible in the data.
- Do not tune on held-out diagnostic variants.
- Compare against chance and simple non-NCA baselines before making strong claims.

---

## 9. Self-maintenance and lesions

### 9.1 Self-maintenance measurements

Track:

- alive-cell count and alive fraction;
- active updates per step;
- alpha distribution;
- spatial occupancy and fragmentation;
- extinction events;
- unbounded growth or saturation;
- state magnitude and non-finite values;
- parameter drift;
- task performance during structural changes.

A run is not successful merely because cells remain alive. It must maintain viable organization without trivially filling the grid or collapsing into an inert state.

### 9.2 Lesion protocol

Add only after stable online task behaviour exists.

1. Save an analysis checkpoint.
2. Select a lesion location and size without optimizing it for a desired result.
3. Remove cell state in a defined region or sever selected connections in later graph versions.
4. Continue the same lifetime without restoring the pre-lesion state.
5. Measure viability, task loss, structural response, and functional recovery.
6. Compare against controls with plasticity disabled.

Distinguish:

- **compensation:** activity or weights change without regrowing the original structure;
- **regeneration:** structure returns;
- **functional recovery:** task performance returns, regardless of whether anatomy matches the original.

Different repaired anatomy with recovered function is a particularly interesting result.

---

## 10. Metrics and experimental claims

### 10.1 Persistence

- uninterrupted canonical lifetime steps;
- number of organism resets, which must be zero during an experiment;
- checkpoint resumes, logged separately from resets;
- survival across task transitions.

### 10.2 Learning and retention

- online task loss and accuracy;
- time or experience required to reach a criterion;
- backward transfer;
- forward transfer;
- forgetting after curriculum switches;
- relearning speed;
- performance on held-out procedural variants.

### 10.3 Resource use

- active-cell updates per step;
- total simulation steps per response;
- alive-cell count;
- edge count when structural plasticity exists;
- peak memory and wall-clock time;
- eventually energy or wiring cost.

### 10.4 Amortized computation

This is a later milestone, not an M1 requirement.

The key measurement is:

> Compute per correct answer on held-out problem variants as a function of lifetime experience, at comparable accuracy.

A decreasing curve must be accompanied by retention measurements. Otherwise the system may merely be forgetting other tasks or caching a narrow benchmark.

### 10.5 Reporting standard

Every reported result should include:

- configuration and code version;
- random seeds;
- device and precision;
- lifetime duration;
- task schedule;
- baseline definitions;
- mean and variability across seeds;
- all relevant resource budgets;
- failed or unstable runs rather than only successful runs.

---

## 11. Baselines and ablations

Implement only those needed for the current milestone, but design configuration so they can share the same evaluation code.

### Essential comparisons

1. **Persistent NCA, no learning:** tests whether dynamics alone solve the task.
2. **Persistent NCA, online learning:** the core NCAlive condition.
3. **Episodic NCA with state resets:** tests the value of persistence.
4. **Persistent NCA without homeostasis:** tests self-maintenance pressure.
5. **Persistent NCA without retention protection:** exposes forgetting.
6. **Simple recurrent baseline:** tests whether an ordinary recurrent model already explains the result.

### Later comparisons

- fixed versus plastic connectivity;
- learned versus fixed compute allocation;
- shared rule versus regional modulation;
- 2D versus 3D substrate;
- lesion with and without plasticity;
- Lenia-inspired versus learned local dynamics.

Match parameter count and compute budgets where meaningful. If exact matching is impossible, report the discrepancy rather than hiding it.

---

## 12. Suggested repository structure

```text
ncalive/
  pyproject.toml
  README.md
  configs/
    default.yaml
    smoke.yaml
    delayed_xor.yaml
    continual_associations.yaml
  ncalive/
    __init__.py
    config.py
    organism.py
    perception.py
    environment.py
    tasks.py
    learner.py
    retention.py
    diagnostics.py
    metrics.py
    checkpoint.py
    devices.py
  scripts/
    run.py
    evaluate_snapshot.py
    plot_metrics.py
  tests/
    test_organism.py
    test_persistence.py
    test_learner.py
    test_environment.py
    test_checkpoint.py
    test_devices.py
```

Module responsibilities:

- `organism.py`: state initialization, forward updates, alive masking, and later lesions.
- `perception.py`: fixed filters and neighbourhood features.
- `environment.py`: ongoing environmental loop and port interfaces.
- `tasks.py`: procedural task generators and feedback.
- `learner.py`: rollout buffers, truncated online updates, and optimizer state.
- `retention.py`: configurable retention mechanisms.
- `diagnostics.py`: snapshot evaluation, lesions, and controlled probes.
- `metrics.py`: lifetime-aware logging and derived measurements.
- `checkpoint.py`: complete lifetime checkpointing.
- `devices.py`: explicit CUDA/MPS/CPU selection and capability reporting.

Avoid hidden global state. Pass configuration and random-number generators explicitly enough to reproduce experiments.

---

## 13. Checkpoint contents

A complete checkpoint must contain enough information to continue the same lifetime:

- organism fast state;
- shared update parameters and output-head parameters;
- optimizer state;
- retention-mechanism state;
- environment state and task schedule;
- lifetime step and environmental episode counters;
- random-number generator states where supported;
- configuration;
- metric history or a reference to it;
- code version identifier.

Add a smoke test demonstrating that saving and restoring does not reinitialize the organism or reset its lifetime clock.

---

## 14. Acceptance criteria by milestone

### M0: persistent simulation skeleton

Required:

- CPU unit tests pass;
- automatic device selection works and is logged;
- a short run executes without resetting state at environment episode boundaries;
- a persistence test detects accidental state reinitialization;
- checkpoint/resume preserves state and lifetime counters;
- a smoke run produces finite metrics and reproducible output under a fixed seed.

Suggested soak test: at least 10,000 steps with learning disabled, followed by longer runs once stable.

### M1: self-maintaining 2D organism

Required:

- a small seed persists without a morphology target;
- alive structure remains within a configured resource envelope;
- the system does not succeed by simply saturating every cell or becoming inert;
- growth, death, and activity metrics are available;
- behaviour is reported across multiple seeds;
- failure modes are documented.

Do not require a visually appealing organism before proceeding.

### M2: online adaptation and retention

Required:

- performance improves above chance on at least one procedural task through online updates;
- organism state persists across task boundaries;
- retention and forgetting are measured explicitly;
- at least the no-learning and episodic-reset comparisons are implemented;
- results include multiple seeds and full configurations.

A strong M2 result is adaptation plus self-maintenance plus measurable retention. Learning one task while forgetting everything else is a baseline result, not a success claim.

### M3: amortized computation

Required:

- an explicit computation budget;
- a fixed or learned halting policy;
- held-out procedural variants;
- compute-per-correct-answer curves over lifetime experience;
- comparable-accuracy analysis;
- retention measurements;
- non-amortizing and non-plastic controls.

### M4: structural plasticity and repair

Required:

- explicit connection-creation and deletion operations;
- bounded edge count and wiring cost;
- lesion and no-plasticity controls;
- separate reporting of anatomical regeneration and functional recovery.

### M5 and later

Research goals and acceptance criteria must be rewritten from the results of earlier milestones. Do not treat the long-term vision as permission to skip intermediate evidence.

---

## 15. Later mechanism: adaptive computation

The long-term system should be able to spend additional computation when expected improvement justifies the cost.

This is distinct from NCA alpha:

- alpha controls whether a cell participates;
- a cognitive halting policy controls whether the organism continues processing a problem.

Do not require perfect difficulty prediction. Learn a value-of-compute signal:

> Continue when another step's expected benefit exceeds its resource cost; otherwise stop.

Possible training signals:

- task improvement after another rollout chunk;
- calibrated uncertainty;
- correctness and compute cost;
- marginal validation improvement;
- an external judge for bootstrapping only, with its contribution reported separately.

Avoid training exclusively on the same problem and its near duplicates. Mastery claims require held-out variants, compositional transfer, and retention tests.

The intended long-term phenomenon is **amortized cognition**: repeated experience converts slow multi-step solutions into fast reusable behaviour without merely caching exact answers.

---

## 16. Later mechanism: structural plasticity

A mature organism may support four operations:

1. strengthen a connection;
2. weaken a connection;
3. create a connection;
4. remove a connection.

A pruning-only version is a valid intermediate experiment, but it cannot create a connection absent from the initial graph.

Keep separate:

- shared NCA rule parameters;
- organism-specific synaptic weights;
- organism-specific topology;
- fast neural activity;
- slow developmental changes.

Freezing learned rule parameters in an experiment does not mean stopping the rule from running. Always specify which quantities remain dynamic.

Long-range connectivity should not be introduced before local persistent learning works. When introduced, enforce explicit sparsity and communication costs.

---

## 17. Later mechanism: regionalization

Prefer a shared base rule with regional modulation over unrelated networks for every region:

\[

h*i' = F*\theta(h_i, \mathcal N_i, r_i, x_i),

\]

where \(r_i\) encodes regional or cell-type identity and \(x_i\) denotes sensory input.

Regional identity may arise from:

- location;
- developmental history;
- internal genomic signals;
- external environmental signals;
- learned specialization.

Start with shared parameters plus a region embedding. Add low-rank region-specific modulation only if experiments show that shared modulation is insufficient.

Different regions must still communicate through compatible shared channels or explicit interfaces.

---

## 18. Later milestone: 3D NCAlive

3D is justified by richer internal morphology, spatially separated regions, developmental constraints, and more interesting repair—not by visual spectacle alone.

Possible 3D progression:

1. Fixed 3D scaffold with persistent activity.
2. Homeostatic growth within bounded volume.
3. Regional signals and specialized dynamics.
4. Structural synaptic connectivity.
5. Lesion and regeneration experiments.
6. Optional Lenia-inspired continuous developmental dynamics.

3D Lenia can be a substrate, baseline, or source of developmental priors. It does not by itself provide task learning, memory consolidation, synaptic plasticity, or adaptive computation.

### Brain-shaped development

A later experiment may have two phases:

- **Developmental phase:** growth toward coarse regional organization or an outer bound.
- **Mature phase:** bounded continued activity and learning with persistent plasticity.

Call these developmental phases, not training epochs.

A human-brain-shaped voxel target is not an initial requirement. Outer geometry is scientifically useful only if it supports a functional hypothesis. Brain appearance alone is not evidence of cognition.

### Scale warning

Human-scale simulation is not an initial engineering target. For perspective, 86 billion cells with 64 channels at two bytes per value would require roughly 11 TB for one state tensor before other activations, connectivity, and training storage. Sparse activity helps only if the implementation actually skips inactive work.

Use thousands or millions of cells to establish principles. Scale only after a measurable benefit appears.

---

## 19. Long-term distributed vision

The distant vision is a globally accessible persistent organism whose learning is supported by volunteer heterogeneous compute.

This is a separate engineering research program. It introduces:

- stale asynchronous updates;
- inconsistent persistent state;
- worker failures and stragglers;
- heterogeneous CUDA, MPS, and CPU capabilities;
- validation of contributed work;
- malicious updates and data poisoning;
- checkpoint and version consensus;
- high communication costs for spatially coupled simulations.

### Plausible later architecture

- One canonical, versioned organism state.
- Workers receive a frozen snapshot and a task batch.
- Workers execute rollouts or calculate proposed updates.
- A coordinator validates contributions on held-out tasks.
- Accepted updates create a new version.
- Public interaction reads a stable snapshot.
- Learning proceeds asynchronously.

Do not allow arbitrary user prompts or worker gradients to modify the canonical organism immediately and without validation.

Do not begin distributed implementation until a single-machine organism demonstrates the core phenomenon.

---

## 20. Failure modes to guard against

- Calling an ordinary train/test loop persistent because the final hidden state is saved.
- Resetting hidden state at every environmental episode.
- Confusing graph detachment with state reset.
- Using a morphology target while claiming unsupervised development.
- Rewarding maximum alpha and producing a living but inert grid.
- Increasing channels to imitate biological complexity without a hypothesis.
- Reporting training variants instead of held-out procedural variants.
- Confusing answer caching with reusable skill acquisition.
- Ignoring catastrophic forgetting.
- Treating lesion damage itself as rewiring rather than a perturbation that may trigger adaptation.
- Comparing against weak or nonexistent baselines.
- Reporting only successful seeds.
- Scaling before diagnosing small-system failures.
- Claiming that the integrated framework is unprecedented without a systematic literature review.

---

## 21. Agent work breakdown

Use sequential implementation stages. Multiple agents should not independently rewrite the same core loop.

### Agent A: scaffold and persistence

Own:

- project configuration;
- device handling;
- base state containers;
- canonical lifetime loop;
- checkpoint format;
- persistence and resume tests.

Deliver M0 before other agents depend on the code.

### Agent B: organism and homeostasis

Own:

- local perception;
- shared update network;
- alive masking and stochastic updates;
- seed initialization;
- homeostasis and resource metrics;
- organism unit tests.

Deliver M1 experiments without adding task complexity.

### Agent C: environments and tasks

Own:

- input/output ports;
- ongoing task schedule;
- delayed XOR;
- continual associations;
- spatial localization;
- held-out variant generation.

Must not modify organism state directly except through documented sensory ports or explicit lesion diagnostics.

### Agent D: online learner

Own:

- TBPTT rollout handling;
- optimizer updates;
- graph detachment without state reset;
- retention baselines;
- gradient and numerical safety tests.

Coordinate with Agent A on checkpoint contents.

### Agent E: diagnostics and experiments

Own:

- snapshot evaluation;
- retention probes;
- lesion protocol when enabled;
- baseline execution;
- plots and experiment manifests.

Do not use diagnostic evaluations as hidden canonical training data.

### Agent F: research review

Before scaling, answer:

1. What exact behaviour has been demonstrated?
2. Which baseline fails to demonstrate it?
3. Is the organism genuinely persistent?
4. Is the result visible across seeds?
5. What is the simplest explanation?
6. Which mechanism should be added or removed next?

---

## 22. First implementation order

For the first coding agent, implement only the following:

1. Create the repository and configuration system.
2. Implement device selection and reproducibility utilities.
3. Implement the 2D organism and a small seed.
4. Implement the canonical persistent loop.
5. Add a trivial environment with repeated episodes to prove that organism state does not reset.
6. Implement checkpoint/resume.
7. Add lifetime, alive-fraction, and finite-value metrics.
8. Add CPU tests and a short smoke configuration.
9. Run a stability soak test with learning disabled.
10. Report results and stop for review before online learning.

The first agent should not implement 3D, distributed compute, adaptive pondering, or brain geometry.

---

## 23. Prior-art anchors for later literature review

These are starting points, not a complete bibliography:

- Cellular automata and continuous cellular automata.
- Lenia and 3D Lenia.
- Growing Neural Cellular Automata.
- Petri Dish Neural Cellular Automata, including continual backpropagation during simulation.
- Stovold's 2023 work on internal and external signals in NCA morphogenesis.
- BraiNCA and long-range or attention-based NCA connectivity.
- Continual learning and catastrophic forgetting.
- Adaptive Computation Time and PonderNet.
- Structural plasticity, neuroevolution, and developmental encodings.
- Asynchronous and federated distributed learning.

Before publication, distinguish clearly between:

- continual NCA training, which has prior art;
- persistent organism-level state and self-maintenance;
- structural synaptic plasticity;
- amortized computation;
- regional development;
- distributed execution.

Novelty should be claimed only for the precise combination or mechanism supported by the eventual literature review and experiments.

---

## 24. Definition of the core framework

NCAlive should remain reducible to this statement:

> A persistent artificial organism in which fast activity, slow learning, self-maintenance, and development unfold in the same continuous lifetime, with no required separation between training and inference.

The first proof should be equally concise:

> One 2D organism, running continuously, adapts through experience without losing its organization, while its history and retention are measured rather than assumed.

Everything beyond that is an extension. Protect this simplicity in both the implementation and the research narrative.
