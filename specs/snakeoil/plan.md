# Plan: SnakeOIL, slice 1 (N-6 dev-environment, N-5 reference-check)

**Requirements:** specs/snakeoil/nodes/N-6-dev-environment/requirements.md, specs/snakeoil/nodes/N-5-reference-check/requirements.md   **Status:** Draft

## Deployment and feedback (M51)
- Environment for the current-state deployment: the owner's machine (rootless podman 5.7, Python 3.12, network for the first download).
- Deploy command (works from any commit, never a release): `./dev image && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check <file.sysml>` (the checker runs on the host and starts the container itself)   Early tasks: T-01 environment, T-02 deploy command (`./dev`).
- Refresh cadence: after every green task merge, by hand by the owner; record: specs/snakeoil/deployment/current-state.md
- Feedback slices: **Slice 1 = T-01 to T-06** (run the pilot on any SysML file from the command line in the container). Covered: REQ-ENV-001 to 008, REQ-CHK-001 to 011. Not done yet: translator, requirements, behavior (slices 2 to 4).
- Living prototype (M46): `specs/snakeoil/prototype/status.md`; first mock-up built in Explore (rounds 01 to 03); the demonstrator is the current-state deployment.
- Source of each fact (P26): requirements.md files are the source; the mirror and `satisfy` links in `architecture.sysml` are refined when slice 2 is planned.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-01 | REQ-ENV-001, REQ-ENV-002 | TC-ENV-001, TC-ENV-002 | – |
| T-02 | REQ-ENV-003 to REQ-ENV-008 | TC-ENV-003 to TC-ENV-008 | T-01 |
| T-03 | REQ-CHK-001 to 005, 011 | TC-CHK-001 to 005, 011 | T-01 |
| T-04 | REQ-CHK-006 to 008 | TC-CHK-006 to 008 | T-03 |
| T-05 | REQ-CHK-009, REQ-CHK-010 | TC-CHK-009, TC-CHK-010 | T-03 |
| T-06 | real runner, pins, smoke | SMOKE-ENV-001, SMOKE-CHK-001, SMOKE-CHK-002 | T-02, T-04, T-05 |

## Tasks

### T-01: Container recipe and pins
- Implements: REQ-ENV-001, REQ-ENV-002
- Tests to turn green: TC-ENV-001, TC-ENV-002
- Touches: containers/Containerfile, requirements-dev.lock (exists), tools/pins.toml
- Must not touch: protected material (tests, test-requirements.md, stages.yaml), src
- Depends on: –
- Demonstrator after this task: the container recipe exists and names Python 3.12 and a Java 21 JDK; pins are in one file.
- Done when: listed tests green, others unchanged, `status.md` row set
- Feedback slice: –
- Notes: pins 2026-09.1 (pilot kernel 0.63.1, examples) from round 03; Python 3.12 added to the Temurin image by package.

### T-02: The ./dev script
- Implements: REQ-ENV-003 to REQ-ENV-008
- Tests to turn green: TC-ENV-003 to TC-ENV-008
- Touches: dev
- Must not touch: protected material, src
- Depends on: T-01
- Demonstrator after this task: `./dev test|lint|types|venv|image|exec` work in container and local mode.
- Done when: listed tests green, others unchanged, `status.md` row set
- Feedback slice: –
- Notes: owner decision: one entry script `./dev`; `--dry-run` prints commands; `DEV_MODE=local` runs the tools directly.

### T-03: Check one file
- Implements: REQ-CHK-001 to 005, REQ-CHK-011
- Tests to turn green: TC-CHK-001 to 005, TC-CHK-011
- Touches: src/snakeoil/refcheck/cli.py, new modules in src/snakeoil/refcheck/
- Must not touch: protected material
- Depends on: T-01
- Demonstrator after this task: `check` reports verdicts, messages, exit codes from a recorded pilot output (fake runner).
- Done when: listed tests green, others unchanged, `status.md` row set
- Feedback slice: –
- Notes: adopts `prototype/rounds/03/Check.java` as the Java side in T-06; transcripts in tests/helpers/pilot_transcripts.

### T-04: Fetch the examples
- Implements: REQ-CHK-006 to REQ-CHK-008
- Tests to turn green: TC-CHK-006 to TC-CHK-008
- Touches: src/snakeoil/refcheck/fetch.py
- Must not touch: protected material
- Depends on: T-03
- Demonstrator after this task: `fetch` places the pinned examples under third_party/ (fake downloader in tests).
- Done when: listed tests green, others unchanged, `status.md` row set
- Feedback slice: –
- Notes: `third_party/` is in .gitignore.

### T-05: Corpus run
- Implements: REQ-CHK-009, REQ-CHK-010
- Tests to turn green: TC-CHK-009, TC-CHK-010
- Touches: src/snakeoil/refcheck/corpus.py
- Must not touch: protected material
- Depends on: T-03
- Demonstrator after this task: `corpus <list>` prints a verdict per file and the summary line.
- Done when: listed tests green, others unchanged, `status.md` row set
- Feedback slice: –
- Notes: –

### T-06: Real runner and smoke
- Implements: the real PilotRunner and Downloader behind REQ-CHK-001, REQ-CHK-006
- Tests to turn green: SMOKE-ENV-001, SMOKE-CHK-001, SMOKE-CHK-002 (stage 3, owner's machine)
- Touches: src/snakeoil/refcheck/runner.py, tools/Check.java (adopted from round 03), dev (image, exec)
- Must not touch: protected material
- Depends on: T-02, T-04, T-05
- Demonstrator after this task: the real pilot in the container accepts Flashlight and rejects a broken file; **slice 1 complete**.
- Done when: all slice 1 tests green incl. stage 3, `status.md` rows `real`, current-state record written
- Feedback slice: Slice 1 (owner runs the check on two own SysML files, VAL-001)
- Notes: first download of the pilot kernel is 126 MB; cached under third_party/.
