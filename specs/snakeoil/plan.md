# Plan: SnakeOIL, slice 1 (N-6 dev-environment, N-5 reference-check)

**Requirements:** specs/snakeoil/nodes/N-6-dev-environment/requirements.md, specs/snakeoil/nodes/N-5-reference-check/requirements.md   **Status:** Approved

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

**Requirements:** REQ-SYN-065..075, REQ-STR-044..046, REQ-DGN-031..040, 042..045 (system), N-1 (LIB-041, 042), N-2.1 (SRD-131..134), N-3.1 (SWR-068, 069); REQ-SRD-020 as changed by A-79.   **Status:** Draft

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

---

# Plan: G-BEHAVIOR.DEMAND (what a requirement demands is written in plain Python)

**Requirements:** the 70 requirements of the goal and IF-006; fixed ones in `binding-map.md`. **Tests:** `test-spec.md`, "Test cases of G-BEHAVIOR.DEMAND". **Reuse:** `prototype/reuse-map.md`; the prototype is merged (`fc1110f`). **Line of work:** `goal/behavior.demand`. **Model:** Sonnet. **Status:** Approved.

State at the plan (commit `556f722`): 1428 fast tests pass, 8 fail (TC-DGN-008 twice, TC-DGN-022 `not 5`, TC-DGN-023 twice, TC-DGN-024 twice, TC-RQR-004). `ruff format`, mypy, ty pass. Failing checks: `lint` (5 functions over complexity 8), `complexity` (4), `constants` (1: `SCALAR_TYPES`), `node-borders` (1: `reader/demand.py` is not listed in node N-2.2).

## Deployment and feedback (M51)
- Environment for the current-state deployment: maldun's machine (Python 3.12, rootless podman for the pilot), the repository's `.venv`.
- Deploy command (works from any commit): `PYTHONPATH=src .venv/bin/python -m snakeoil translate MODEL.pyoil -o MODEL.sysml`; in a worktree the interpreter is `../../../.venv/bin/python`.
- Refresh cadence: after every task, by checking out its commit; `bash specs/snakeoil/prototype/rounds/07/try/check.sh` shows the seven outcomes.
- Feedback slices: **Slice 1 = T-52 and T-53** (a demand is written in plain Python; SysML or a message comes out). Covered: OC-1 to OC-7. Not done in the slice: the cleanup of the writer (T-54).
- Relax checkpoint: after T-52 and after slice 1, maldun decides any fixed requirement that fails or costs too much, in one batch.

## Task list (G-BEHAVIOR.DEMAND)
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-52 | kept parts: REQ-LIB-036 to 039, IF-006, REQ-SRD-128 to 130, REQ-RDR-018 | TC-LIB-038, TC-LIB-039, TC-IFC-009, `node-borders` | – |
| T-53 | REQ-SYN-043 to 050, 061 to 063; REQ-DGN-008 to 012, 017 to 024; REQ-RQR-036 to 059 | the 8 red tests, `lint` and `complexity` for the reader | T-52 |
| T-54 | REQ-RQT-006 to 008, REQ-WRT-015, REQ-RQW-016 to 024 | all stages, pilot steps included | T-52 |
| T-55 | findings V-2 to V-6 and V-9 (names), amendment A-75 | the 12 red cases, a new unit test per finding, all stages | T-53, T-54 |
| T-56 | findings V-12 to V-14 of the second verification | a new unit test per finding, all stages | T-55 |
| T-57 | finding V-17 of the review of T-56 | the new unit tests, all stages | T-56 |
| T-58 | amendment A-77 (V-15, V-16) | the 5 red cases, the new unit tests, all stages | T-57 |
| T-59 | findings V-19 and V-20 of the review of T-58 | the new unit tests, all stages | T-58 |
| T-60 | amendment A-78 (V-18) | the 48 red cases, the new unit tests, all stages | T-59 |
| T-61 | findings V-21 and V-26 of the review of T-60 | the new unit tests, all stages | T-60 |
| T-62 | finding V-22, and `limits` in the overlay (log, T-61) | the new unit tests, all stages | T-61 |
| T-63 | finding V-23 (A-80) | the 2 red cases of TC-TRN-020, all stages | T-62, A-80 |
| T-72 | amendment A-81 (V-27, V-28, V-30), V-29 | the 6 red cases, the new unit tests, all stages | T-63, A-81 |
| T-73 | amendment A-82 (V-31) | the 4 red cases, the new unit tests, all stages | T-72, A-82 |
| T-74 | a version without the decorator (found in T-73) | the new unit tests, all stages | T-73 |
| T-75 | finding V-36 (report 7) | the new unit test, all stages | T-74 |

## Tasks

### T-52: Foundation slice
- Implements: REQ-LIB-036 to REQ-LIB-039, IF-006, REQ-SRD-128 to REQ-SRD-130, REQ-RDR-018
- Reuses: `vocabulary.py`, `__init__.py`, `model.py`, `reader/structure.py` (keep+tests), `rounds/07/try/`
- Work: list `src/snakeoil/reader/demand.py` under node N-2.2 in `decomposition.yaml` (protected: staged in `specs/snakeoil/staging/demand-borders/`, installed by maldun); run every stage of `stages.yaml`, the pilot steps included, with a `.venv` reachable from the worktree; record in `implementation-log.md` which fixed requirements fail or cost too much.
- Tests to turn green: TC-LIB-038, TC-LIB-039, TC-IFC-009 and the structure reader tests (green today)
- Touches: `implementation-log.md`, the staging folder
- Must not touch: protected material, `src`
- Depends on: –
- Demonstrator after this task: nothing new to try; it shows what of the prototype holds against the fixed set.
- Done when: `node-borders` green, the list of failing fixed requirements written

### T-53: Reading demands
- Implements: REQ-SYN-043 to 050 and 061 to 063, REQ-DGN-008 to 012 and 017 to 024, REQ-RQR-036 to 059
- Reuses: `reader/demand.py`, `reader/requirements.py`, `support/expressions.py` (adapt)
- Work: the missing `return True` names the requirement (DGN-008); `not` takes only `True` and `False` (SYN-063); a value named like the parameter and a version with another value type are errors (RQR-058, 059); a `for` loop before the final return is reported as the loop (DGN-009); the functions over the complexity limit are cut; the two copies of the search for version classes become one in `support/`. A unit test in `tests/unit/` comes before each fix.
- Tests to turn green: the 8 red tests
- Touches: `reader/`, `support/`, `tests/unit/`, `implementation-log.md`
- Must not touch: protected material, `writer/`, `model.py`
- Depends on: T-52
- Demonstrator after this task: the four wrong or missing messages above appear.
- Done when: whole suite green; `lint` and `complexity` report nothing in the reader and in `support/expressions.py`

