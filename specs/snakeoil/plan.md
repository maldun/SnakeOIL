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


---

# Slice 2: structure translation (G-MVP.CORE)

**Requirements:** nodes N-1, N-2, N-2.1, N-3, N-3.1, N-4 and REQ-TRN-001..003   **Status:** Draft

## Deployment and feedback (M51)
- Deploy command: `./dev image && PYTHONPATH=src .venv/bin/python -m snakeoil translate examples/thermostat_structure.pyoil -o /tmp/out.sysml && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml`
- Refresh cadence: after every green task merge, by hand by the owner; record: specs/snakeoil/deployment/current-state.md
- Feedback slice: **Slice 2 = T-07 to T-12.** Covered: REQ-LIB-001..008, REQ-DIA-001..007, REQ-RDR-001..006, REQ-SRD-001..012, REQ-WRT-001..003, REQ-SWR-001..012, REQ-TRN-001..003. Not done yet: requirements and behavior translation (slices 3 and 4).
- Living prototype: `specs/snakeoil/prototype/status.md`; the demonstrator is the translate command.
- Plausibility (L2b): superseded by prototype tests, see "Amendment: prototype tests" at the end of this file (was: ratings of slice 2 deferred by the owner on 2026-11-16).

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-07 | REQ-LIB-001..008 | TC-LIB-001..008 | – |
| T-08 | REQ-DIA-001..007, IF-004 | TC-DIA-001..007, TC-IFC-004 | – |
| T-09 | REQ-SRD-001..008, IF-002, REQ-RDR-001, 002 | TC-SRD-001..008, TC-RDR-001, TC-RDR-002, TC-IFC-002 | T-07, T-08 |
| T-10 | REQ-SRD-009..012, REQ-RDR-003..006 | TC-SRD-009..012, TC-RDR-003..006 | T-09 |
| T-11 | REQ-SWR-001..012, REQ-WRT-001, 002 | TC-SWR-001..012, TC-WRT-001, TC-WRT-002 | T-07, T-08 |
| T-12 | REQ-TRN-001..003, REQ-WRT-003 | TC-TRN-001..003, TC-WRT-003, SMOKE-TRN-001 | T-10, T-11 |

## Tasks

### T-07: Vocabulary of the language
- Implements: REQ-LIB-001 to REQ-LIB-008
- Tests to turn green: TC-LIB-001 to TC-LIB-008
- Touches: src/snakeoil/__init__.py, src/snakeoil/vocabulary.py, examples/thermostat_structure.pyoil (exists)
- Must not touch: protected material, src/snakeoil/refcheck
- Depends on: –
- Demonstrator after this task: a model file imports `Part`, `Port`, `In`, `Out`, `attribute`, `port` and passes the strict type check.
- Done when: listed tests green, others unchanged, `status.md` row set
- Notes: attribute[T] and Port[D, T] are generic aliases for the type checker; nothing is executed by the reader.

### T-08: Diagnostics
- Implements: REQ-DIA-001 to REQ-DIA-007, IF-004
- Tests to turn green: TC-DIA-001 to TC-DIA-007, TC-IFC-004
- Touches: src/snakeoil/diagnostics.py
- Must not touch: protected material
- Depends on: –
- Demonstrator after this task: problems print as `file:line:column: kind: message [name]`.
- Done when: listed tests green, others unchanged, `status.md` row set

### T-09: Structure model and reading the structure
- Implements: REQ-SRD-001 to REQ-SRD-008, IF-002, REQ-RDR-001, REQ-RDR-002
- Tests to turn green: TC-SRD-001 to TC-SRD-008, TC-RDR-001, TC-RDR-002, TC-IFC-002
- Touches: src/snakeoil/model.py, src/snakeoil/reader/
- Must not touch: protected material
- Depends on: T-07, T-08
- Demonstrator after this task: the example model is read into parts, ports and unit types.
- Done when: listed tests green, others unchanged, `status.md` row set

### T-10: Reader problems
- Implements: REQ-SRD-009 to REQ-SRD-012, REQ-RDR-003 to REQ-RDR-006
- Tests to turn green: TC-SRD-009 to TC-SRD-012, TC-RDR-003 to TC-RDR-006
- Touches: src/snakeoil/reader/
- Must not touch: protected material
- Depends on: T-09
- Demonstrator after this task: wrong models give messages with place and name.
- Done when: listed tests green, others unchanged, `status.md` row set

### T-11: Structure writer
- Implements: REQ-SWR-001 to REQ-SWR-012, REQ-WRT-001, REQ-WRT-002
- Tests to turn green: TC-SWR-001 to TC-SWR-012, TC-WRT-001, TC-WRT-002
- Touches: src/snakeoil/writer/
- Must not touch: protected material
- Depends on: T-07, T-08
- Demonstrator after this task: a hand-built structure model is written as SysML text equal to the golden file.
- Done when: listed tests green, others unchanged, `status.md` row set
- Notes: built against the fake structure-model builder (IF-002 stand-in), not against the reader.

### T-12: Translate command and smoke
- Implements: REQ-TRN-001 to REQ-TRN-003, REQ-WRT-003
- Tests to turn green: TC-TRN-001 to TC-TRN-003, TC-WRT-003, SMOKE-TRN-001 (stage 3)
- Touches: src/snakeoil/translate.py, src/snakeoil/__main__.py
- Must not touch: protected material
- Depends on: T-10, T-11
- Demonstrator after this task: **slice 2 complete**: `translate` turns the example into SysML that the real pilot accepts.
- Done when: all slice 2 tests green incl. stage 3, `status.md` rows `real`, current-state record updated
- Feedback slice: Slice 2 (owner translates a model of their own, VAL-001)


---

# Slice 3: requirements translation (G-MVP.CORE)

**Requirements:** nodes N-1 (LIB-009..012), N-2 (RDR-007..009, IF-006), N-2.2, N-3 (WRT-004, 005), N-3.2 and REQ-RQT-001..005, REQ-SYN-004, 005, 008, 011   **Status:** Draft

## Deployment and feedback (M51)
- Deploy command: `PYTHONPATH=src .venv/bin/python -m snakeoil translate examples/thermostat.pyoil -o /tmp/out.sysml && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml`
- Feedback slice: **Slice 3 = T-14 to T-17.** Covered: requirements with formal constraints and prose, `implies`, `always`. Not done yet: state machines and guards (slice 4), the OMG example corpus.
- Plausibility (L2b): superseded by prototype tests, see "Amendment: prototype tests" at the end of this file.
- Design decisions of the owner (2026-11-16): `@requirement(id=...)` lower case; minimal expression subset (OQ-9); no locals and no ports in constraints yet; `// always` marker comment; chained comparisons become `and`; minimal parentheses by precedence.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-14 | REQ-LIB-009..012 | TC-LIB-009..012 | – |
| T-15 | REQ-RQR-001..006, REQ-RDR-007 | TC-RQR-001..006, TC-RDR-007 | T-14 |
| T-16 | REQ-RQR-007..016, REQ-RDR-008, 009, IF-006 | TC-RQR-007..016, TC-RDR-008, 009, TC-IFC-006 | T-15 |
| T-17 | REQ-RQW-001..013, REQ-WRT-004, 005 | TC-RQW-001..013, TC-WRT-004, 005 | T-14 |
| T-18 | REQ-RQT-001..005, REQ-SYN-004, 005, 008, 011 | TC-RQT-001..005, TC-SYN-004, 005, 008, 011, SMOKE-RQT-001 (stage 3) | T-16, T-17 |

