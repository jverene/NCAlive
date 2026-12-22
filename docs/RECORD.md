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