### T-54: Writing demands
- Implements: REQ-RQT-006 to 008, REQ-WRT-015, REQ-RQW-016 to 024
- Reuses: `support/rendering.py`, `writer/requirements.py` (adapt)
- Work: `level` and `render` under the complexity limit; the scalar type names in `support/writer_constants.py`; no change of the output.
- Tests to turn green: none are red; the writer and translation tests stay green
- Touches: `support/rendering.py`, `support/writer_constants.py`, `writer/requirements.py`, `tests/unit/`, `implementation-log.md`
- Must not touch: protected material, `reader/`
- Depends on: T-52
- Demonstrator after this task: nothing new to try; the example results are byte for byte as before.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the results of all files of `examples/` unchanged

### T-55: Fix task after the verification
Approved by maldun in the chat (2026-12-24).

- Implements: REQ-SYN-046, REQ-RQR-039 (V-2); REQ-DGN-017, REQ-RQR-050 (V-3); REQ-DGN-009, REQ-RQR-046 (V-4); REQ-SRD-128 (V-5); REQ-SWR-015 (V-9, names); REQ-RQR-031, 034, 048, 060, 061, 062 (A-75); the code standard (V-6)
- Work, in this order. Each item: the failing test first, shown to fail on the code before its fix (P-5), then the fix.

| # | Item | Fix | Test that fails first |
|---|---|---|---|
| 1 | V-2: a version above its base vanishes | error at the version's class line, naming both: the base is written below it. A version above its base **without** its own decorator is dropped silently too (seen 2026-12-24, not in the report): `requirement_classes` in `support/source.py` finds it whatever the order, so the existing "needs its own requirement decorator" error reaches it | new, `tests/unit/`: both forms |
| 2 | V-3: no warning for `False` in a lambda | the lambda path of `constraint` fills `false_lines` | new, `tests/unit/` |
| 3 | V-4: a loop or `return` in an `if` reported as a missing `return True` | `no_final_true` looks into `if` and `else` bodies; `return True` there stays the missing return (TC-DGN-008) | new, `tests/unit/`: loop, `return` in `else` |
| 4 | V-5: `@snakeoil.unsafe` reported as "has no mark" | `check_function` takes the written form `snakeoil.unsafe` too. It fails only in a file without `import snakeoil` (seen 2026-12-24); with the import it is right today | new, `tests/unit/` |
| 5 | V-9, names: two definitions of one name written twice | `_Collisions.find` includes the requirement definitions; the error names the line of the later one | new, `tests/unit/`: two requirements; a requirement function and a part, both orders |
| 6 | A-75: extras on a requirement function (031, 034) | further decorators and arguments are errors, as on a class | `test_tc_rqr_033_...` (4), `test_tc_rqr_036_...[function]` (1) |
| 7 | A-75: a version with a further base (062) | error at the class line | `test_tc_dgn_027_...` (3) |
| 8 | A-75: a version with another subject (048) | error at its `subject = ...` line; the subject of the base repeated is fine | `test_tc_dgn_011_...` (1) |
| 9 | A-75: a value given twice (060) | error at the second one | `test_tc_dgn_025_...` (2) |
| 10 | A-75: a new value in a version (061) | warning, only when the version has no error | `test_tc_dgn_026_...` (1) |
| 11 | V-6: `_single_return` has no caller | removed | none (dead code) |

- Tests to turn green: the 12 red acceptance cases (run 2026-12-24: 12 fail in the three files of A-75) and the new unit tests
- Touches: `reader/requirements.py`, `reader/demand.py`, `reader/structure.py`, `support/source.py`, `writer/structure.py`, `tests/unit/`, `implementation-log.md`, `handover.md`
- Must not touch: protected material (a needed change is only staged), `model.py`
- Depends on: T-53, T-54
- Demonstrator after this task: the mistakes of V-2 to V-5, V-9 and A-75 give a message instead of silence or a wrong one.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the SysML text of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: Verify follows in fresh sessions. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-56: Fix task after the second verification
Approved by maldun in the chat (2026-12-24).

- Implements: REQ-SYN-046, REQ-RQR-039 (V-12); REQ-SWR-015 (V-13); REQ-SWR-015, REQ-RQR-051 (V-14); NFR-3 (V-12, V-13); Q-1 and Q-2 of the evidence
- Reproduced on the branch before any change (2026-12-24): V-12 gives exit 0 and no message, both forms of V-13 are still running after 10 s, V-14 gives the unfitting message.
- Work, in this order. Each item: the failing test first, shown to fail on the code before its fix, then the fix.

| # | Item | Fix | Test that fails first |
|---|---|---|---|
| 1 | V-13: `class Long(Long)`, or `Long`, `S(Long)`, `Long(S)`, never ends | the first requirement of a name is the base that a name stands for, in the reader (`read`) and in the writer (`by_name`); no chain of bases can then come back to itself, and the existing name error is printed | new, `tests/unit/test_demand_names.py`: `Long(Long)`; `Long`, `S(Long)`, `Long(S)`; the latter with a further version. The translator runs in a subprocess with a time limit of 60 s (no new dependency) |
| 2 | V-12: `class A(A)` with no `A` above it vanishes | `base_not_read` reports a base with no requirement class of that name **above** the version (the first line of each name, `>=`): "'A' is a version of itself: there is no requirement 'A' above it" | new, `tests/unit/`: `A(A)` alone; with its own subject and constraint; with a version `B(A)` |
| 3 | V-14: a part class and a requirement class of one name | `_read_node` asks for the decorator only of a class that has a requirement class as a base. With the part written **first** there is a second wrong message ("has a base that is no part class", not in the report): `_part_names` in `reader/structure.py` lets the class without a base overwrite the part; only classes with a base count there | new, `tests/unit/test_demand_names.py`: both orders, one error that names both |
| 4 | Q-1: six tests without an `Example:` line | the line of its own in each docstring | `test_doc_check.py` (reports 6 errors today) |
| 5 | Q-2: no V-1 test is marked REQ-SRD-127 | the marker on the V-1 test | none (a marker) |