## Tasks

### T-14: Requirement names of the vocabulary
- Implements: REQ-LIB-009 to REQ-LIB-012
- Touches: src/snakeoil/vocabulary.py, src/snakeoil/__init__.py
- Demonstrator after this task: a model with requirement classes passes the strict type check.

### T-15: Reading requirement classes
- Implements: REQ-RQR-001 to REQ-RQR-006, REQ-RDR-007
- Touches: src/snakeoil/reader/requirements.py
- Demonstrator after this task: the example's requirements are read with id, name, subject, prose and constraint form.

### T-16: Reading constraint expressions and problems
- Implements: REQ-RQR-007 to REQ-RQR-016, REQ-RDR-008, REQ-RDR-009, IF-006
- Touches: src/snakeoil/reader/requirements.py
- Demonstrator after this task: constraints become expression trees; wrong ones give messages with place and name.

### T-17: Writing requirements
- Implements: REQ-RQW-001 to REQ-RQW-013, REQ-WRT-004, REQ-WRT-005
- Touches: src/snakeoil/writer/ (new module requirements.py), src/snakeoil/writer/structure.py
- Notes: built against the stand-ins of IF-002 and IF-006; precedence table from the KerML grammar, checked by the golden file and the smoke check.
- Demonstrator after this task: a hand-built model is written equal to the golden file.

### T-18: Translate command with requirements
- Implements: REQ-RQT-001 to REQ-RQT-005, REQ-SYN-004, 005, 008, 011
- Touches: src/snakeoil/translate.py
- Demonstrator after this task: **slice 3 complete**: `translate` turns the example with requirements into SysML the real pilot accepts.

# Slice 4: Flashlight structure (G-MVP.CORE, OC-1 and OC-2 for Flashlight, first half)

**Requirements:** nodes N-1 (LIB-013..017), N-2 (RDR-011), N-2.1 (SRD-014..022), N-3 (WRT-006), N-3.1 (SWR-016..021) and REQ-SYN-012..016, REQ-STR-011..015, REQ-REF-004 (structure half)   **Status:** Draft

Numbering: the earlier text called state machines "slice 4". After the owner's decision of 2026-11-19 (Flashlight first, in two halves; the six further examples are G-MVP.CORPUS) the slices are: **4 = Flashlight structure (this one), 5 = Flashlight actions (`action`, `perform`, `succession flow`), 6 = Snake (states, transitions, guards, G-MVP.SNAKE)**. Design sheet: `slice4-design.md`.

## Deployment and feedback (M51)
- Deploy command: `PYTHONPATH=src .venv/bin/python -m snakeoil translate examples/lamp_structure.pyoil -o /tmp/lamp.sysml && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check /tmp/lamp.sysml`
- Feedback slice: **Slice 4 = T-19 to T-23.** Covered: attribute and port definitions, typed and conjugated ports, nested part usages, interfaces (structure half of Flashlight). Not done yet: `action`, `perform`, `succession flow` (slice 5), states (slice 6), the six further OMG examples (G-MVP.CORPUS).
- Prototype tests: PRT-07 (the pilot accepts the SysML target form of the structure half), PRT-08 (the Python forms pass strict mypy and ruff); results recorded in `prototype/runs/2026-11-19-prototype-tests.md`.
- Design decisions of the owner (2026-11-19): nested class = part usage; `Conjugate[P]` (not `~P`, which mypy rejects); `connect(A.p, B.q)` for interfaces; a top-level usage becomes a part definition (deviation D-1); ports stay out of `third_party/` EPL-2.0 files.
- Order of work: the protected checks of this slice are staged for the owner (`install-a10.sh`: tests, golden file, test requirements TR-SL4-001, 002, contract IF-002 v2); then `plan-baseline-slice4`.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-19 | REQ-LIB-013..017, REQ-SYN-012, 013 | TC-LIB-013..017 | – |
| T-20 | REQ-SRD-014..017, 022, REQ-RDR-011 (part) | TC-SRD-014..017, 022, IF-002 v2 checks | T-19 |
| T-21 | REQ-SRD-018..021, REQ-RDR-011 | TC-SRD-018..021, TC-RDR-011 | T-20 |
| T-22 | REQ-SWR-016..021, REQ-WRT-006 | TC-SWR-017..022, TC-WRT-006 | T-19 |
| T-23 | REQ-STR-011..015, REQ-REF-004 (structure half), deviation list | TC-TRN-004, SMOKE-TRN-002 (stage 3), TC-REF-004 (stage 4, skipped without the port) | T-21, T-22 |

## Tasks

### T-19: Names of the vocabulary
- Implements: REQ-LIB-013 to REQ-LIB-017, REQ-SYN-012, REQ-SYN-013
- Touches: src/snakeoil/vocabulary.py, src/snakeoil/__init__.py, examples/lamp_structure.pyoil (exists)
- Demonstrator after this task: the lamp example passes the strict type check and ruff (OC-2).

### T-20: Reading attribute and port definitions
- Implements: REQ-SRD-014 to REQ-SRD-017, REQ-SRD-022, part of REQ-RDR-011
- Touches: src/snakeoil/reader/structure.py (attribute definitions count as known type names, port definitions are known port types)
- Demonstrator after this task: `read_model` on the lamp example shows the definitions and the typed and conjugated ports.

### T-21: Reading nested parts and interfaces
- Implements: REQ-SRD-018 to REQ-SRD-021, REQ-RDR-011
- Touches: src/snakeoil/reader/structure.py
- Demonstrator after this task: the lamp example is read completely, with no problem.

### T-22: Writing the new elements
- Implements: REQ-SWR-016 to REQ-SWR-021, REQ-WRT-006
- Touches: src/snakeoil/writer/structure.py (the collision check also covers the new definitions)
- Notes: built against hand-made models (stand-in of IF-002 v2), exact lines as in the scenarios.
- Demonstrator after this task: the hand-made lamp model is written equal to the golden file.

### T-23: Translate, pilot, Flashlight port
- Implements: REQ-STR-011 to REQ-STR-015, REQ-REF-004 (structure half)
- Touches: src/snakeoil/translate.py (only if needed), `third_party/omg-ports/flashlight_structure.pyoil` (untracked, written by hand), `docs/` deviation list D-1..D-3
- Demonstrator after this task: **slice 4 complete**: `translate` turns the Flashlight port (structure half) into SysML that the real pilot accepts.
- Done when: all slice 4 tests green incl. stage 3 and (with the port present) stage 4, `status.md` rows `real`, current-state record updated
- Feedback slice: Slice 4 (owner writes the Flashlight structure in the language, VAL-001)

# Slice 5: Flashlight actions (G-MVP.CORE, OC-1 and OC-2 for Flashlight, second half)

**Requirements:** nodes N-1 (LIB-018..021), N-2 (RDR-012), N-2.1 (SRD-029..041), N-3 (WRT-007), N-3.1 (SWR-022..029) and REQ-SYN-017..022, REQ-STR-016..020, REQ-REF-004 (full Flashlight)   **Status:** Draft

