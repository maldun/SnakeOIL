## SnakeOIL: translator for structure and requirements, reference check (slices 1 to 3 of G-MVP.CORE)

**Goal:** G-MVP.CORE (subgoal of G-MVP; supervised)   **Branch:** goal/mvp.core → goal/mvp
**Accepted by:** – (supervised; the person who merges)
**TLS:** specs/snakeoil/top-level-spec.md   **HLS:** specs/snakeoil/high-level-spec.md
**Goal record:** specs/snakeoil/goals/G-MVP.CORE/goal.md
**Plan:** specs/snakeoil/plan.md
**Verification reports:** verification-report-slice1.md, verification-report-slice2.md, verification-report-slice3.md, verification-report-amendments-a04-a06.md, verification-report-a07.md (all "Verified with findings", no blocker; findings fixed or decided as listed below)
**Implementation log:** specs/snakeoil/implementation-log.md

This is an **intermediate integration**, not the completion of the goal: the exit criterion OC-1 (Flashlight plus six more OMG examples compile through the language) and OC-2 (editor and style-check outcome) are **not** met yet. They need the corpus slice. The goal record stays "In progress"; the Commit phase is recorded per slice.

### What changes
- Reference check: `snakeoil.refcheck` runs the pinned OMG pilot (release 2026-09.1) in podman or docker; check one file, fetch the OMG examples into `third_party/` (never committed), corpus run; `./dev` entry script, container recipe, pins.
- Language and translator: vocabulary (`Part`, `attribute`, `Port`, `In`, `Out`, `port`, unit types, `requirement`, `implies`, `always`), reader (standard `ast` only, models are never executed), writer (SysML v2 text), diagnostics (file, line, column, name), `python -m snakeoil translate`.
- Requirements: requirement classes with prose and a constraint subset are written as SysML requirement definitions; prose is documentation with a warning that it is not verified.
- State machines and guards are **not** included (slice 4, G-MVP.SNAKE).

### Requirements implemented
N-1 (REQ-LIB-001..012), N-2 (REQ-RDR-001..010, IF-002, IF-006; REQ-SRD-001..013, REQ-RQR-001..028), N-3 (REQ-WRT-001..005; REQ-SWR-001..016, REQ-RQW-001..015), N-4 (REQ-DIA-001..007, IF-004), N-5 (REQ-CHK-001..011), N-6 (REQ-ENV-001..008), REQ-TRN-001..003, REQ-RQT-001..005, and the system-level syntax requirements REQ-SYN-004, 005, 008, 011. Details: implementation-log.md.

### Plan amendments
A-01 (fake tool shebang), A-02 (smoke check for a file in /tmp), A-03 (names in SysML text), A-04 (unique ids, constraints), A-05 (prose block, unconstrained name, negated bool), A-06 (silent forms, F-4 to F-6), A-07 (more silent forms, line order, problem names). All approved by the owner (see the log). Plausibility ratings were replaced by prototype tests (plan.md, "Amendment: prototype tests", status proposed; results in prototype-results.yaml).

### Frozen requirements unchanged (goal_check.py --parent-ref goal/mvp)
0 errors, 1 warning (GL11: large scope without subgoals; owner decided to keep together on 2026-11-16).

### Resolved feedback items
None recorded (no FB-xx yet).

### Checks on this branch (local run, not CI)
`run_stages.py` at 8e99d32: stage 1 (accept, lint, types) pass; stage 3 (smoke with the real pilot) pass. Stage 0 (`ruff format --check`) **fails** on 9 protected test files from slices 1 to 3 (formatting only); the stage is not required for merge. Fast suite 348 passed; `-m large` 8 passed.

### Known issues / accepted deviations
- OC-1, OC-2 open (see above); state machines (slice 4).
- Stage 0 format: the owner reformats the 9 protected test files or removes the step.
- `prototype-tests.yaml` (declaration with the confirmed waivers) is staged but not installed; the checker passes with it.
- Open lower findings, owner decides: slice 1 F-5..F-9, F-11; slice 2 F-7..F-11; A-07 verification F-2 (`@snakeoil.requirement(id=..)` is ignored without a message) and F-5 (a class dropped for two decorators or for nesting does not reserve its id); system-level REQ-SYN-001, 002, 003, 006, 007, 009, 010 have no check of their own.
- History: commits do not carry `Task:` and `Requirements:` lines everywhere; not rewritten because 39 commits are already on the remote.
- Not run by the verifiers: bandit, vulture, pip-audit, fresh checkout, CI.

### Conflict resolutions after rebase
None: `goal/mvp` and `main` have not moved since the branch point (b3930b2); no rebase, history unchanged, `git range-diff` not needed (the branch fast-forwards).
