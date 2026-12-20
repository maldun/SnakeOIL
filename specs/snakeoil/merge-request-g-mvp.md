## SnakeOIL: first compiler, an OMG example, six further examples and the Snake model translate (v0.1.0 proposed)

**Draft, not ready to merge.** Updated 2026-12-21 by the agent (the stage run below was made at `9de6caf` after A-45 to A-48; earlier runs at `e945edb`, and by the verifier of report 4 at `c71080b`). The gates in "Before this can merge" are open.

**Goal:** G-MVP (iteration; supervised)   **Branch:** goal/mvp → main
**Accepted by:** – (supervised; the person who merges)
**TLS:** specs/snakeoil/top-level-spec.md   **HLS:** specs/snakeoil/high-level-spec.md
**Goal records:** specs/snakeoil/goals/G-MVP*/goal.md
**Plan:** specs/snakeoil/plan.md
**Verification report:** `verification-report-g-mvp-4.md` (fresh session, 2026-12-20, tree `c71080b`, signed by maldun): **verified with accepted deviations**, on two conditions that are maldun's: B-1 and B-2 are closed. 0 Blocker, 0 High, 9 Medium (supply chain, evidence, records), 11 Low, 4 Info. Earlier: `verification-report-g-mvp-3.md` (Not verified, `856526a`, 2026-12-13); its findings were fixed and verified in `verification-report-a24-a25.md` to `verification-report-a36.md`.
**Implementation log:** specs/snakeoil/implementation-log.md

### What changes
- Reference check (`snakeoil.refcheck`, `./dev`): the pinned OMG pilot (release 2026-09.1) in podman or docker; check a file, fetch the OMG examples into `third_party/` (never committed), corpus run.
- Language and translator (`python -m snakeoil translate`): standard `ast` only, models are never executed; SysML v2 text in UTF-8, in the order of the model file; problems with file, line, column and name.
- Forms: parts, attributes, ports, unit types; requirements with prose and a constraint subset; attribute and port definitions, interfaces; actions, flows and performs; state machines; specialization, multiplicity, subsetting, redefinition; imports, aliases, comments, visibility; requirement derivation.
- Constructs that the model has no place for are errors, not silent losses (list in `CHANGELOG.md`); names that hide an element used in a body are an error in every body (A-34 to A-36, with a table of the pilot library generated from the pinned pilot).
- `tools/model_compare.py`: do two SysML files mean the same, resolved by the pilot.
- Architecture as a model: `specs/snakeoil/architecture.sysml` (part tree = node tree, ports and connections per interface), `decomposition.yaml` with the code map, the shared code in `src/snakeoil/support/`; the parents N-2 and N-3 wire their children, so the node borders of the code are closed (`node_boundary_check`: 0 errors; step `node-borders` in `stages.yaml`).
- Examples in `examples/` (original). Deviations from the OMG forms: `docs/deviations.md`.
- Size against `main` (`git diff --shortstat main..goal/mvp`, 2026-12-21): 659 files changed, 94,463 lines added, 1,976 removed.

### Requirements implemented
Slices 1 to 9 (T-01 to T-51) and the amendments A-01 to A-42. Per feature and task: `prototype/status.md` (last updated at T-47); details: `implementation-log.md`. All 463 requirement blocks are Approved, and so are the test requirements (batch approval 2026-12-20, `22ce812`).

### Plan amendments
A-01 to A-42 (`implementation-log.md`); A-29 to A-42 are signed with their heading state set to `approved`. A-16 is a joint amendment of G-MVP.CORE and G-MVP.SNAKE. A-42 froze the 66 requirements that two subgoals share. The approval line before A-18 is still truncated (`Approved by: maldun, 2026-11-2`), and some changes of protected checks have no approval record (B-1 below).

### Frozen requirements (goal_check.py --parent-ref goal/mvp.core, 2026-12-20)
82 findings: 17 "frozen, but changed" and 65 "frozen, but not in the file at goal/mvp.core". The 17 are REQ-CHK-001 to 011, REQ-REF-001 to 004, REQ-SYN-005, REQ-SYN-009: compared today, every `Text` is unchanged; only `Frozen`, `Status`, `History` and `Whole-node` lines differ. The 65 are requirements added after the reference commit (`ff2ffc1`, 2026-11-19) and frozen by A-42; the reference is too old for them. Without `--parent-ref`, GL5 has no finding.

### Resolved feedback items
None recorded (no FB-xx).