Design sheet: `slice5-design.md` (decisions of maldun 2026-11-25: class plus instance for a package-level action, untyped parameters stay untyped, forms `Action`, `Param`, `flow`, `perform`). Scope: only what Flashlight uses; no action bodies, `if`, `loop`, `fork`, no `first`/`then`.

## Deployment and feedback (M51)
- Deploy command: `PYTHONPATH=src .venv/bin/python -m snakeoil translate examples/lamp_actions.pyoil -o /tmp/lamp_actions.sysml && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check /tmp/lamp_actions.sysml`
- Feedback slice: **Slice 5 = T-24 to T-28.** Covered: action definitions and usages, parameters, succession flows, performs in parts and interfaces (action half of Flashlight). Not done yet: states (slice 6), the six further OMG examples (G-MVP.CORPUS).
- Prototype tests: PRT-09 (the pilot accepts def-plus-usage SysML of the whole Flashlight example; spike run 2026-11-25, the expected text of `examples/lamp_actions.pyoil` was accepted 2026-11-27; staged for the owner); PRT-10 (the Python forms pass strict mypy and ruff) is the T-24 spike.
- Order of work: the protected checks of this slice are staged for the owner (`stage/install-slice5.sh` in the session scratchpad: IF-002 v3, red tests, golden file `lamp_actions.sysml`; test requirements TR-SL5-001..003, extension of TC-REF-004); then `plan-baseline-slice5`. The red tests fail until T-24..T-28 are done, because the model types of IF-002 v3 do not exist yet.
- Deviation D-7 (class plus instance for a package-level action) replaces D-3 when the slice is done (T-28).

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-24 | REQ-LIB-018..021, REQ-SYN-017..022 (forms) | TC-LIB-018..021 | – |
| T-25 | IF-002 v3 types, REQ-SRD-029..033, 039..041 | TC-SRD-030..033, 039..041, IF-002 v3 checks | T-24 |
| T-26 | REQ-SRD-034..038, REQ-RDR-012 | TC-SRD-034..038, TC-RDR-012 | T-25 |
| T-27 | REQ-SWR-022..029, REQ-WRT-007 | TC-SWR-024..031, TC-WRT-007 | T-24 (IF-002 v3 types from T-25) |
| T-28 | REQ-STR-016..020, REQ-REF-004 (full), deviations | TC-TRN-005, SMOKE-TRN-003 (stage 3), TC-REF-004 (stage 4, skipped without the port) | T-26, T-27 |

## Tasks

### T-24: Names of the vocabulary for actions
- Implements: REQ-LIB-018 to REQ-LIB-021, the forms of REQ-SYN-017 to REQ-SYN-022
- Touches: src/snakeoil/vocabulary.py, src/snakeoil/__init__.py, examples/lamp_actions.pyoil (exists)
- Notes: first a spike with strict mypy and ruff: a bare `In` annotation next to `Param[In, T]`, and a port name used in a `perform` binding before it has a value. If either fails, stop and come back to the owner (alternative in the design sheet: `Param[In]` with a default type parameter).
- Demonstrator after this task: the action look-alike passes the strict type check and ruff (OC-2).

### T-25: Reading action definitions, parameters, flows and usages
- Implements: IF-002 v3 types in src/snakeoil/model.py, REQ-SRD-029 to REQ-SRD-033, REQ-SRD-039 to REQ-SRD-041
- Touches: src/snakeoil/model.py, src/snakeoil/reader/structure.py
- Demonstrator after this task: `read_model` on the look-alike shows the action tree, the flows and the usage.

### T-26: Reading performs and the action problems
- Implements: REQ-SRD-034 to REQ-SRD-038, REQ-RDR-012
- Touches: src/snakeoil/reader/structure.py
- Demonstrator after this task: the look-alike is read completely, with no problem.

### T-27: Writing the action elements
- Implements: REQ-SWR-022 to REQ-SWR-029, REQ-WRT-007
- Touches: src/snakeoil/writer/structure.py, src/snakeoil/writer/names.py (the collision check covers action members and usages)
- Notes: built against hand-made models (stand-in of IF-002 v3), exact lines as in the scenarios.
- Demonstrator after this task: the hand-made look-alike model is written equal to the golden file.

### T-28: Translate, Flashlight port, pilot, deviations
- Implements: REQ-STR-016 to REQ-STR-020, REQ-REF-004 (full Flashlight)
- Touches: src/snakeoil/translate.py (only if needed), `third_party/omg-ports/flashlight.pyoil` (untracked, written by hand), `docs/deviations.md` (D-7 replaces D-3)
- Demonstrator after this task: **slice 5 complete**: `translate` turns the whole Flashlight port (structure and actions) into SysML that the real pilot accepts (OC-1).
- Done when: all slice 5 tests green incl. stage 3 and (with the port present) stage 4, `status.md` rows `real`, current-state record updated
- Feedback slice: Slice 5 (owner writes the Flashlight actions in the language, VAL-001)

# Slice 6: Snake, states, transitions, guards (G-MVP.SNAKE, OC-1 and OC-2 for Snake)

**Requirements:** nodes N-1 (LIB-022..024), N-2 (RDR-013), N-2.1 (SRD-047..056), N-3 (WRT-008), N-3.1 (SWR-030..035) and REQ-SYN-006, REQ-BEH-001..006 (REQ-BEH-006 as amended by A-16), REQ-REF-006   **Status:** Draft (implemented 2026-11-28: T-29 `cb6a229`, T-30 and T-31 `53e560c`, T-32 and T-33 `853d4c5`; not yet verified independently)

Design sheet: `slice6-design.md` (decisions of maldun 2026-11-28: `ref` to the subject named from the camel-cased class of the subject, the function is the guard and `trigger=` an optional lambda joined with `and`, transition name from the function name; scope left out: action bodies, `do`, accept triggers, composite and parallel states, loops, FR-7, `@satisfy`). Open: the amendment A-16 (REQ-BEH-006, TC-BEH-006) is approved by maldun in the log but not yet applied to the requirement.

## Deployment and feedback (M51)
- Deploy command: `PYTHONPATH=src .venv/bin/python -m snakeoil translate examples/snake.pyoil -o /tmp/snake.sysml && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check /tmp/snake.sysml`
- Feedback slice: **Slice 6 = T-29 to T-33.** Covered: state machines with states, initial state, entry and exit actions, transitions with trigger and guard on the subject (the Snake model). Not done yet: the six further OMG examples (G-MVP.CORPUS), the goal acceptance of G-MVP.SNAKE.
- Prototype tests: PRT-12 (the pilot accepts the target form with `ref` to the subject; run accepted 2026-11-28, `prototype/runs/prt-12-snake-state-ref.sysml`, declared in `prototype-tests.yaml`, result recorded with fingerprint); PRT-05 (round 01 form) stays as history; the type check of the Python forms was the spike of T-29 (found: `@staticmethod` is needed, D-10; and a guard on a port member fails strict mypy, so the Snake model uses `key_in: attribute[str]`).
- Order of work: the protected checks of this slice are staged for the owner (IF-002 v4 and its contract check, red tests, golden file `snake.sysml`; test requirements TR-SL6-001..005); then `plan-baseline-slice6`. Installed by the owner on 2026-11-28 (`install-slice6.sh`, test requirements pasted by script); all of them are green with T-29..T-33. The tag marks the installed checks, as in slice 5. Two extra checks: `tests/unit/test_states_reader.py`, `tests/unit/test_behavior_scenarios.py` (TC-BEH-001..005).
- Branch: the work stayed on `goal/mvp` (decision of maldun 2026-11-28); the goal file of G-MVP.SNAKE still names `goal/mvp.snake`, to be settled before its acceptance.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-29 | REQ-LIB-022..024, the forms of REQ-SYN-006 | TC-LIB-022..024 | – |
| T-30 | IF-002 v4 types, REQ-SRD-047..050, 052, 053, 056 | TC-SRD-047..050, 052, 053, 056, IF-002 v4 checks | T-29 |
| T-31 | REQ-SRD-051, 054, 055, REQ-RDR-013 | TC-SRD-051, 054, 055, TC-RDR-013 | T-30 |
| T-32 | REQ-SWR-030..035, REQ-WRT-008 | TC-SWR-034..039, TC-WRT-008 | T-29 (IF-002 v4 types from T-30) |
| T-33 | REQ-BEH-001..006, REQ-REF-006, `examples/snake.pyoil` | TC-TRN-006, SMOKE-TRN-004 (stage 3) | T-31, T-32 |