- Not part of it: V-15, V-16.
- Touches: `reader/requirements.py`, `reader/structure.py`, `writer/requirements.py`, `tests/unit/`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`
- Depends on: T-55
- Demonstrator after this task: the mistakes of V-12 and V-13 give a message and the translator ends; V-14 names both definitions.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the SysML text and messages of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-57: Fix task after the review of T-56
Approved by maldun in the chat (2026-12-24).

- Implements: REQ-SYN-046, REQ-RQR-039, NFR-3 (V-17 of `verification-report-g-behavior-demand-3.md`)
- Reproduced on the branch before any change (2026-12-24): with a valid definition `X` of each of the eight kinds in item 1 above it, `X(X)` gives exit 0 and no message; so do the other forms of item 1.
- Cause: `reader.lines` holds the first line of a name over **all** top-level classes. `base_not_read` takes a class of another kind above the version for the base, and trusts it to report a problem that it does not have.
- Work, in this order: the failing tests first, shown to fail on the code before the fix, then the fix.

| # | Item | Fix | Test that fails first |
|---|---|---|---|
| 1 | A definition of another kind above: `Attribute`, a unit (`class X(float)`), `PortDef`, `Action`, `StateMachine`, `@usage`, `Requirement`, `Derivation` | `read_requirements` fills `reader.lines` only from classes with a requirement decorator or a requirement class as a base. No new message, no change in `base_not_read` | new, `tests/unit/test_demand_reading.py`, for each of the 8 kinds the 4 forms in the table below. Each definition above is valid alone, and the test asserts that, so no error of its own can hide the loss |
| 2 | A part above (`Part`, or derived from a part) | the same fix adds the right error at the requirement class. The unfitting one at the part ("'X' has a base that is no part class") stays | new, same file: `X(X)` below each of the two; asks only that the right error is there |

| Form below the definition `X` | Errors expected |
|---|---|
| `X(X)` | `X`: "is a version of itself" |
| `X(X)` with nothing but `pass` | the same |
| `V(X)`, then `X(X)` | `V`: "is written below it"; `X`: "is a version of itself" |
| `A(X)`, then `X(A)` | `A`: "is written below it". `X(A)` gets none: its base `A` has reported the problem |

- Not part of it: V-15, V-16; the unfitting error at the part (maldun's choice, see the report).
- Touches: `reader/requirements.py`, `tests/unit/test_demand_reading.py`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-56
- Demonstrator after this task: the input of V-17 gives an error at `class Setting(Setting)` and exit 1.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the SysML text, messages and exit codes of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-58: Unused local name and type parameters (A-77)
Approved by maldun in the chat (2026-12-24).

- Implements: REQ-DGN-028, REQ-RQR-063 (V-15); REQ-RQR-055 (V-16)
- State before any code change: A-77 is installed; 5 new acceptance cases are red (TC-DGN-028 four, TC-RQR-055 one).
- Work, in this order: the failing unit tests first, shown to fail on the code before the fix, then the fix.

| # | Item | Fix | Test that fails first |
|---|---|---|---|
| 1 | V-15: a local name that nothing reads | `BodyReader` (`reader/demand.py`) notes each local name that nothing in the constraint function reads; `reader/requirements.py` warns at its line, naming the name, for a class and a requirement function, and only when the requirement has no error | new, `tests/unit/test_demand_reading.py`: class and function; a name read only by an unused one; an unused name in a requirement with an error gives the error alone; `_` is warned |
| 2 | V-16: `def R[T](c: Clock)` is accepted | `requirement_function` reports type parameters as an error, in the words used for classes | new, same file: one error at the `def` line, nothing read |

- Message: "the local name 'late' is not used: is an assert missing?"
- Touches: `reader/demand.py`, `reader/requirements.py`, `tests/unit/test_demand_reading.py`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-57, A-77
- Demonstrator after this task: the V-15 input gives the warning, the V-16 input an error.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the SysML text, messages and exit codes of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-59: Fix task after the review of T-58
Approved by maldun in the chat (2026-12-25).

- Implements: REQ-DGN-028, REQ-RQR-063 (V-19); A-77, decision 4 (V-20), both of `verification-report-g-behavior-demand-4.md`
- Reproduced on the branch before any change (2026-12-25): the five inputs of V-19 give exit 0 and no message; those of V-20 give the error and the warning. **Not in the report:** the warning also appears beside errors of the structure reader (type parameters or `@private` on a requirement class).
- Work, in this order: the failing tests first, shown to fail on the code before the fix, then the fix.

| # | Item | Fix | Test that fails first |
|---|---|---|---|
| 1 | V-19: a name in an annotation or the decorator counts as read | `BodyReader.locals` (`reader/demand.py`) looks for reads only in the statements of the function, without the annotations of local names. Decorator, parameters and return annotation are not statements, so they fall out | new, `tests/unit/test_demand_reading.py`: local names `bool`, `Clock`, `requirement` (function), `late: late = ...`, and `other: late = ...` below `late` |
| 2 | V-20: the warning of an unused name beside an error | `reader/requirements.py` gives it only if no error is reported between the first decorator and the last line of the requirement, whichever reader reported it | new, same file: `@final` and a further argument, each on a class and a function; a class keyword; an unsupported statement in the class; type parameters and `@private` on a class |
| 3 | The same rule for REQ-RQR-050 (written `False`) and REQ-RQR-061 (new value in a version) (decided below) | the same check | new, same file: each warning beside `@final` and beside an unsupported statement |

- **Question for maldun:** shall the warnings of REQ-RQR-050 and REQ-RQR-061 follow V-20 too? Proposal: yes, both. Then one rule holds for all three, and the warning comes in the next run, after the repair of the error. For 061 T-55 (item 10) already says so. For 050 it is new: the approved texts of REQ-DGN-017 and REQ-RQR-050 name no exception, so the decision is recorded here and in the log.
  - Answer: yes, both (maldun, chat, 2026-12-25).
- Tried on a throwaway copy with items 1 to 3 (2026-12-25): all 1539 fast tests pass, all inputs above behave as wanted. The new unit tests are not written yet; format, types, complexity and the pilot were not run on it. The code is not kept.
- Stays as it is: the warning beside a name clash of two definitions (the writer finds it, after the reader); the warnings "has no constraint" and "this string is ignored" beside an error.
- Not part of it: V-18.
- Touches: `reader/demand.py`, `reader/requirements.py`, `tests/unit/test_demand_reading.py`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-58
- Demonstrator after this task: `bool = c.limit > 9.0` gives the warning; a requirement with `@final` and an unused name gives the error alone.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the SysML text, messages and exit codes of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-60: Limits of the translator (A-78)
Approved by maldun in the chat (2026-12-25).

- Implements: REQ-DGN-029, REQ-DGN-030, REQ-SYN-064, REQ-TRN-009 to 013, REQ-RQR-064, REQ-LIB-040
- Red on the branch before any change (2026-12-25): 48 of the 50 cases of A-78; the other 870 fast acceptance tests pass.
- Work, in this order: the failing unit tests first, then the code.

| # | Item | Work | Turns green |
|---|---|---|---|
| 1 | Library | `limits(*, max_parts=None, recursion=None)` in `vocabulary.py` and `__init__.py`; does nothing when run | TC-LIB-040 |
| 2 | Size of a constraint | `reader/demand.py` counts the parts, each shared expression once, so counting stays fast; error above the limit. It has to run before `is_false`, which walks the written-out expression too. The lambda form gets the same check | TC-DGN-029 |
| 3 | The call in the file | a new module (not `limits.py`: it would hide the function `snakeoil.limits`) reads the call right after the file is parsed, before its imports; `model_set.py` keeps the part limit per file and takes `recursion` only from the named file | TC-SYN-064, TC-DGN-030, part of TC-TRN-019 and 020 |
| 4 | Options | `translate.py`: `--max-parts`, `--recursion-limit`, usage text; the option goes before the file; the old recursion limit is put back in every case | TC-TRN-019, 020, 022 |
| 5 | Messages | recursion limit and parser told apart: the error of the parser is caught where the file is parsed | TC-TRN-020, 021 |
| 6 | Overlay | the plain model keeps the line: `limits` in `LANGUAGE_CALLS` and `UNSEEN_CALLS` (`overlay/constants.py`) | new unit test |

- New unit tests: the overlay keeps the line; `recursion` in an imported file has no effect (the gap named in A-78); a program that calls the translator with a deep model has its recursion limit back also after an error.
- Tried on a throwaway copy (2026-12-25): with items 1 to 6 all 1634 fast tests passed and `examples/` gave the same output; `constraint` in `reader/requirements.py` came to complexity 9, so it has to be cut. The code is not kept.
- Touches: `vocabulary.py`, `__init__.py`, `constants.py`, `translate.py`, `model_set.py`, the new module, `reader/demand.py`, `reader/requirements.py`, `overlay/constants.py`, `tests/unit/`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-59, A-78 installed
- Demonstrator after this task: 23 doubling names end with a clear error instead of hanging; `so.limits(max_parts=20000)` or `--max-parts 20000` changes the limit.
- Done when: all stages of `stages.yaml` green, the pilot steps included; the SysML text, messages and exit codes of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-25

### T-61: Fix task after the review of T-60
Approved by maldun in the chat (2026-12-25).

- Implements: REQ-DGN-030, REQ-SYN-064 (V-21); tests for REQ-DGN-029, REQ-RQR-064 (V-26 and the lambda at the limit), all of `verification-report-g-behavior-demand-5.md`
- Reproduced on the branch before any change (2026-12-25): exit 1 with "'limits' must stand at the top level" for both models of V-21, for a local `def limits` in a function beside `from snakeoil import limits`, and for a module-level `def limits` below that import.
- Cause: `_names` (`file_limits.py`) takes every call of the imported name in the whole file, whatever the name means at the place of the call.
- Work, in this order: the failing tests first, shown to fail on the code before the fix, then the fix.

| # | Item | Fix | Test |
|---|---|---|---|
| 1 | V-21: a call of something else named `limits` | A call is one of `snakeoil.limits` only if its first name (`limits`, `so`) still means the import at that place (rule below) | new, `tests/unit/test_limits.py`, failing first: own `limits` below a star import; a parameter `so`; a parameter `limits`; own `limits` beside `from snakeoil import limits`, at the top level and inside a function |
| 2 | Counter cases of V-21: the real call stays checked | none | same file, passing before and after: wrong value, wrong place, second call, call inside a function, a lambda and a class body; `limits`, `so.limits` and another alias; a call above the own definition; the import again below the own definition |
| 3 | V-26: the condition of an `if` counts | none, the code is right | same file: a small model (13 doubling names, about 16000 parts) with the last name only in the condition. It passes at once; shown to fail on a throwaway copy with `self.grow(demanded)`. It cannot hang: without the count it is translated in full |
| 4 | A lambda at the limit | none, the code is right | same file: a lambda with exactly 10000 parts is allowed, 10001 is an error. Shown to fail on a throwaway copy with `>=` in place of `>`, and with the limit one higher |

- Rule of item 1, as Python resolves names:
  - In a function or lambda, the name is something else if it is a parameter or is bound anywhere in that function or an enclosing one (assignment, `def`, `class`, import, loop, `with`), unless declared `global`.
  - In a class body the same holds for that body only, not for the functions in it.
  - At the top level the order counts: an own binding ends the meaning from there on, the import of `snakeoil` gives it back.
  - In a function, a name of the file means what the last top-level binding says, since the function runs later.
  - An import of `snakeoil` inside a function or class is left as before.
- Stays as it is: `from other import *` does not end the meaning, because the translator does not know what it brings; a wrong call below it is an error as before.
- Not part of it: V-22 to V-25.
- Touches: `file_limits.py` (the rule in a new module if the complexity or size needs it), `tests/unit/test_limits.py`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`, `reader/demand.py` (only on the throwaway copy)
- Depends on: T-60
- Demonstrator after this task: a model with its own `limits` below `from snakeoil import *` is translated; `limits(max_parts=0)` of the library is still an error.
- Done when: all stages of `stages.yaml` green, `smoke` on its own; the SysML text, messages and exit codes of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-62: A setting twice, and `limits` in the overlay
Approved by maldun in the chat (2026-12-25).