### Checks (local runs in a clean clone at `e945edb`, 2026-12-20; no CI exists)
| Check | Result |
|---|---|
| All 11 steps of `stages.yaml` | pass (clone at `9de6caf`, 2026-12-20): unit 464, acceptance 718, integration 21 (1203 fast checks), large 51 + 13 + 18 + 6, `node-borders` 0 errors |
| `ruff`, `ruff format`, strict `mypy` | clean |
| `trace_check.py` | 0 errors, 36 warnings (missing `@pytest.mark.req` markers) |
| `model_sync.py` | no findings |
| `spec-form` | no findings |
| `goal_check.py` | 1 error (GL1: G-MVP and G-SNAKE are both open), 5 warnings (GL10, GL11 ×4); with `--parent-ref goal/mvp.core`: see above |
| `decomp_check.py --require-files` | 0 errors, 10 warnings |
| `node_boundary_check.py` | 0 errors, 0 warnings |
| `test_doc_check.py --tests-dir tests` | 0 errors, 15 warnings (A-43 installed, `e366ec9`) |

The clone of the stage run used the repository's `.venv` and `third_party/` (so that run counts as dirty for `merge_gate.py`). The verifier of report 4 used a venv from the lock file (`third_party/` copied) and ran the tools that were open: `gitleaks`, `pip-audit`, `bandit` and `semgrep` find nothing harmful; `pyright` 2 errors, `ty` 3 diagnostics, `complexipy` 15 functions above 12, `constants_check` 56 errors, `release_check` 3 errors (M-5, M-7 of the report). Not run: CI.

### Outcome criteria of G-MVP (agent's reading, for the acceptance)
| OC | Evidence | Open |
|---|---|---|
| OC-1 OMG examples translate | ports and corpus examples translate; the real pilot accepts them | (done) maldun reviewed the nine ports with the graph comparison: same structure, Flashlight with accepted deviations (A-49) |
| OC-2 ordinary editor and style check | strict mypy on the examples (slice 9 verification); deviation list | deviations still proposals as listed in `docs/deviations.md` (not re-checked on 2026-12-20); editor highlighting is a person's check |
| OC-3 formal and prose requirement | slice 3 checks | – |
| OC-4 Snake model | SMOKE-TRN-004 accepted by the pilot; the model is developed further in G-SNAKE | – |
| OC-5 errors with file, line, name | diagnostics and error checks of all slices; the findings of the reports A-24 to A-36 are fixed | low findings of older reports remain (`handover.md`) |
| OC-6 identical, fast, offline | same model written twice gives identical text (TC-WRT-002); UTF-8 in every locale | no run on two machines recorded |

### Before this can merge (all for maldun)
1. (done) B-1: A-46 records the changed protected checks (signed `4116c21`, 2026-12-20).
2. (done) B-2: maldun's review of the OMG ports (`manual-tests.md` table, A-49 signed 2026-12-20).
3. (done) The verification of the whole goal after A-42: `verification-report-g-mvp-4.md`, signed. Done since: M-3 (A-51), M-4 (A-50, except item d), M-8 (backup of `third_party/`), M-7 and M-9 in part (this note). Left for you: the rest of the Medium findings (M-1, M-2, M-5, M-6) and, for M-8, a copy of `third_party/` on another disk (the OMG ports exist only in untracked `third_party/`).
4. Goal acceptance (`Accepted by`) of G-MVP.CORE, G-MVP.SNAKE and G-MVP.CORPUS, and of G-MVP; GL1 ends with the merge.
5. (done) `test_doc_check`: A-43 is installed (`e366ec9`) and signed (`28ac5e3`); 0 errors.
6. Validation criteria: the goal files name VAL-001 (corpus) and VAL-002 (Snake) as exit criteria, but `test-spec.md` defines VAL-001 as the reference check and has no VAL-002 (not re-checked on 2026-12-20).
7. Prototype tests PRT-18 and PRT-19 into `prototype-tests.yaml`; open rows of `decisions-needed.md` (not re-checked).
8. Merge gate: `merge_gate.py` counts only CI runs. Either set up CI or record that local runs are accepted for this merge.
9. Push: 119 commits of `goal/mvp` are not on `origin/goal/mvp` (2026-12-21).

### Subgoal branches
`goal/mvp.core` is contained in `goal/mvp`: nothing to merge. `goal/mvp.snake` and `goal/mvp.corpus` do not exist; their work is on `goal/mvp`.

### Known issues / accepted deviations
See the known issues in `release-notes-v0.1.0.md`. Also open: lower findings of the slice reports and of the reports A-24 to A-36 (list in `handover.md`), the stale `deployment/current-state.md`.

### History
Not rewritten, and it should stay so: the `plan-baseline-*` tags point into it. 436 commits ahead of `main` (2026-12-21).

### Conflict resolutions after rebase
None: `main` has no commit that `goal/mvp` lacks (fast-forward).

### After the merge (a person)
Set `version` in `pyproject.toml` (now `0.0.0`) in a commit before the merge, then `git tag -a v0.1.0 -m "SnakeOIL 0.1.0: G-MVP"` on `main`. There is no `deploy/build.sh` and no CI to build an artifact from the tag; Phase 6 has to decide the form of the release.