## Tasks

### T-29: Names of the vocabulary for state machines
- Implements: REQ-LIB-022 to REQ-LIB-024, the forms of REQ-SYN-006
- Done 2026-11-28 (`cb6a229`). Spike result: strict mypy needs `@staticmethod` below each decorator (owner decision, D-10); a guard comparing a port with a string fails `comparison-overlap`.
- Touches: src/snakeoil/vocabulary.py, src/snakeoil/__init__.py, examples/snake.pyoil (first version)
- Notes: first a spike with strict mypy and ruff: a lambda trigger reading `g.key_in`, a guard function with an unannotated parameter, the class attributes `subject` and `initial`. If one fails, stop and come back to the owner.
- Demonstrator after this task: the Snake model passes the strict type check and ruff (OC-2).

### T-30: Reading machines, states, actions and transitions
- Done 2026-11-28 (`53e560c`, together with T-31).
- Implements: IF-002 v4 types in src/snakeoil/model.py, REQ-SRD-047 to REQ-SRD-050, REQ-SRD-052, REQ-SRD-053, REQ-SRD-056
- Touches: src/snakeoil/model.py, src/snakeoil/reader/ (a new module `states.py`, as `actions.py` was for slice 5)
- Demonstrator after this task: `read_model` on the Snake model shows the machine, the states and the transitions without guards.

### T-31: Reading guards and the state machine problems
- Done 2026-11-28 (`53e560c`).
- Implements: REQ-SRD-051, REQ-SRD-054, REQ-SRD-055, REQ-RDR-013
- Touches: src/snakeoil/reader/states.py, the constraint expression reader (reused for guards, OQ-9)
- Demonstrator after this task: the Snake model is read completely, with no problem.

### T-32: Writing the state definitions
- Done 2026-11-28 (`853d4c5`).
- Implements: REQ-SWR-030 to REQ-SWR-035, REQ-WRT-008
- Touches: src/snakeoil/writer/states.py, src/snakeoil/writer/names.py (collision check for machine members)
- Notes: built against hand-made models (stand-in of IF-002 v4), exact lines as in the scenarios; the guard text goes through the expression writer of the requirements writer.
- Demonstrator after this task: the hand-made Snake model is written equal to the golden file.

### T-33: Translate, Snake model, pilot
- Done 2026-11-28 (`853d4c5`): `translate` needed no change; the 13 large checks pass, including SMOKE-TRN-004.
- Implements: REQ-BEH-001 to REQ-BEH-006, REQ-REF-006
- Touches: src/snakeoil/translate.py (only if needed), examples/snake.pyoil (final), `docs/deviations.md` (if any)
- Demonstrator after this task: **slice 6 complete**: `translate` turns the Snake model into SysML that the real pilot accepts (OC-1, OC-2).
- Done when: all slice 6 tests green incl. stage 3, `status.md` rows `real`, current-state record updated; the goal check of G-MVP.SNAKE runs (`goal_check.py`)
- Feedback slice: Slice 6 (owner writes the Snake model in the language, VAL-001)

---

# Slice 7: corpus structure forms (G-MVP.CORPUS, OC-1 and OC-2 for OMG training lessons 02 to 05)

**Requirements:** nodes N-1 (LIB-025..029), N-2 (RDR-014), N-2.1 (SRD-059..070), N-3 (WRT-009), N-3.1 (SWR-037..043) and REQ-SYN-023..029, REQ-STR-021..027, REQ-REF-007   **Status:** Draft (planned 2026-11-29, nothing implemented)

Design sheet: `corpus-design.md` (decisions of maldun 2026-11-28 and 2026-11-29: two slices; forms `subsets("name")`, `redefines(Class.member)`, `Many[T, Literal[4]]`, `Ref[P]`, `@abstract`, bases for specialization; library imports A and B, settled in slice 8; deviation D-11 only for the anonymous redefinition and the order of `satisfy`). Scenarios: TC-LIB-025..029, TC-SRD-059..070, TC-RDR-014, TC-SWR-041..047 (renumbered from 037..043: slice 6 holds 037..040), TC-WRT-009, TC-TRN-007, TC-REF-007, SMOKE-TRN-005. Test requirements: TR-SL7-001..005 (proposal `test-requirements-slice7-proposal.md`); contract IF-002 v5 (proposal `if-002-v5-proposal.md`).

## Deployment and feedback (M51)
- Deploy command: `PYTHONPATH=src .venv/bin/python -m snakeoil translate examples/corpus_parts.pyoil -o /tmp/parts.sysml && PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check /tmp/parts.sysml`
- Feedback slice: **Slice 7 = T-34 to T-38.** Covered: attribute definitions with members, reference parts, abstract parts, specialization, multiplicity, subsetting, redefinition (training 02 to 05). Not done yet: training 01 and the requirement derivation example (slice 8), the goal acceptance of G-MVP.CORPUS.
- Prototype tests: PRT-13..17 (the pilot accepts the target forms, run and recorded 2026-11-29 with fingerprints, `prototype/runs/prt-13..17-*.sysml`).
- Staged red tests: `specs/snakeoil/staging/slice7/` (six test files, five goldens, `install-slice7.sh`); the four examples `examples/corpus_*.pyoil` are written already (free files, to be confirmed by the type check in T-34); 37 of the 39 tests are red today, the two others (a bad base, a bad multiplicity) were hardened to be red.
- Order of work: the owner pastes the test requirements and the contract v5, then installs the red acceptance tests of this slice (staged by the agent after the review batches), then `plan-baseline-slice7`; T-34 (spike) runs before any of it needs the tests.
- Free test to change in T-36: `tests/unit/test_verification_findings_slice2.py::test_f4_classes_the_reader_cannot_use_are_reported` expects an error for a class that derives from a part and for several bases; REQ-SRD-063 and REQ-SRD-064 replace both errors (a class with a bad base still reports).
- Branch: `goal/mvp`, as in slice 6.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-34 | REQ-LIB-025..028, the forms of REQ-SYN-023..029 | TC-LIB-025..028 | – |
| T-35 | IF-002 v5 types, REQ-SRD-059..062, 065, 066 | TC-SRD-059..062, 065, 066, IF-002 v5 checks | T-34 |
| T-36 | REQ-SRD-063, 064, 067..070, REQ-RDR-014 | TC-SRD-063, 064, 067..070, TC-RDR-014 | T-35 |
| T-37 | REQ-SWR-037..043, REQ-WRT-009 | TC-SWR-041..047, TC-WRT-009 | T-34 (IF-002 v5 types from T-35) |
| T-38 | REQ-STR-021..027, REQ-REF-007, REQ-LIB-029, the four examples | TC-TRN-007, TC-LIB-029, SMOKE-TRN-005 (stage 3) | T-36, T-37 |

