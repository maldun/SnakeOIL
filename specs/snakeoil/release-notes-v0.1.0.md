# SnakeOIL v0.1.0 (draft, not released; date set at the tag)

## New
See `CHANGELOG.md`, section 0.1.0 (up to A-36). Since then: the architecture as a SysML model with the node tree (`architecture.sysml`, `decomposition.yaml` with its code map), the shared code in `src/snakeoil/support/`, the parents N-2 and N-3 wiring their children, the stage-1 step `node-borders`, and the 66 shared requirements frozen between the subgoals (A-37 to A-42). No change of behaviour of the translator.

## Changed / Fixed
First release. The goal is not verified as a whole yet: the last whole-goal report `verification-report-g-mvp-3.md` proposes *Not verified* (2026-12-13); its findings were fixed and verified in the reports A-24 to A-36 (A-36: proposal verified, no High or Medium finding). A fresh verification of the whole goal is to be done before the merge.

## Resolved feedback
None recorded.

## Goal
- G-MVP: a programmer can write a model in the Python-like language and get SysML v2 text that the reference tooling accepts, shown on OMG examples and the Snake model. Out of scope: formal checks (G-CHECK), reverse translation (G-REVERSE), the further items of the scope table in `goals/G-MVP/goal.md`.
- Provisional values to be settled in validation: further reserved names (VAL-003), completeness of the SysML keyword list (VAL-004).

## Feedback deliveries during the goal
None recorded.

## Known issues
Carried over from 2026-12-13; the amendments A-24 to A-36 fixed a part of the translator items below, so strike them only after a check against `verification-report-a36.md`.
- Not covered: actions with bodies, `do`, accept triggers, composite and parallel states in state machines, formal checks.
- The translator writes a file (exit code 0) for: a requirement id equal to a part definition name, the same method name for an entry and an exit action, a wrongly typed default, a non-boolean constraint (the reference tooling only warns), a guard that returns a string (no warning).
- Statements in the body of a `@port` method are not read. A repeated mark (`@private @private`) is read once, without a message.
- An alias is no type name. A plain function call at module level is only a warning. The type of a derivation declaration is not compared with the end's type.
- Large models are slow (about 15 s for 50,000 parts, slice 2 finding F-10; not measured again).
- `-o -` creates a file named `-`; output is not written atomically (slice 2 finding F-11).
- No deferrals recorded (`deferred.md`).

## For deployment (Phase 6)
- Artifact: to be decided (no `deploy/build.sh`, no CI); today the tool runs from a checkout.
- Target: a developer machine with Python 3.12; podman or docker for the reference check; the first check downloads the pinned kernel (126 MB).
- Smoke tests: `tests/smoke/` (`.venv/bin/pytest tests/smoke -q -m large`; SMOKE-TRN-001 to 007, SMOKE-CHK-001 to 003, SMOKE-ENV-001, SMOKE-RQT-001).
- How to try it: `specs/snakeoil/deployment/current-state.md`.