- Implements: REQ-DGN-030 (V-22 of `verification-report-g-behavior-demand-5.md`); A-78 with T-60, item 6, and REQ-SYN-064 (the overlay, found in T-61)
- Reproduced on the branch before any change (2026-12-25): `so.limits(max_parts=0, max_parts=20000)` gives exit 0 (report 5). In the overlay, building code that calls an own `limits` is refused (log, T-61). Building code that calls `so.limits(...)`, directly or in a helper function, gives exit 0 and a plain model without the call, although the translator refuses the same file.
- Cause: V-22: `_settings` (`file_limits.py`) collects the settings by name, so the last one counts. Overlay: `_unseen` (`overlay/run.py`) knows a call only by a plain name: it takes every `limits` for the library's and sees no `so.limits`.
- Work, in this order: the failing tests first, shown to fail on the code before the fix, then the fix.

| # | Item | Fix | Test that fails first |
|---|---|---|---|
| 1 | V-22: a setting twice in one call | an error of `limits` at the line of the call, saying that each setting stands once | new, `tests/unit/test_limits.py`: `max_parts` twice with a wrong first value and with two allowed values, `recursion` twice |
| 2 | Overlay: an own `limits` in building code | `_unseen` takes the calls of `library_calls` (T-61) instead of the name `limits` | new, same file: own function, parameter `so` |
| 3 | Overlay: the library's `limits` in building code is not seen | the same change | same file: `so.limits` directly and in a helper function; counter case, passing before and after: `limits` imported by name is refused |

- Read with "stands twice" of REQ-DGN-030, which means the call: V-22 falls under "anything but allowed whole numbers". The amendment for V-23 to V-25 can say "a setting twice" in the text.
- Stays as it is: `comment`, `doc` and `public_import` are still matched by name in the overlay. From the code, not probed: the same two mistakes are possible there, older than A-78.
- Not part of it: V-23 to V-25.
- Touches: `file_limits.py`, `overlay/run.py`, `overlay/constants.py`, `tests/unit/test_limits.py`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-61
- Demonstrator after this task: `so.limits(max_parts=0, max_parts=20000)` is an error; the overlay translates a model that calls its own `limits` while building, and refuses `so.limits` there.
- Done when: all stages of `stages.yaml` green, `smoke` on its own; the SysML text, messages and exit codes of all files in `examples/` the same as before the first code change; results in `implementation-log.md` and `handover.md`. No verification here: a review of this commit follows in a fresh session. Commit only when maldun asks, by path.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-63: The file that is too deep (V-23)
Ordered by maldun in the chat ("fix V-23", 2026-12-25).

- Implements: REQ-TRN-011 as changed by A-80
- Cause: the one handler of `RecursionError` (`translate.py`) knew only the translated file.
- Work: the limit is caught where the file is known: while loading (the file that is being read) and while writing. For an imported file the message also says that `limits(recursion=N)` counts in the translated file.
- Tests: the two red cases of `tests/acceptance/translate/test_translate_limits_a80.py` (one fails while loading, one while writing), written and shown red with A-80.
- Touches: `translate.py`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-62, A-80
- Demonstrator after this task: a too deeply nested imported file is named in the message.
- Done when: all stages of `stages.yaml` green; the SysML text, messages and exit codes of all files in `examples/` unchanged.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-72: Only a top-level call sets limits
Ordered by maldun in the chat (2026-12-25), after A-81 was signed.