## Tasks

### T-34: Names of the vocabulary for the structure forms
- Done 2026-11-29. Spike result: all forms pass strict mypy and ruff: `Ref` and `Many` are type aliases (`type Ref[P] = P`, `type Many[P, *Bounds] = P`, so an annotation is the part type itself, as for `Conjugate`), `abstract` is an identity decorator, `subsets(str)` and `redefines(object)` return `Any`; a redefinition with a more special type and several part bases are accepted. The four corpus examples and the TC-LIB-025..029 checks (run from the staging copy) are green; the fast suite stays at 470 passed.
- Implements: REQ-LIB-025 to REQ-LIB-028, the forms of REQ-SYN-023 to REQ-SYN-029
- Touches: src/snakeoil/vocabulary.py, src/snakeoil/__init__.py
- Notes: first a spike with strict mypy and ruff (the rest of TR-SL7-004): `Vehicle.eng` as the argument of `redefines`, a subclass that redefines a member with a more special type, `Many[T, Literal[4]]` with a value `= subsets("parts")`, several part bases. If one fails, stop and come back to maldun.
- Demonstrator after this task: a model with all the forms passes the strict type check and ruff (OC-2).

### T-35: Reading attribute members, reference parts, abstract and multiplicity
- Done 2026-11-29 in the code (model v5 types, reader); TC-SRD-059..062, 065 and the IF-002 v5 checks are green. Open for the owner: (1) the installed TC-SRD-066 is the half hardened version (it reads a member `c` that its source lacks); install the corrected file from `specs/snakeoil/staging/slice7/tests/acceptance/reader/test_read_structure_slice7.py`; (2) the old check `test_if_002_slice4.py::test_if_002_v2_new_types_have_the_documented_fields` pins `AttributeType` to `[name, line]`, which contradicts IF-002 v5 (`members`); change that line to `["name", "line", "members"]` (the slice 7 contract check requires it).
- Implements: IF-002 v5 types in src/snakeoil/model.py, REQ-SRD-059 to REQ-SRD-062, REQ-SRD-065, REQ-SRD-066
- Touches: src/snakeoil/model.py, src/snakeoil/reader/structure.py
- Demonstrator after this task: `read_model` shows the attribute definition members, the reference part, the abstract mark and the bounds of a part usage.

### T-36: Reading general types, subsets and redefines
- Done 2026-11-29 in the code: part classes are found transitively, the bases give `general_types`, `subsets` and `redefines` values are read and checked after all parts are read; the free test `test_f4_...` now uses `class B(A, int)` for the part-base error. All reader checks of slice 7 pass with the corrected staged file; **open for the owner:** the installed TC-SRD-067 uses `Many[Part]` (`Part` itself is no part class of the model, so the reader rightly reports it); reinstall with `reinstall-slice7.sh` (the staged file uses `Many[Engine]`).
- Implements: REQ-SRD-063, REQ-SRD-064, REQ-SRD-067 to REQ-SRD-070, REQ-RDR-014
- Touches: src/snakeoil/reader/structure.py (the error "derives from the part" goes), the free test named above
- Demonstrator after this task: the four corpus examples are read completely, with no problem.

### T-37: Writing the structure forms
- Done 2026-11-29 in the code (`writer/structure.py`: attribute definitions with members, `ref part`, `abstract`, `:>`, multiplicity, `subsets`, `redefines`). Decision: an empty part keeps `{ }` (TC-SWR-004 and two other old checks pin it), so the staged TC-SWR-043, TC-SWR-044, the goldens and the scenario text were changed from `;` to braces (the goldens are accepted by the real pilot again). All 39 staged checks of slice 7 pass, including translate (TC-TRN-007); the installed older copies still expect `;`: run `reinstall-slice7.sh` again.
- Implements: REQ-SWR-037 to REQ-SWR-043, REQ-WRT-009
- Touches: src/snakeoil/writer/structure.py, src/snakeoil/writer/names.py (collisions: a member named like the member it redefines is allowed, a duplicate is not)
- Notes: an empty part definition keeps its braces (`{` and `}`; TC-SWR-004 pins it, so the goldens and TC-SWR-043 follow it). Built against hand-made models (stand-in of IF-002 v5), exact lines as in the scenarios; the order of definitions must keep a general type before its special type only if the pilot needs it (PRT-14 shows the pilot accepts the other order).
- Demonstrator after this task: the hand-made models of training 02 to 05 are written equal to the golden files.

### T-38: Translate, corpus examples, pilot
- Done 2026-11-29: `translate` needed no change; the four examples (written at staging time) pass strict mypy and ruff, translate to the golden texts and the 17 large checks pass, including SMOKE-TRN-005 for all four. D-11 was entered earlier. Not verified independently yet.
- Implements: REQ-STR-021 to REQ-STR-027, REQ-REF-007, REQ-LIB-029
- Touches: examples/corpus_parts.pyoil, corpus_generalization.pyoil, corpus_subsetting.pyoil, corpus_redefinition.pyoil (original, shipped), src/snakeoil/translate.py (only if needed), `docs/deviations.md` (D-11)
- Demonstrator after this task: **slice 7 complete**: `translate` turns the four examples into SysML that the real pilot accepts (OC-1, OC-2).
- Done when: all slice 7 tests green incl. stage 3, `status.md` rows `real`, current-state record updated
- Feedback slice: Slice 7 (maldun writes a corpus example in the language, VAL-001)

---

---

# Amendment: prototype tests replace plausibility ratings (2026-11-19)

**Why:** The workflow skills changed (`plan-phase/references/prototype-tests.md`, blueprint M15/M46). Feasibility is no longer rated by a person; it is shown by running things. Every requirement and assumption is covered by a prototype test (`PRT-nn`, repeatable command, recorded result) or carries a waiver that a person decides. `req_plausibility.py` no longer exists in the skills.

**What changes for SnakeOIL**
- The deferred ratings of slices 2 and 3 are not needed. The accepted risk recorded for them is closed: the evidence is the runs of `translate` and the real pilot, which have worked.
- New file `specs/snakeoil/prototype-tests.yaml` (declaration, protected, installed by the owner): 6 tests (PRT-01..06) cover 100 of the 108 requirements and assumptions; 8 waivers are proposed (ENV-003, 004, 008, REP-002, CHK-009, 010, REF-003, ASM-001). A staged draft is in the session scratchpad; waivers show "TO BE CONFIRMED" until the owner decides them.
- New file `specs/snakeoil/prototype-results.yaml` (agent-written): one entry per test with outcome, hardware, date and source; fingerprints stored with `req_prototype_tests.py --fingerprint --update`. Run the checks once after the install and record the results; the runs of 2026-11-19 (thermostat translation accepted by the pilot; round 01 and 02 SysML accepted) are the first evidence.
- `plausibility.yaml` (slice 1 ratings) is kept as history, no longer maintained. The deny rule for it in `.claude/settings.json` stays; a rule for `prototype-tests.yaml` is to be added by the owner.
- Open items change: "rate plausibility of slices 2 and 3" is replaced by "install and confirm `prototype-tests.yaml`, then record results".
- Open: PRT-05 proves only that the SysML target form of the Snake state machine is accepted; reading the class and decorator form is a spike of slice 4. REQ-CHK-009, 010, REQ-REF-003 wait for the corpus slice.

