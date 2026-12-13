## SnakeOIL: first compiler, an OMG example, six further examples and the Snake model translate (v0.1.0 proposed)

**Draft, not ready to merge.** Updated 2026-12-13 by the agent. The gates in "Before this can merge" are open.

**Goal:** G-MVP (iteration; supervised)   **Branch:** goal/mvp → main
**Accepted by:** – (supervised; the person who merges)
**TLS:** specs/snakeoil/top-level-spec.md   **HLS:** specs/snakeoil/high-level-spec.md
**Goal records:** specs/snakeoil/goals/G-MVP*/goal.md
**Plan:** specs/snakeoil/plan.md
**Verification report:** specs/snakeoil/verification-report-g-mvp-3.md (verdict proposed: **Not verified**; no verdict of a person yet). It verified `856526a`; the fixes made after it (below) are not verified by a second session. Earlier reports: `verification-report-*.md`.
**Implementation log:** specs/snakeoil/implementation-log.md

### What changes
- Reference check (`snakeoil.refcheck`, `./dev`): the pinned OMG pilot (release 2026-09.1) in podman or docker; check a file, fetch the OMG examples into `third_party/` (never committed), corpus run.
- Language and translator (`python -m snakeoil translate`): standard `ast` only, models are never executed; SysML v2 text in UTF-8; problems with file, line, column and name.
- Forms: parts, attributes, ports, unit types; requirements with prose and a constraint subset; attribute and port definitions, interfaces; actions, flows and performs; state machines; specialization, multiplicity, subsetting, redefinition; library imports, aliases, comments, documentation, visibility; requirement derivation.
- Constructs that the model has no place for are errors, not silent losses (list in `CHANGELOG.md`).
- Examples in `examples/` (original). Deviations from the OMG forms: `docs/deviations.md` (D-1 to D-16).
- Size against `main`: 474 files, about 76,000 lines added.

### Requirements implemented
Slices 1 to 9 (T-01 to T-51) and amendments up to A-27. Per feature and task: `prototype/status.md` (last updated at T-47); details: `implementation-log.md`.

### Plan amendments
A-01 to A-27 (implementation-log.md). A-16 is a joint amendment of G-MVP.CORE and G-MVP.SNAKE. The approval line before A-18 is truncated (`Approved by: maldun, 2026-11-2`). Some changes of protected checks have no approval record (B-1 below).

### Fixed after the last verification (test first, not verified by a second session)
| Finding | Commit |
|---|---|
| H-1: output in the encoding of the locale; an existing output file could be left empty | `3e63680` |
| H-2: no stage ran `tests/unit` (stages `unit`, `unit-pilot`, installed by maldun) | `2e311a5` |
| M-1: defaults of port method parameters and values of port members dropped silently | `06d3b25` |
| M-2: integers the pilot cannot read gave exit 0; `trigger=None` was an error | `0750c55` |

No requirement states the new behaviour of H-1, M-1 and M-2; proposed texts are in `implementation-log.md`.

### Frozen requirements (goal_check.py --parent-ref goal/mvp.core, 2026-12-13)
17 findings "frozen, but changed" (REQ-CHK-001 to 011, REQ-REF-001 to 004, REQ-SYN-005, REQ-SYN-009). Compared block by block: every `Text` is unchanged; only `Frozen`, `Status`, `History` and `Whole-node` lines differ.

### Resolved feedback items
None recorded (no FB-xx).

### Checks at 59748ce (local runs in a clean clone, 2026-12-13; no CI exists)
| Check | Result |
|---|---|
| All 10 steps of `stages.yaml` | pass: unit 334, acceptance 677, integration 21, large 18 + 13 + 18 + 1 |
| `trace_check.py` | 0 errors, 32 warnings |
| `model_sync.py` | 0 errors, 0 warnings |
| `goal_check.py` | **121 errors** (GL4 1, GL5 120); **138** with `--parent-ref goal/mvp.core` |
| `test_doc_check.py` | **10 errors** (tests without an `Example:` line) |
| `decomp_check.py --require-files` (run at `856526a`) | **15 errors** (rules newer than the project) |
| Code rules of the updated workflow (run at `856526a`) | **not met** (new rules; report finding M-5) |

The clone used the repository's `.venv` and `third_party/`. Not run here: a fresh virtual environment from the lock file, `gitleaks`, licence and bill of materials, CI.

### Outcome criteria of G-MVP (agent's reading, for the acceptance)
| OC | Evidence | Open |
|---|---|---|
| OC-1 OMG examples translate | ports and corpus examples translate; the real pilot accepts them | a SysML-literate reviewer confirms the same structure (B-2) |
| OC-2 ordinary editor and style check | strict mypy on the examples (slice 9 verification); deviation list | deviations still proposals (D-4, D-5, D-7 to D-9, D-13 to D-16); editor highlighting is a person's check |
| OC-3 formal and prose requirement | slice 3 checks | – |
| OC-4 Snake model | SMOKE-TRN-004 accepted by the pilot | – |
| OC-5 errors with file, line, name | diagnostics and error checks of all slices | the translator still accepts some wrong models (report, M-2 row) |
| OC-6 identical, fast, offline | same model written twice gives identical text (TC-WRT-002); UTF-8 in every locale | no run on two machines recorded |

### Before this can merge (all for maldun)
1. B-1: one retroactive approval record for the changed protected checks, or revert them.
2. B-2: a review of the OMG ports by a SysML-literate person.
3. A verdict on `verification-report-g-mvp-3.md`, and on the reports of A-24 to A-27. A second verification of the fixes above is advisable.
4. Requirement Status lines: 258 requirement blocks and 25 test requirements say `Draft`. Proposed requirement texts in `implementation-log.md` (H-1, M-1, M-2, A-26 parts 12 and 13).
5. goal_check: GL4 (agreement of G-MVP.CORPUS) and GL5; goal acceptance of CORE, SNAKE and CORPUS.
6. Validation criteria: the goal files name VAL-001 (corpus) and VAL-002 (Snake) as exit criteria, but `test-spec.md` defines VAL-001 as the reference check and has no VAL-002.
7. Prototype tests PRT-18 and PRT-19 into `prototype-tests.yaml`; open rows of `decisions-needed.md`.
8. Merge gate: `merge_gate.py` counts only CI runs. Either set up CI or record that local runs are accepted for this merge.

### Subgoal branches
`goal/mvp.core` is contained in `goal/mvp`: nothing to merge. `goal/mvp.snake` and `goal/mvp.corpus` do not exist; their work is on `goal/mvp`.

### Known issues / accepted deviations
See the known issues in `release-notes-v0.1.0.md`. Also open: lower findings of the slice reports (slice 1 F-5 to F-9, F-11; slice 2 F-7 to F-11; A-07 verification F-2 and F-5), and the low findings of `verification-report-g-mvp-3.md`. None is accepted by a person yet.

### History
Not rewritten, and it should stay so: the `plan-baseline-*` tags point into it, and commits are partly pushed. `origin/goal/mvp` is 49 commits behind the local branch.

### Conflict resolutions after rebase
None: `main` has no commit that `goal/mvp` lacks (fast-forward).

### After the merge (a person)
Set `version` in `pyproject.toml` (now `0.0.0`) in a commit before the merge, then `git tag -a v0.1.0 -m "SnakeOIL 0.1.0: G-MVP"` on `main`. There is no `deploy/build.sh` and no CI to build an artifact from the tag; Phase 6 has to decide the form of the release.
