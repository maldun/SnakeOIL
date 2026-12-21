# SnakeOIL v0.1.0 (draft, not released; date set at the tag)

## New
See `CHANGELOG.md`, section 0.1.0 (up to A-36). Since then: the architecture as a SysML model with the node tree (`architecture.sysml`, `decomposition.yaml` with its code map), the shared code in `src/snakeoil/support/`, the parents N-2 and N-3 wiring their children, the stage-1 step `node-borders`, and the 66 shared requirements frozen between the subgoals (A-37 to A-42), a check of the licence line of every file (A-45), a comparison of translations with the OMG originals as graphs (A-48, `tools/model_graph.py`), and the goal records (A-50). No change of behaviour of the translator. Since the verification of report 4: a statement on the use of AI (`docs/ai-use.md`) and `CITATION.cff`.

## Changed / Fixed
First release. The goal was verified as a whole by a fresh session: `verification-report-g-mvp-4.md` (tree `c71080b`, 2026-12-20, signed by maldun) proposes *verified with accepted deviations*, on two conditions that are maldun's: B-1 (approval record for changed protected checks) and B-2 (SysML review of the OMG ports) are closed. 0 Blocker, 0 High, 9 Medium, 11 Low, 4 Info findings. All 11 steps of `stages.yaml` passed in a clean clone with a venv from the lock file (1191 fast checks, 33 + 13 + 18 + 6 large), and the translation of all 14 examples and 10 OMG ports is byte-identical before and after the refactoring of the shared code. The earlier whole-goal report `verification-report-g-mvp-3.md` (*Not verified*, 2026-12-13) was answered by the fixes verified in the reports A-24 to A-36.

## Resolved feedback
None recorded.

## Goal
- G-MVP: a programmer can write a model in the Python-like language and get SysML v2 text that the reference tooling accepts, shown on OMG examples and the Snake model. Out of scope: formal checks (G-CHECK), reverse translation (G-REVERSE), the further items of the scope table in `goals/G-MVP/goal.md`.
- Provisional values to be settled in validation: further reserved names (VAL-003), completeness of the SysML keyword list (VAL-004).

## Feedback deliveries during the goal
None recorded.

## Known issues
Carried over from 2026-12-13; the amendments A-24 to A-36 fixed a part of the translator items below, so strike them only after a check against `verification-report-a36.md`. The Medium and Low findings of report 4 are listed in that report; the ones users meet are below.
- Not covered: actions with bodies, `do`, accept triggers, composite and parallel states in state machines, formal checks.
- The translator writes a file (exit code 0) for: a requirement id equal to a part definition name, the same method name for an entry and an exit action, a wrongly typed default, a non-boolean constraint (the reference tooling only warns), a guard that returns a string (no warning).
- Statements in the body of a `@port` method are not read. A repeated mark (`@private @private`) is read once, without a message.
- An alias is no type name. A plain function call at module level is only a warning. The type of a derivation declaration is not compared with the end's type.
- Large models: about 4.9 s for 50,000 parts (measured by the verifier of report 4, 2026-12-20, one machine; slice 2 had 15 s).
- `-o -` creates a file named `-`; output is not written atomically (slice 2 finding F-11).
- `python -m snakeoil.refcheck check <directory>` says "file not found" (report 4, L-1). The public calls `read_source`, `read_model` and `write_structure` show no own help text (L-3).
- Downloads are not checksummed: the pilot zip and the OMG release tarball come over https by tag, the base image by tag, and `requirements-dev.lock` has no hashes (report 4, M-1). The OMG ports of the examples exist only in the untracked `third_party/omg-ports/` of the development machine (M-8).
- No `CITATION.cff`, bill of materials or statement on AI use yet (`release_check`, 3 errors); `version` is `0.0.0`.
- No deferrals recorded (`deferred.md`).

## For deployment (Phase 6)
- Artifact: to be decided (no `deploy/build.sh`, no CI); today the tool runs from a checkout.
- Target: a developer machine with Python 3.12; podman or docker for the reference check; the first check downloads the pinned kernel (126 MB; size not re-measured).
- Smoke tests: `tests/smoke/` (`.venv/bin/pytest tests/smoke -q -m large`; SMOKE-TRN-001 to 007, SMOKE-CHK-001 to 003, SMOKE-ENV-001, SMOKE-RQT-001).
- How to try it: `specs/snakeoil/deployment/current-state.md`.