**Status:** Proposed. Approval by the owner: pending.

---

# Slice 8: corpus packages (G-MVP.CORPUS, OC-1 and OC-2 for OMG training lesson 01)

**Requirements:** REQ-SYN-030..037, REQ-STR-028..034, REQ-REF-008 (system), N-1 (LIB-030..033), N-2 (RDR-015), N-2.1 (SRD-071..085), N-3 (WRT-010), N-3.1 (SWR-044..053)   **Status:** requirements drafted 2026-11-29 (Draft); scenarios, test requirements, IF-002 v6 proposal, red tests and the amendment for the docstring goldens still to do. Decisions and spike: `corpus-design.md`, "Slice 8 design".

Slice 9 (RequirementDerivationExample) follows on its own, as decided by maldun on 2026-11-29; its plan is the section "Slice 9" below.

## Task list (planned)
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-39 | vocabulary names, library stubs | type check and ruff of a model with all forms | – |
| T-40 | reader: imports, docstrings, aliases, comments, visibility | reader checks of slice 8 | T-39 |
| T-41 | writer and the three examples | writer checks, TC-TRN, pilot acceptance of the three examples | T-40 |

Next steps: requirements and scenarios (small review batches), test requirements, IF-002 v6 proposal, staged red tests, the examples, `plan-baseline-slice8`.

## Tasks (slice 8)

### T-39: Vocabulary names and library stubs
- Done 2026-11-29: `private`, `public`, `public_import`, `comment`, `doc` in `vocabulary.py`; `snakeoil.lib` with `isq` (TorqueValue) and `scalar_values` (Integer, Real, Boolean, String) and the table `LIBRARY_PACKAGES`. The three examples pass strict mypy and ruff. Finding: ruff (PLR0402) rejects `import snakeoil.lib.isq as isq`, so the examples use `from snakeoil.lib import isq`; REQ-SYN-031 and REQ-SRD-073 now accept both forms (text widened, Draft).
- Implements: REQ-LIB-030 to REQ-LIB-033
- Demonstrator after this task: a model with the package forms passes the strict type check and ruff (OC-2).

### T-40: Reading package forms
- Done 2026-11-29: IF-002 v6 types in `model.py`; `reader/packages.py` reads imports (both module forms and the from form), public_import, aliases, comments and doc calls; `structure.py` reads docstrings and `@private` / `@public`. All reader and contract checks of slice 8 are green; the old checks stay green. Free unit checks: `tests/unit/test_package_forms_reader.py`.
- Implements: REQ-RDR-015, REQ-SRD-071 to REQ-SRD-086
- Demonstrator after this task: `read_model` shows the imports, aliases, comments and documentation of the three examples.

### T-41: Writing package forms
- Done 2026-11-29 in the code: `writer/packages.py` and `writer/structure.py` write documentation, imports (public or private), visibility keywords, aliases with bodies, comments and qualified library types, in the order of REQ-SWR-053; aliases take part in the name collision check. All checks of slice 8 are green except TC-SWR-050 and TC-SWR-056 (wrong checks, corrected in A-19), and the goldens `lamp_structure` and `lamp_actions` and TC-RQT-003 wait for A-19. **Open for the owner:** run `staging/slice8/amend/install-corrections-a19.sh`.
- Implements: REQ-WRT-010, REQ-SWR-044 to REQ-SWR-053, REQ-STR-028 to REQ-STR-034
- Demonstrator after this task: `translate` turns the three package examples into SysML that matches the golden texts.

### T-42: Fixes for the slice 8 findings (A-20)
- Done 2026-11-30 / 2026-12-01 (`e57400b`, `6978b8a`; see `implementation-log.md`); re-verified by a fresh agent 2026-12-01 (`verification-report-a20-a21.md`).
- Planned 2026-11-30, after maldun installs A-20. The reader checks library members against the stubs, refuses taken comment names, names used before their definition, aliases as types, a dotted alias target, misused visibility on nested part classes and on one class twice, and the unsupported library import forms; it warns about strings that are no docstring, a second doc of an alias and foreign imports.
- Implements: REQ-SRD-073, 077, 078, 079, REQ-SRD-087 to REQ-SRD-094, REQ-SWR-047, 050, 054
- Green when: `tests/acceptance/reader/test_read_structure_a20.py` and `tests/acceptance/writer/test_write_structure_a20.py` pass with the whole suite, `-m large`, strict mypy and ruff
- Files: `src/snakeoil/reader/packages.py`, `src/snakeoil/reader/structure.py`, `src/snakeoil/lib/__init__.py` (member lookup); no change of IF-002
- Demonstrator after this task: a model with a wrong library member (`isq.Nope`) stops with an error at its line instead of producing text the pilot rejects.

### T-43: Documentation of all elements (A-21)
- Done 2026-11-30 / 2026-12-01 (`e57400b`, `6978b8a`; see `implementation-log.md`); re-verified by a fresh agent 2026-12-01 (`verification-report-a20-a21.md`).
- Planned 2026-11-30, after maldun installs A-21. The model gets IF-002 v7 (`doc` on UnitType, NestedPart, ActionDef, NestedAction, StateMachineDef, StateDef); the readers keep the docstrings; the writer puts a doc block first in each body and gives a unit type a body when it has documentation.
- Implements: REQ-SRD-080, REQ-SWR-049 (widened), IF-002 v7
- Green when: `test_read_structure_a21.py`, `test_write_structure_a21.py`, `test_if_002_v7.py` and the four changed golden comparisons pass with the whole suite, `-m large`, strict mypy and ruff
- Files: `src/snakeoil/model.py`, `src/snakeoil/reader/structure.py`, `reader/actions.py`, `reader/states.py`, `src/snakeoil/writer/structure.py`, `writer/actions.py`, `writer/states.py`; the unprotected unit test `tests/unit/test_behavior_scenarios.py` (TC-BEH-002 expects `ref` as the first line of the machine body; it comes after the doc block now)
- Demonstrator after this task: `examples/thermostat.pyoil`, `lamp_actions.pyoil` and `snake.pyoil` keep every docstring in the SysML text.

---

# Slice 9: requirement derivation (G-MVP.CORPUS, OC-1 and OC-2 for the OMG RequirementDerivationExample)

**Requirements:** REQ-SYN-038..042, REQ-STR-035..040, REQ-REF-009 (system), N-1 (LIB-034, 035), N-2 (RDR-016), N-2.1 (SRD-095..107), N-3 (WRT-011), N-3.1 (SWR-055..062)   **Status:** requirements drafted 2026-12-01 (Draft; planning, implementation and verification delegated to the agent by maldun, 2026-12-01). Design, forms and spike: `corpus-design.md`, "Slice 9 design". Scenarios: TC-LIB-034..035, TC-RDR-016, TC-SRD-100..112, TC-SWR-061..068, TC-WRT-011, TC-TRN-009, TC-REF-009, SMOKE-TRN-007. Test requirements: TR-SL9-001..005 (proposal `test-requirements-slice9-proposal.md`). Contract: IF-002 v8 (`staging/slice9/patch-if-002-v8.sh`). Prototype tests PRT-18 and PRT-19 (run, recorded; declaration proposed in `prototype/proposed-prototype-test-prt18.yaml`). Red tests, golden file and install script: `staging/slice9/`.