**State (2026-12-25):** done, not committed; all 15 stages green on the dirty tree. One addition to the table below: a helper with the call that a kept statement runs is refused too (log, T-72).

The numbers T-64 to T-71 are used on `goal/connect.value`.

- Implements: REQ-DGN-030, REQ-SYN-064 and REQ-DGN-026 as changed by A-81; REQ-TRN-010 (V-27)
- Cause (V-27): `library_calls` (`limits_calls.py`) walks every expression by recursion, before the recursion limit of the file is set.
- Work, in this order: the unit tests of `staging/a81/drafts/test_limits_a81.py` move to `tests/unit/` and are shown red with the protected cases; then the fix.

| # | Item | Fix | Test (drafts, `test_limits_a81.py`) |
|---|---|---|---|
| 1 | V-27, translator; the new rule | `limits_calls.py`: only top-level calls (`settings_calls`); the walk through scopes goes | protected, `test_translate_limits_a81.py`, red |
| 2 | V-27, overlay | before the run, the recursion limit of the file's top-level call | the sum of 1000 terms, red |
| 3 | A call in building code, or computed away in a rule | watch `snakeoil.limits` with `sys.monitoring`; refuse (decisions 3 and 4) | the computed call, red |
| 4 | A tool number that is already taken, also with `--pdb` | first free of 4, 3, 5, 2, 1, 0 (`overlay/constants.py`); none: refuse. Numbers held by the model: its own error | preferred number taken (green before the fix, a guard); none free (red); model takes all, plain and `--pdb` (red) |
| 5 | A left-out call that never ran | warning in `overlay/plain.py` (decision 5) | three cases red, one counter case |
| 6 | A too deep rule keeps its message and exit code 2 (decision 7) | a `RecursionError` while a rule is read passes `execute` unwrapped | the deep lambda (green before the fix, a guard) |
| 7 | Tests that check nothing or the old rule | `tests/unit/test_limits.py`: remove the 7 failing and the 10 needless cases listed in A-81 | – |

- Touches: `limits_calls.py`, `file_limits.py`, `overlay/run.py`, `overlay/plain.py`, `overlay/constants.py`, `tests/unit/`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-63, A-81 signed and installed
- Demonstrator after this task: a model with a sum of 1000 terms and `limits(recursion=20000)` is translated; a `limits` inside a function is no error of `limits`.
- Done when: all stages of `stages.yaml` green; the SysML text, messages and exit codes of all files in `examples/` unchanged.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-73: The overlay refuses a requirement that it cannot write, and names it
Ordered by maldun in the chat (2026-12-25), after A-82 was signed.

**State (2026-12-25):** done, not committed; all 15 stages green on the dirty tree. Beyond the table below: a requirement class inside a class that is not copied is refused too, and `overlay/emit.py` is touched to pass the name on (log, T-73).

- Finding: V-31 of `verification-report-g-behavior-demand-6.md`. `@requirement(id="R1") def r(c: Clock) -> bool: ...`: the overlay ends with exit code 0 and "wrote ...", and the plain model has no R1; with and without building code. A method `constraint`, with or without values, and a version of it are refused with a `RuleError` that gives the line but does not name the requirement.
- Implements: REQ-DGN-041 (A-82, with its three decisions), TC-DGN-041
- Cause: `_read` (`overlay/run.py`) reads rules of classes only (`"constraint" not in vars(cls)`), and a `def` statement is not copied.
- Work: the failing unit tests first, shown red together with the 4 red cases of `tests/acceptance/translate/test_overlay_requirement_a82.py`, then the fix. Only functions of the named file: an imported file is not rewritten. Full support is later work of G-OVERLAY (A-71 notes it).

| # | Item | Test |
|---|---|---|
| 1 | a requirement function is an error that names the function and the line of its `def`; exit code 1, no file | protected, red: function, with and without building code |
| 2 | every refusal of a rule starts with "requirement 'Name':"; the line stays as it is | protected, red: method with a value, version; a unit test for a method without values and for a refused lambda |
| 3 | counter cases, passing before and after | protected: a class with a lambda, a requirement function in an imported file |

- After it, a model with a requirement function cannot go through the overlay at all, also one that needs no building code; the translator still takes it.
- Touches: `overlay/run.py`, if needed `overlay/rules.py` and `overlay/constants.py`, `tests/unit/`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-72, A-82 signed and installed
- Demonstrator after this task: the overlay refuses a model with a requirement function instead of losing it.
- Done when: all stages of `stages.yaml` green; `examples/` unchanged with the translator and the overlay.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-74: The overlay refuses a version without the decorator
Ordered by maldun in the chat (2026-12-25).

- Finding (T-73): a class that derives from a requirement class but has no `@requirement(...)` is left out of the plain model, exit code 0, no message. The translator reports such a class with "has no id", so the overlay hides a mistake that is easy to make.
- Implements: REQ-DGN-041 (A-82)
- Work: the failing unit tests first, then the fix: an error that names the class and its line and says that the decorator is missing; no file. Counter cases, passing before and after: a version with the decorator, a class that is no requirement, such a class in an imported file.
- Not part of it, left to G-OVERLAY: a requirement function that an imported file marks when the named file calls it; `requirement(...)` of the named file on something of an imported file.
- Touches: `overlay/run.py`, `overlay/constants.py`, `tests/unit/`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-73
- Demonstrator after this task: the overlay refuses a version whose decorator was forgotten.
- Done when: all stages of `stages.yaml` green; `examples/` unchanged with the translator and the overlay.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

### T-75: Long chains of versions are fast again
Ordered by maldun in the chat (2026-12-25).

- Finding (V-36, report 7): since T-74 the overlay follows all versions below every requirement again after each statement. A chain of 400 versions takes 20.9 s instead of 1.1 s.
- Implements: REQ-DGN-041 (A-82), no change of behavior
- Work: the failing unit test first, then the fix: a class that is marked itself is not followed a second time.
- Not part of it: the other overlay findings of report 7, moved to `goals/G-OVERLAY/goal.md`.
- Touches: `overlay/run.py`, `tests/unit/`, `goals/G-OVERLAY/goal.md`, `plan.md`, `implementation-log.md`, `handover.md`
- Must not touch: protected material, `model.py`, `writer/`
- Depends on: T-74
- Demonstrator after this task: a chain of 400 versions is written in about a second.
- Done when: all stages of `stages.yaml` green; `examples/` unchanged with the overlay.

- Approved by: Mal'Dun Finsterschreck
- Date: 2026-12-26

## Tasks of variant 3 (A-88, G-CONNECT.VALUE)

