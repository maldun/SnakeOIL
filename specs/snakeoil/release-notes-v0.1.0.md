# SnakeOIL v0.1.0 (draft, not released; date set at the tag)

## New
See `CHANGELOG.md`, section 0.1.0.

## Changed / Fixed
First release.

## Resolved feedback
None recorded.

## Goal
- G-MVP: a programmer can write a model in the Python-like language and get SysML v2 text that the reference tooling accepts, shown on OMG examples and the Snake model. Out of scope: formal checks (G-CHECK), reverse translation (G-REVERSE), the further items of the scope table in `goals/G-MVP/goal.md`.
- Provisional values to be settled in validation: further reserved names (VAL-003), completeness of the SysML keyword list (VAL-004).

## Feedback deliveries during the goal
None recorded.

## Known issues
- Not covered: actions with bodies, `do`, accept triggers, composite and parallel states in state machines, formal checks.
- An alias is no type name. A plain function call at module level is only a warning. The type of a derivation declaration is not compared with the end's type.
- Large models are slow (about 15 s for 50,000 parts, slice 2 finding F-10).
- `-o -` creates a file named `-`; output is not written atomically (slice 2 finding F-11).
- No deferrals recorded (no `deferred.md`).

## For deployment (Phase 6)
- Artifact: to be decided (no `deploy/build.sh`, no CI); today the tool runs from a checkout.
- Target: a developer machine with Python 3.12; podman or docker for the reference check; the first check downloads the pinned kernel (126 MB).
- Smoke tests: `tests/smoke/` (`.venv/bin/pytest tests/smoke -q -m large`).
- How to try it: `specs/snakeoil/deployment/current-state.md`.