**Split check.** Five tasks, one risk (the least Python-like forms), settled by the spike of 2026-12-01 (strict mypy, ruff, the module runs, the target is accepted by the real pilot): keep as one slice.

**Deployment and feedback.** The current-state deployment is unchanged (`./dev` environment, `translate` from any commit); `deployment/current-state.md` and `prototype/status.md` are updated after T-48. Feedback slice: the end of the slice (a person writes a derivation model, VAL-001).

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-44 | vocabulary names, IF-002 v8 types in `model.py`, the example | the vocabulary checks, the contract checks and TC-LIB-035 | the install of the red checks |
| T-45 | reader: requirement and derivation definitions, part usages | TC-SRD-100..105 | T-44 |
| T-46 | reader: contexts (reference, satisfy, derivation usage) and the problems | TC-SRD-106..112, TC-RDR-016 | T-45 |
| T-47 | writer: all new elements, the import, the order | TC-SWR-061..068, TC-WRT-011 | T-44 |
| T-48 | translate, golden, pilot, docs | TC-TRN-009, SMOKE-TRN-007 (real pilot), the whole suite, `status.md`, `current-state.md` | T-46, T-47 |

## Tasks (slice 9)

### T-44: Vocabulary, model types and the example
- Done 2026-12-01 (see `implementation-log.md`).
- Implements: REQ-LIB-034, REQ-LIB-035, REQ-RDR-016 (contract part)
- Touches: `src/snakeoil/vocabulary.py`, `src/snakeoil/__init__.py`, `src/snakeoil/model.py` (apply `staging/slice9/model-v8.patch`), `examples/corpus_derivation.pyoil` (exists, original)
- Reuses: the vocabulary of slices 7 and 8 (`subsets`, `Many`, `abstract`)
- Demonstrator after this task: a model with the derivation forms passes strict mypy and ruff (OC-2).
- Done when: the checks of TC-LIB-034, 035 and the IF-002 v8 contract checks are green

### T-45: Reading definitions and usages
- Done 2026-12-01 (see `implementation-log.md`).
- Implements: REQ-SRD-095 to REQ-SRD-100
- Touches: `src/snakeoil/reader/structure.py` and a new `reader/derivations.py`
- Demonstrator after this task: `read_model` shows requirement definitions, derivation definitions and part usages.
- Done when: TC-SRD-100..105 green

### T-46: Reading contexts and problems
- Done 2026-12-01 (see `implementation-log.md`).
- Implements: REQ-SRD-101 to REQ-SRD-107, REQ-RDR-016
- Touches: `reader/derivations.py`, the taken-name set in `reader/packages.py`
- Demonstrator after this task: `read_model` reads the whole example without a problem.
- Done when: TC-SRD-106..112 and TC-RDR-016 green

### T-47: Writing derivation forms
- Done 2026-12-01 (see `implementation-log.md`).
- Implements: REQ-WRT-011, REQ-SWR-055 to REQ-SWR-062, REQ-STR-035 to REQ-STR-040
- Touches: a new `writer/derivations.py`, `writer/structure.py` (order, import, collisions)
- Demonstrator after this task: the hand-made model of the example is written as the golden text.
- Done when: TC-SWR-061..068 and TC-WRT-011 green

### T-48: Translate, pilot, documents
- Done 2026-12-01 (see `implementation-log.md`).
- Implements: REQ-REF-009 and the end-to-end part of REQ-STR-035 to REQ-STR-040
- Touches: `translate.py` (only if needed), `docs/deviations.md`, `prototype/status.md`, `deployment/current-state.md`, the log
- Demonstrator after this task: **slice 9 complete**: `translate` turns the derivation example into SysML that the real pilot accepts (OC-1, OC-2).
- Done when: all checks of slice 9 green incl. stage 3, the whole suite, ruff and strict mypy clean

### T-49: Fixes of A-22 (verification of G-MVP, F-1, F-2, F-8)
- Done 2026-12-05 (see `implementation-log.md`).
- Implements: REQ-SRD-108, REQ-SWR-014, REQ-REF-010
- Touches: `reader/structure.py`, `writer/names.py`, the two thermostat examples, unit tests
- Demonstrator after this task: a class without a base is reported; the derivation example keeps `r1_1`.
- Done when: TC-SRD-113, TC-TRN-010, TC-SWR-014 and TC-REF-010 green, whole suite green

### T-50: Fixes of A-24 (second verification of G-MVP, G-1)
- Done 2026-12-05 (see `implementation-log.md`).
- Implements: REQ-SRD-109 to 118, REQ-RQR-030 to 033
- Touches: `reader/structure.py`, `reader/states.py`, `reader/requirements.py`, `reader/actions.py`, `reader/source.py`, `tests/unit/test_lost_constructs.py`
- Demonstrator after this task: a model with a construct that is not read stops the translation with a message at its line.
- Done when: TC-SRD-114 to 123, TC-RQR-018, 032 to 035 and TC-TRN-011 green, whole suite green, stage 3 incl. `accept-pilot` green (a skipped or xfailed large check fails the step, `tools/no_skips.py`, A-26)

### T-51: Attribute forms of the class marks (A-25)
- Done 2026-12-05 (see `implementation-log.md`).
- Implements: REQ-SRD-119
- Touches: `reader/source.py`, `reader/states.py`
- Demonstrator after this task: `@snakeoil.private` on a part gives a private part definition again.
- Done when: TC-SRD-114 and TC-SRD-124 green, whole suite green, stage 3 green

---

# G-CONNECT.VALUE: values and ports connected (variants 1, 2 and the ports)

Sign with: M-x requirement-sign

**Requirements:** REQ-SYN-065..074, REQ-STR-044..046, REQ-DGN-031..040, 042..044 (system), N-1 (LIB-041, 042), N-2.1 (SRD-131..134), N-3.1 (SWR-068, 069); REQ-SRD-020 as changed by A-79.   **Status:** Draft

Red tests: TC-CON-001 to 025, tag `plan-baseline-connect-value`. Binding: `binding-map.md`. Design: variant B (`goals/G-CONNECT.VALUE/architecture-b.pyoil`), the connecting forms of the reader in `reader/connections.py`; IF-002 v11. Variant 3 and formulas in declared values are not in this plan; they are planned after G-BEHAVIOR.DEMAND is merged.

**Split check.** 31 requirements (the split signal is 25) and 8 tasks. Proposal: keep as one goal. All forms share one rule for ends and one reader module, and the parts already decided to be later (variant 3) are out.

**Models.** Sonnet for all tasks.