| Task | What | Green when | Depends on |
|---|---|---|---|
| T-76 | the names `assert_constraint` and `Expression` | the Python run and the tools of TC-CON-031 | A-88 |
| T-77 | a relation as a lambda: model (IF-002 v12), reader, writer | TC-CON-032, TC-CON-033, IF-002 v12 | T-76 |
| T-78 | a formula at a declaration with the check of types | TC-CON-034, TC-CON-035 | T-77 |
| T-79 | the longer form | TC-CON-031 | T-77 |
| T-80 | faults of place and shape, the overlay | TC-CON-036, TC-CON-037 | T-78, T-79 |
| T-81 | example, the OMG statements, documents, all stages | TC-CON-038, all stages | T-80 |

- Design: the statements of the longer form are read by `BodyReader` (`reader/demand.py`, N-2.2); N-2 wires it into the structure reader, which does not import its sibling. The writer renders expressions with `support/rendering.py`, the paths from the part.
- Demonstrator: after T-77 a ratio between two speeds is written; after T-78 a value from a formula; after T-81 the OMG statements.
- Approved by:
- Date:

## Tasks of A-89 (G-CONNECT.VALUE)

| Task | What | Green when | Depends on |
|---|---|---|---|
| T-82 | kinds of formulas, relations that are constantly true or false | TC-CON-039, TC-DGN-051 | A-89 |
| T-83 | the docstring of a relation (IF-002 v13) | TC-CON-040, IF-002 v13, all stages | T-82 |
- Approved by:
- Date:

---

# Plan: G-IMPORT.PAIR (a model uses definitions of another file in its folder)

Sign with: M-x requirement-sign

**Requirements:** REQ-IMP-001 to 025 (system); REQ-SRD-093 as changed by A-90. No new low-level requirement, no change of an interface (`model.py`, IF-002).   **Status:** Draft

Red tests: TC-IMP-001 to 027, installed with `feda6f7`. Binding: `binding-map.md`. Reuse: `prototype/reuse-map-import-pair.md`. Decisions for the gate: `goals/G-IMPORT.PAIR/plan-gate-proposals.md`.

**Where it stands.** The code of prototype round 04 is already on this branch and meets most of the goal. This plan finishes it: 4 of 25 requirements are not met.

**Foundation slice.** Done before this plan: the kept parts are in, and the whole fixed test set ran against them (2026-12-27, 2121 passed, 9 failed). Not met: REQ-IMP-014, 018, 019, 025. **Relax checkpoint:** the agent proposes to relax none of them; a throwaway fix met all four, up to two messages (T-85).

**Split check.** 25 requirements, 4 tasks. Proposal: keep as one goal.

**Models.** Sonnet for all tasks.

## Deployment and feedback (M51)
- Environment for the current-state deployment: the owner's machine, unchanged.
- Deploy command (works from any commit): `PYTHONPATH=src <venv>/bin/python -m snakeoil translate examples/import_pair/singly/car.pyoil -o /tmp/pair/car.sysml` (the folder must exist; in a worktree `<venv>` is that of the main checkout). No new environment or deploy task.
- Refresh cadence: after T-86 and T-87, by hand; record: `specs/snakeoil/deployment/current-state.md`.
- Feedback slices: **one slice, T-84 to T-86**: after it every import form and every fault behaves as required, and maldun can try VAL-006. T-87 adds the guide.
- Living prototype (M46): round 04 (`prototype/rounds/04/`), already part of the product code.
- Source of each fact (P26): the requirement files; `architecture.sysml` holds the written links.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-84 | forms that come later | TC-IMP-014 | – |
| T-85 | names a file has not imported | TC-IMP-027 | T-84 |
| T-86 | `redefines` across files (FB-01) | TC-IMP-018, 019, 026 | T-85 |
| T-87 | guide, record, all stages | all of TC-IMP, all stages | T-86 |

## Tasks (G-IMPORT.PAIR)

Every task: protected material is not touched; a finding gets a unit test first; the tests that are green stay green; `format`, `lint`, `types`, `pyright`, `ty`, `constants`, `complexity`, `node-borders` and `unit` are green; one commit by path; an entry in `implementation-log.md`.

### T-84: Forms that come later say so
- Implements: REQ-IMP-014
- Reuses: `model_set.py` (keep+tests)
- Tests to turn green: TC-IMP-014 (4 forms)
- Touches: `model_set.py`, `support/imports.py` (docstring only), `tests/unit/test_import_pair_round04.py`
- Depends on: –
- Demonstrator after this task: `from engine import *`, `as`, a dotted and a relative import each say "not supported yet" and what to write instead.
- Done when: listed tests green, all others unchanged
- Notes: the module docstrings no longer say "prototype round 04"; the unit tests get their docstrings and comments (`test_doc_check.py`).

### T-85: A definition has to be imported to be named
- Implements: REQ-IMP-025
- Reuses: `support/imports.py` (adapt)
- Tests to turn green: TC-IMP-027 (parameter, requirement subject, machine subject)
- Touches: `support/imports.py`, `reader/requirements.py`, `reader/states.py`, `reader/structure.py` (hands the names to the state reader)
- Depends on: T-84
- Demonstrator after this task: with only `from cars import Car`, `def r(e: Engine)` is refused at its line; `c.engine.power` still works.
- Done when: listed tests green, all others unchanged
- Notes: `FileImports` tells apart the parts a file may name (its own and `names`) and those that are only reachable (`parts`, for paths and general types). All three messages name `'Engine'`. The error of the machine moves from its class to the line of `subject`; it goes on naming the machine (N-2.3). The two readers stay siblings that do not import each other.

### T-86: `redefines` compares definitions, not names
- Implements: REQ-IMP-018, REQ-IMP-019; resolves FB-01
- Reuses: `support/inheritance.py` (`Hierarchy`, from G-CONNECT)
- Tests to turn green: TC-IMP-018, TC-IMP-019, TC-IMP-026 (set `redefined`, real pilot)
- Touches: `reader/structure.py`, `support/inheritance.py`
- Depends on: T-85
- Demonstrator after this task: the wrong model of FB-01 is refused at the line of `eng`; the valid one with two classes `Mid` translates, and the pilot accepts it.
- Done when: listed tests green, all others unchanged
- Notes: the walk over bare names in `redefinable` goes; the class named in `redefines` must be one of the definitions above the owner. Do not mix with FB-04 (a member declared again), which is not part of this goal.

### T-87: Guide, record, all stages
- Implements: documentation; no new behavior
- Tests to turn green: all of TC-IMP, all stages of `stages.yaml`
- Touches: new `docs/imports.md`, `README.md` (a link), `deployment/current-state.md`, `feedback/FB-01.md` (what was done), `handover.md`
- Depends on: T-86
- Demonstrator after this task: a reader who only has the guide writes two files, translates them and checks them together (VAL-006).
- Done when: all stages green; every example of the guide translates and passes `mypy --strict`; the pilot accepts the results together
- Notes: the guide says what can be imported, where files are looked for, what `-o` writes, that a result of the same name is replaced, `check --together`, the faults, and what does not work yet. Known limit to state there: if the disk is full in the middle, results already written stay.

