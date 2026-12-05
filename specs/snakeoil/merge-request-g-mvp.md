## SnakeOIL: first compiler, an OMG example, six further examples and the Snake model translate (v0.1.0 proposed)

**Status: DRAFT, not ready to merge.** Prepared 2026-12-05 by the agent. The gates in "Before this can merge" are open.

**Goal:** G-MVP (iteration; supervised)   **Branch:** goal/mvp → main
**Accepted by:** – (supervised; the person who merges)
**TLS:** specs/snakeoil/top-level-spec.md   **HLS:** specs/snakeoil/high-level-spec.md
**Goal records:** specs/snakeoil/goals/G-MVP*/goal.md
**Plan:** specs/snakeoil/plan.md
**Verification reports:** verification-report-slice1.md to -slice9.md, -slice4-fixes.md, -amendments-a04-a06.md, -a07.md, -a20-a21.md. Their verdicts are proposals of AI reviewers; a signed verdict of a person is not recorded in them. There is no report on G-MVP as a whole.
**Implementation log:** specs/snakeoil/implementation-log.md

### What changes
- Reference check (`snakeoil.refcheck`, `./dev`): the pinned OMG pilot (release 2026-09.1) in podman or docker; check a file, fetch the OMG examples into `third_party/` (never committed), corpus run.
- Language and translator (`python -m snakeoil translate`): standard `ast` only, models are never executed; SysML v2 text; problems with file, line, column and name.
- Forms: parts, attributes, ports, unit types; requirements with prose and a constraint subset; attribute and port definitions, interfaces; actions, flows and performs; state machines; specialization, multiplicity, subsetting, redefinition; library imports, aliases, comments, documentation, visibility; requirement derivation.
- Examples in `examples/` (original). Deviations from the OMG forms: `docs/deviations.md` (D-1 to D-14).

### Requirements implemented
Slices 1 to 9 (T-01 to T-48). Per feature and task: `prototype/status.md`; details: `implementation-log.md`. The formal part row of FR-3 in `prototype/status.md` still says "not yet" and needs a look (the constraint subset is translated since slice 3).

### Plan amendments
A-01 to A-21 (implementation-log.md). A-16 is a joint amendment of G-MVP.CORE and G-MVP.SNAKE. The approval line before A-18 is truncated (`Approved by: maldun, 2026-11-2`).

### Frozen requirements (goal_check.py --parent-ref goal/mvp.core, 2026-12-05)
15 findings "frozen, but changed" (REQ-CHK-001 to 011, REQ-REF-001 to 004). Compared block by block: the only difference is the added line `- Frozen: G-MVP` (commit `aadc2c3`, scope change of 2026-11-19). Text and criteria are unchanged. The frozen syntax requirements REQ-SYN-001 to 011 show no change.

### Resolved feedback items
None recorded (no FB-xx).

### Checks at 379fc95 (local runs, 2026-12-05; no CI exists)
| Check | Result |
|---|---|
| Fast suite | 657 passed, 21 deselected |
| Fast suite in a clean worktree (no `third_party/`, repository `.venv`) | 657 passed, 21 deselected |
| Large checks (real pilot) | 21 passed |
| `run_stages.py` stage 1 (acceptance, lint, types) | pass |
| `run_stages.py` stage 3 (smoke, real pilot) | pass (18) |
| `run_stages.py` stage 0 (`ruff format --check`) | **fail**, 3 test files of slice 8 (formatting only; stage not required for merge) |
| `model_sync.py --check` | 0 errors, 0 warnings |
| `trace_check.py` | **30 errors**, 60 warnings: checks named in `Verified by` but not specified (TC-DGN, TC-REF-001 to 003 and 005, TC-REP, TC-STR-001 to 010, TC-SYN) and missing markers |
| `goal_check.py --parent-ref goal/mvp.core` | **128 errors**: GL4 (1), GL5 (127, of which the 15 above) |

Not run: a fresh virtual environment from the lock file, bandit, vulture, pip-audit, CI.

### Outcome criteria of G-MVP (agent's reading, for the acceptance)
| OC | Evidence | Open |
|---|---|---|
| OC-1 OMG examples translate | ports and corpus examples translate; the real pilot accepts them | a SysML-literate reviewer confirms the same structure |
| OC-2 ordinary editor and style check | strict mypy on examples (slice 9 verification); deviation list | D-4, D-5, D-7 to D-9, D-13, D-14 to be confirmed; editor highlighting is a person's check |
| OC-3 formal and prose requirement | slice 3 checks | – |
| OC-4 Snake model | SMOKE-TRN-004 accepted by the pilot | – |
| OC-5 errors with file, line, name | diagnostics and error checks of all slices | TC-DGN scenarios missing (trace_check) |
| OC-6 identical, fast, offline | same model written twice gives identical text (TC-WRT-002) | no run on two machines recorded; slice 2 F-10 (50,000 parts take 15 s) |

### Before this can merge (all for maldun)
1. Prototype tests PRT-18 and PRT-19 into `prototype-tests.yaml`.
2. Requirement Status lines: 256 of 410 requirement blocks say `Draft`. This includes blocks of slices 1 to 3 (for example all of N-4, N-5, N-6, N-2.2, N-3.2), not only slices 4 to 9.
3. `decisions-needed.md`: open rows of sections C, E (E10 to E12) and F.
4. goal_check: GL4 (agreement of G-MVP.CORPUS) and GL5 (freeze or take out of the CORE scope).
5. Validation criteria: the goal files name VAL-001 (corpus) and VAL-002 (Snake) as exit criteria, but `test-spec.md` defines VAL-001 as the reference check and has no VAL-002.
6. Goal acceptance of CORE, SNAKE and CORPUS, and a decision whether G-MVP gets its own verification run (`verify-phase`) before the merge. The workflow asks for one.
7. Merge gate: `merge_gate.py` counts only CI runs. Either set up CI or record that local runs are accepted for this merge.

### Subgoal branches
`goal/mvp.core` is contained in `goal/mvp`: nothing to merge. `goal/mvp.snake` and `goal/mvp.corpus` do not exist; their work is on `goal/mvp`.

### Known issues / accepted deviations
- Not covered: actions with bodies, `do`, accept triggers, composite and parallel states, formal checks.
- An alias is no type name (reported as an error). A plain function call at module level is only a warning. The type of a derivation declaration is not compared with the end's type (REQ-SRD-105).
- Open lower findings, owner decides: slice 1 F-5 to F-9, F-11; slice 2 F-7 to F-11; A-07 verification F-2 and F-5.
- Provisional: VAL-003 (inherited names), VAL-004 (keyword list).
- History: not rewritten; commits are partly pushed.

### Conflict resolutions after rebase
None: `main` has no commit that `goal/mvp` lacks (fast-forward). `origin/goal/mvp` is 22 commits behind the local branch.

### After the merge (a person)
Set `version` in `pyproject.toml` (now `0.0.0`) in a commit before the merge, then `git tag -a v0.1.0 -m "SnakeOIL 0.1.0: G-MVP"` on `main`. There is no `deploy/build.sh` and no CI to build an artifact from the tag; Phase 6 has to decide the form of the release.