## Deployment and feedback (M51)
- Environment for the current-state deployment: the owner's machine, unchanged.
- Deploy command (works from any commit): `PYTHONPATH=src <venv>/bin/python -m snakeoil translate MODEL.pyoil -o OUT.sysml` (in a worktree `<venv>` is that of the main checkout). No new environment or deploy task.
- Refresh cadence: after every green task, by hand; record: `specs/snakeoil/deployment/current-state.md`.
- Feedback slices: **Slice 1 = T-64 to T-68** (every form translates; maldun writes a model of their own, then a relax checkpoint). **Slice 2 = T-69 to T-71** (the faults, examples).
- Living prototype (M46): none: no prototype was built, the goal is small; reuse map: none.
- Source of each fact (P26): the requirement files; `architecture.sysml` holds the written links.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-64 | bind, placeholder, values on members | TC-CON-006, 007, 009, 010, 023 | – |
| T-65 | bind of two values, end to end | TC-CON-001, 003, 024 | T-64 |
| T-66 | declared values | TC-CON-002, 012 | T-65 |
| T-67 | ends by class, connect through a member | TC-CON-004, 008, 013, 015 | T-66 |
| T-68 | own ports, the OMG statements | TC-CON-005, 011, 025 | T-65, T-67 |
| T-69 | faults of the ends | TC-CON-014, 016, 017, 021, 022 | T-68 |
| T-70 | types and directions | TC-CON-018, 019, 020 | T-68 |
| T-71 | examples, documents, all stages | all of TC-CON, all stages | T-69, T-70 |

A check can turn green before its task; it is listed where its requirement is finished. The tasks cut across the nodes on purpose, so that each one shows something.

## Tasks (G-CONNECT.VALUE)

Every task: protected material is not touched; a finding gets a unit test first; `format`, `lint`, `types`, `pyright`, `ty`, `constants`, `complexity` and `unit` are green; one commit by path; no `status.md` row (no prototype).

### T-64: The vocabulary and the values on members
- Implements: REQ-LIB-041, REQ-LIB-042, REQ-SYN-070, 071, 073, 074, REQ-DGN-040
- Tests to turn green: TC-CON-006, 007, 009, 010, 023
- Touches: `vocabulary.py`, `__init__.py`, `reader/structure.py`, new `reader/connections.py`
- Depends on: –
- Demonstrator after this task: `motor: Motor = Motor()` runs, passes the four checkers and translates; `motor: Motor = Gearbox()` is refused.
- Done when: listed tests green, all other tests unchanged
- Notes: the placeholder must leave the class-level `_Member` and the overlay as they are. Check what a member or class named `bind` does in a model that imports `bind`. maldun then runs `staging/connect-value/install.sh` (node of `connections.py`), and `node-borders` is green.

### T-65: Bind of two values
- Implements: REQ-SYN-065, 067, REQ-SRD-131, 133, 134, REQ-STR-044, REQ-SWR-068
- Tests to turn green: TC-CON-001, 003, 024
- Touches: `reader/connections.py`, `reader/structure.py`, `model.py` (`Binding` joins `Member`), `writer/structure.py`
- Depends on: T-64
- Demonstrator after this task: the drive translates to `bind motor.speed = gearbox.input_speed;`.
- Done when: listed tests green, others unchanged
- Notes: ends resolve against members declared before, inherited and imported ones included; unit tests for an imported member, the quoting of an end and the fields of IF-002 v11.

### T-66: Declared values
- Implements: REQ-SYN-066, REQ-SRD-132, REQ-STR-045, REQ-SWR-069
- Tests to turn green: TC-CON-002, 012 (stage 1 and 4)
- Touches: `reader/connections.py`, `reader/structure.py`, `writer/structure.py`
- Depends on: T-65
- Demonstrator after this task: a drive shows the speed of its motor as `attribute shown_speed : Real = motor.speed;`.
- Done when: listed tests green, others unchanged
- Notes: only a single value; a formula stays an error.

### T-67: Ends by class, connect through a part member
- Implements: REQ-SYN-068, 072, REQ-STR-046, REQ-DGN-032, REQ-SRD-020 (A-79)
- Tests to turn green: TC-CON-004, 008, 013, 015
- Touches: `reader/connections.py`, `reader/structure.py` (`interface_end`)
- Depends on: T-66
- Demonstrator after this task: a part defined on its own, used twice, is connected at exactly one of the two.
- Done when: listed tests green, TC-SRD-020, 023 and the F-6 tests unchanged
- Notes: one rule resolves the ends of `bind`, of declared values and of `connect`.

### T-68: Own ports and the OMG statements
- Implements: REQ-SYN-069
- Tests to turn green: TC-CON-005, 011 (stage 1 and 4), 025
- Touches: `reader/connections.py`
- Depends on: T-65, T-67
- Demonstrator after this task: **slice 1 complete**: a closed part hands its port on, and the four OMG statements come out as in the original.
- Done when: listed tests green, the pilot accepts without a warning
- Notes: TC-CON-025 needs `third_party/omg-examples`.

### T-69: Faults of the ends
- Implements: REQ-DGN-031, 033, 034, 038, 039
- Tests to turn green: TC-CON-014, 016, 017, 021, 022
- Touches: `reader/connections.py`, constants in `support/`
- Depends on: T-68
- Demonstrator after this task: a misspelt or missing end stops the run with its name, line and the value to add.
- Done when: listed tests green, others unchanged, each fault gives one message only

### T-70: Types and directions
- Implements: REQ-DGN-035, 036, 037
- Tests to turn green: TC-CON-018, 019, 020
- Touches: `reader/connections.py`
- Depends on: T-68
- Demonstrator after this task: a text bound to a number, and two ports of opposite direction, are refused. The pilot accepts the second without a warning.
- Done when: listed tests green, others unchanged
- Notes: unit types and general types, attribute definitions and imported types; no judging by mypy or the pilot (TR-CON-008).

### T-71: Examples, documents, all stages
- Implements: the measures HR-009 and HR-011 (examples in the repository)
- Tests to turn green: all TC-CON, the checks of the shipped examples, all stages incl. stage 4
- Touches: `examples/` (one original model of the forms), `README.md`, `docs/`, `CHANGELOG.md`, `deployment/current-state.md`
- Depends on: T-69, T-70
- Demonstrator after this task: **slice 2 complete**: the shipped example translates, is accepted by the pilot and passes the checkers.
- Done when: all stages green

## Open before the plan gate (maldun)
Done on 2026-12-25: items 1 to 4 and 6 (binding map, test code, approvals, waivers, VAL-005). Item 5 is decided. Open: 7.
1. Sign `binding-map.md` (three rows to decide). `Binding: fixed` is then written on those requirements.
2. Review the test code of TC-CON-001 to 025.
3. Approve the low-level requirements that become fixed (all eight are still Draft).
4. Prototype tests: none ran for these requirements. Proposal: waive them in `prototype-tests.yaml`, because the forms were tried against the checkers and the pilot on 2026-12-25 (goal record).
5. `goal_check.py`, shared requirements not frozen: **left until G-CONNECT.LINK is planned** (maldun, 2026-12-25, chat); 325 such errors are accepted until then. Freezing as in A-42 does not work: 80 of them are already `Frozen: G-MVP`, a requirement holds one value, and the others would all count as fixed (25 % to 68 %, dry run). The six rows of top-level items were removed from the Frozen table of G-CONNECT.
6. The goal's exit criterion still says `VAL-nnn`: a validation criterion is to be written (proposal: maldun states a drive with a reused part in a model of their own and reads the result).
7. Merge order: G-BEHAVIOR.DEMAND changes the same reader and `model.py`, `plan.md` and `binding-map.md`. Expect conflicts at the merge of the second of the two.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-25