## Not part of this plan
- `import *`, `as` (G-IMPORT.HIDING), dotted and relative imports (G-IMPORT.PACKAGES), names through a module and `import os` (G-OVERLAY.PLAIN), FB-04.
- `bind` over two levels (`box.drive.speed`): refused today, no requirement; found while writing TC-IMP-021.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-27

---

# Plan: G-CONNECT.LINK (values are passed on or linked)

**Requirements:** REQ-SYN-080 to 090, REQ-STR-051 to 058, REQ-DGN-056 to 070 (system, `Binding: fixed`); N-1 REQ-LIB-044 to 047, N-2.1 REQ-SRD-139 to 145, N-3.1 REQ-SWR-073 to 078 (open drafts); REQ-SRD-020 and REQ-LIB-016 as changed by A-99 (proposed); the frozen REQ-SYN-067, 068, 070 and REQ-DGN-031 to 033 as they are. HR-022 to HR-029 (Draft).   **Status:** Draft

**Tests:** `test-spec.md`, "Test cases of G-CONNECT.LINK", TC-CON-041 to 069; test requirements TR-CON-015 to 025. The test code and the test requirements are staged in `staging/connect-link/` (protected paths); maldun installs them with `bash specs/snakeoil/staging/connect-link/install.sh` from the root of this worktree, then commits by path; tag `plan-baseline-connect-link` on that commit.

**Red run (2026-12-28, on `1119f6c` plus the staged tests, scratch copy):** 70 of 82 fail, each for a missing form (unsupported annotation `Param` in a part, unsupported base class `Connection`/`Interface`, no annotation for the arrow or the flow, `connect` refuses values, `Connection` missing from the library). 12 pass already and are correct today: six models run as Python (TC-CON-050) and five pass the four checkers (TC-CON-051) because their forms use only names that exist; the control of TC-CON-051 (the arrow between values is reported) passes. TC-CON-053 (stage 4, pilot) fails at the translation. The checks of the vocabulary (TC-CON-050 to 052) pass against the spike library of question 7 (`Param` a type alias, `Connection` and `Interface` with `dataclass_transform`, `>>` on ports), and with it TC-CON-001 to 010 and TC-LIB-016, 019, 020 stay green.

**Decided in Plan (maldun, 2026-12-28, chat):** question 7: `Param[D, T]` is T for the type checkers, every formula may use a directed attribute, a flow between values is written `flow(source, target)` and the arrow stays between ports; a flow with only one directed end warns like one without a direction; VAL-007 of its own, in the shape of VAL-005; a definition has exactly two ends. Question 10 needs nothing new: the values of HR-007 keep OC-5 without an exception for variants 4 to 9 (tried with all four checkers).

**Interface:** IF-002 v15 (v14 is G-REDEFINE's): the structure model gets a direction on an attribute, a flow, a connection between values, a definition with two ends and a usage of a definition. The field names are T-96's choice; the contract test of v15 is written outside the implementing session after G-REDEFINE is merged (open item 6).

**Split check.** 51 requirements (the signal is 25) and 10 tasks (the signal is 8). Proposal: keep as one goal, as maldun decided at the split check of the goal (2026-12-24): every form shares the rule for ends and the reader module of VALUE, and the two feedback slices are the natural cut (forms first, faults second). If a cut is wanted, it runs between the values (variants 4 to 7, T-95 to T-99) and the ports (variants 8, 9, T-100, T-101).

**Models.** Sonnet for all tasks.

## Deployment and feedback (M51)
- Environment for the current-state deployment: the owner's machine, unchanged.
- Deploy command (works from any commit): `PYTHONPATH=src <venv>/bin/python -m snakeoil translate MODEL.pyoil -o OUT.sysml` (in a worktree `<venv>` is that of the main checkout). No new environment or deploy task.
- Refresh cadence: after every green task, by hand; record: `specs/snakeoil/deployment/current-state.md`.
- Feedback slices: **Slice 1 = T-95 to T-101** (every variant translates, runs and passes the checkers; maldun can write a model of their own; relax checkpoint). **Slice 2 = T-102 to T-104** (the faults, the example, the pilot).
- Living prototype (M46): none: no prototype was built; the spike of question 7 (scratch, not kept) stands in for the library part. Reuse map: none.
- Source of each fact (P26): the requirement files; `architecture.sysml` holds the written links.

## Task list
| Task | Implements | Green when | Depends on |
|---|---|---|---|
| T-95 | the vocabulary | TC-CON-050, 051, 052 | G-REDEFINE merged |
| T-96 | directed attributes | TC-CON-041, 042 | T-95 |
| T-97 | flows between values | TC-CON-043, 044 | T-96 |
| T-98 | connections between values (A-99) | TC-CON-045 | T-96 |
| T-99 | connections of a defined kind | TC-CON-046 | T-98 |
| T-100 | interfaces of a defined kind | TC-CON-048 | T-99 |
| T-101 | the arrow between ports, ends by class, Flashlight | TC-CON-047, 049, 054 | T-97, T-100 |
| T-102 | faults of directions | TC-CON-055 to 058 | T-101 |
| T-103 | faults of ends and definitions | TC-CON-059 to 069 | T-101 |
| T-104 | examples, documents, pilot, all stages | all of TC-CON, TC-CON-053, all stages | T-102, T-103 |

## Tasks (G-CONNECT.LINK)

Every task: protected material is not touched; a finding gets a unit test first; the tests that are green stay green; `format`, `lint`, `types`, `pyright`, `ty`, `constants`, `complexity`, `node-borders` and `unit` are green; one commit by path; an entry in `implementation-log.md`; no `status.md` row (no prototype).

### T-95: The vocabulary
- Implements: REQ-LIB-044, 045, 046, 047, REQ-SYN-089, 090 (the library part)
- Tests to turn green: TC-CON-050, 051, 052
- Touches: `vocabulary.py`, `__init__.py`
- Depends on: G-REDEFINE merged into `main` and this branch updated (it changes `vocabulary.py`)
- Demonstrator after this task: the model of every variant runs as Python and passes ruff, mypy --strict, pyright and ty; a misspelt end of `SpeedLink` is reported by the three type checkers.
- Done when: listed tests green; TC-CON-001 to 010 and TC-LIB-016, 019, 020 unchanged
- Notes: as in the spike of question 7: `type Param[D, T] = T`; `Connection` and `Interface` under `typing.dataclass_transform(kw_only_default=True)` with an `__init__(**ends)` for the run; `>>` on `PortDef` (typed) and on the placeholder of REQ-LIB-042 (run). `connect` still returns `Interface()`. No `type: ignore` (code standard).

### T-96: Directed attributes
- Implements: REQ-SYN-080, 081, REQ-STR-051, REQ-SRD-139, REQ-SWR-073
- Tests to turn green: TC-CON-041, 042
- Touches: `reader/structure.py` (annotation of a part member), `model.py` (direction of an attribute, IF-002 v15), `writer/structure.py`
- Depends on: T-95
- Demonstrator after this task: `torque: Param[Out, float]` is `out attribute torque : Real;`, and a relation that compares `input_torque` translates.
- Done when: listed tests green, others unchanged
- Notes: the types of a directed attribute are read as for `attribute[T]`; formulas need no change if the reader resolves a directed attribute as an attribute (check `support/expressions.py`). `Param` in an action class is unchanged.

### T-97: Flows between values
- Implements: REQ-SYN-082, REQ-STR-052, REQ-SRD-140, REQ-SWR-074, REQ-DGN-057
- Tests to turn green: TC-CON-043, 044
- Touches: `reader/connections.py`, `reader/structure.py`, `model.py`, `writer/structure.py`
- Depends on: T-96
- Demonstrator after this task: the torque flows from the motor to the gearbox; a flow between two plain speeds is written with a warning.
- Done when: listed tests green, others unchanged
- Notes: ends resolve by REQ-SRD-133 (VALUE). In an action class `flow` stays a succession flow (REQ-STR-018).

### T-98: Connections between values
- Implements: REQ-SYN-083, REQ-STR-053, REQ-SRD-141, REQ-SWR-075; A-99 (REQ-SRD-020, REQ-LIB-016) once approved
- Tests to turn green: TC-CON-045
- Touches: `reader/connections.py`, `reader/structure.py` (`interface_end`), `model.py`, `writer/structure.py`
- Depends on: T-96
- Demonstrator after this task: `connect(motor.speed, gearbox.input_speed)` is a connection, not a binding.
- Done when: listed tests green; TC-SRD-019, 020, 023 unchanged

### T-99: Connections of a defined kind
- Implements: REQ-SYN-084, 085, REQ-STR-054, 055, REQ-SRD-142, 143, REQ-SWR-076, 077
- Tests to turn green: TC-CON-046
- Touches: `reader/structure.py` (base class `Connection`), `reader/connections.py`, `model.py`, `writer/structure.py`
- Depends on: T-98
- Demonstrator after this task: `SpeedLink` is a connection definition, and its use binds each speed to its end in the order of the definition.
- Done when: listed tests green, others unchanged

### T-100: Interfaces of a defined kind
- Implements: REQ-SYN-087, 088, REQ-STR-057, 058, REQ-SWR-078 (and REQ-SRD-142, 143, REQ-SWR-077 for interfaces)
- Tests to turn green: TC-CON-048
- Touches: `reader/structure.py` (base class `Interface`), `reader/connections.py`, `writer/structure.py`
- Depends on: T-99
- Demonstrator after this task: `Shaft` is an interface definition with two port ends, and `shaft_link` is an interface of that kind.

### T-101: The arrow between ports
- Implements: REQ-SYN-086, REQ-STR-056, REQ-SRD-144, 145
- Tests to turn green: TC-CON-047, 049, 054
- Touches: `reader/connections.py`, `reader/structure.py`
- Depends on: T-97, T-100
- Demonstrator after this task: **slice 1 complete**: `motor.shaft >> gearbox.shaft` gives the interface of `connect`, also in the Flashlight port; every variant can be written by the class.
- Done when: listed tests green, others unchanged; TC-CON-054 needs `third_party`
- Notes: the arrow becomes the same model element as `connect` (REQ-SRD-144), so the writer is not touched.

### T-102: Faults of directions
- Implements: REQ-DGN-056, 058, 059, 060
- Tests to turn green: TC-CON-055, 056, 057, 058
- Touches: `reader/connections.py`, constants in `support/`
- Depends on: T-101
- Demonstrator after this task: a reversed flow and a reversed arrow stop the run; the arrow at a two-way port shows `connect(...)`, the arrow between values shows `flow(...)`.
- Done when: listed tests green, others unchanged, each fault gives one message only

### T-103: Faults of ends and definitions
- Implements: REQ-DGN-061 to 070; REQ-DGN-031 to 033 for the new forms
- Tests to turn green: TC-CON-059 to 069
- Touches: `reader/connections.py`, `reader/structure.py`, constants in `support/`
- Depends on: T-101
- Demonstrator after this task: a misspelt, missing or doubled end of `SpeedLink`, a text flowing into a number and a definition of three ends each stop the run with their name and line.
- Done when: listed tests green, others unchanged, each fault gives one message only
- Notes: a keyword given twice is no syntax error for `ast.parse` (tried 2026-12-28); the reader has to see it. Types fit as in REQ-DGN-035; no judging by mypy or the pilot (TR-CON-024).

### T-104: Examples, documents, pilot, all stages
- Implements: the measures HR-026 to HR-029 (examples in the repository)
- Tests to turn green: all TC-CON, TC-CON-053 (stage 4), the checks of the shipped examples, all stages
- Touches: `examples/` (one original model of variants 4 to 9), `README.md` ("Connecting values and ports"), `docs/`, `CHANGELOG.md`, `deployment/current-state.md`, `ideas/attribute_connections_sketch.pyoil` (variant 4 written with `flow`, the `noqa` lines replaced by values)
- Depends on: T-102, T-103
- Demonstrator after this task: **slice 2 complete**: the shipped example translates, the pilot accepts it, and it passes the checkers.
- Done when: all stages green

## Open before the plan gate (maldun)
1. Approve HR-022 to HR-029 (Draft) and the goal record (exit criterion with VAL-007).
2. Review the requirements by group (groups 36 to 40 of `requirements.md`; the node groups "Vocabulary of flows and links", "Reading flows and links", "Writing flows and links").
3. Approve or reject A-99 (`amendment-a99-connect-between-values.md`).
4. Read the scenarios TC-CON-041 to 069 and the test requirements TR-CON-015 to 025; then run `bash specs/snakeoil/staging/connect-link/install.sh` from the worktree root, commit by path and tag `plan-baseline-connect-link`.
5. Binding: the system requirements are proposed as fixed, the node requirements as open (`binding-map.md`, rows of G-CONNECT.LINK); sign.
6. IF-002 v15 contract test: after G-REDEFINE is merged (v14), as a staged amendment, before T-96 starts.
7. Prototype tests: none ran; proposal of waivers in `goals/G-CONNECT.LINK/plan-gate-proposals.md`.
8. Merge order: G-REDEFINE first (it changes `vocabulary.py`, `writer/structure.py`, `support/` and the same spec documents). Expect conflicts in `requirements.md` (group numbers 36 to 40 and the free IDs), `plan.md`, `test-spec.md`, `test-requirements.md` (group number), `binding-map.md` and the generated `specification.sysml`. The IDs used here were free on all local branches on 2026-12-28 (highest: REQ-SYN-079, REQ-STR-050, REQ-DGN-055, REQ-SRD-138, REQ-SWR-072, REQ-LIB-043, HR-021, TC-CON-040, TR-CON-014, VAL-006, A-98, T-94).
9. GL5 of `goal_check` (decided, maldun 2026-12-29): G-CONNECT keeps its six frozen requirements; the 482 GL5 errors of the two subgoals are accepted (note under the Frozen table of `goals/G-CONNECT/goal.md`).

## Not part of this plan
- Flows between ports, and connections with more than two ends (later goals).
- Attributes, constraints and flows inside a definition of a connection or interface.
- Deeper paths as ends (`a.b.c`), as in VALUE.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-29
