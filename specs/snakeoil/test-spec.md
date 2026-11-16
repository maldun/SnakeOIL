# Test specification: SnakeOIL slice 1 (N-5 reference-check, N-6 dev-environment)

**Status:** Draft   Slice 1 of G-MVP.CORE. Later slices extend this file.

## Test cases
| Test ID | Verifies | Level | Setup / inputs | Expected result | Limit / tolerance |
|---|---|---|---|---|---|
| TC-ENV-001 | REQ-ENV-001 | unit | Containerfile text | names a Python 3.12 install and a JDK 21 base | exact strings (stage 0) |
| TC-ENV-002 | REQ-ENV-002 | unit | requirements-dev.lock and Containerfile | every line is name==version; pytest, ruff, mypy present; Containerfile installs from the lock | exact (stage 0) |
| TC-ENV-003 | REQ-ENV-003 | component | `./dev --dry-run test` with a fake `podman` first on PATH | printed command mounts the project folder at /work | exact (stage 1) |
| TC-ENV-004 | REQ-ENV-004 | component | `./dev --dry-run venv` | printed commands create a Python 3.12 venv and install from the lock | exact (stage 1) |
| TC-ENV-005 | REQ-ENV-005 | component | local mode with fake `pytest` (exit 0, then exit 1) | exit code follows the tool | 0 only if clean (stage 1) |
| TC-ENV-006 | REQ-ENV-006 | component | local mode with fake `ruff` (exit 0, then exit 1) | exit code follows the tool | 0 only if clean (stage 1) |
| TC-ENV-007 | REQ-ENV-007 | component | local mode with fake `mypy` (exit 0, then exit 1) | exit code follows the tool | 0 only if clean (stage 1) |
| TC-ENV-008 | REQ-ENV-008 | component | container mode with neither podman nor docker on PATH | message and non-zero exit | message contains 'no container engine' (stage 1) |
| TC-CHK-001 | REQ-CHK-001 | component | fake pilot runner; file `a.sysml` | runner called once with that file | exact (stage 1) |
| TC-CHK-002 | REQ-CHK-002 | component | recorded real transcripts: clean, with warning only, with errors | verdicts accepted, accepted, rejected | exact (stage 1) |
| TC-CHK-003 | REQ-CHK-003 | component | transcript `rejected_broken` | each message listed with severity, line and column | all 5 messages (stage 1) |
| TC-CHK-004 | REQ-CHK-004 | component | three runs: accepted, rejected, runner raises PilotUnavailable | exit codes 0, 1, 2 | exact (stage 1) |
| TC-CHK-005 | REQ-CHK-005 | component | path `nope.sysml` that does not exist | message with path, exit 2, runner not called | exact (stage 1) |
| TC-CHK-006 | REQ-CHK-006 | component | fake downloader returning a small archive | examples land under third_party/omg-examples | exact path (stage 1) |
| TC-CHK-007 | REQ-CHK-007 | component | pin files with tag A, then tag B | download URL contains exactly the pinned tag | exact (stage 1) |
| TC-CHK-008 | REQ-CHK-008 | component | fake downloader that fails; folder with an existing example | message, files unchanged, exit 2 | byte-identical (stage 1) |
| TC-CHK-009 | REQ-CHK-009 | component | list file with three paths; fake runner: accepted, rejected, accepted | one verdict per file | exact (stage 1) |
| TC-CHK-010 | REQ-CHK-010 | component | same as TC-CHK-009 | last line reports the counts | exact (stage 1) |
| TC-CHK-011 | REQ-CHK-011 | component | pin file with `pilot_tag` T1 | runner receives tag T1 | exact (stage 1) |
| SMOKE-ENV-001 | REQ-ENV-001 | smoke | real engine on the owner's machine | image builds; python3.12 and javac 21 inside | exit 0 (stage 3) |
| SMOKE-CHK-001 | REQ-CHK-001 | smoke | real pilot, pinned release, Flashlight example fetched | ACCEPTED | verdict (stage 3) |
| SMOKE-CHK-002 | REQ-CHK-002 | smoke | real pilot, deliberately broken file | REJECTED with a line and column | verdict (stage 3) |
| SMOKE-CHK-003 | REQ-CHK-001 | smoke | real pilot, broken file directly in /tmp | REJECTED, not a pilot failure | verdict (stage 3) |

| TC-LIB-001 | REQ-LIB-001 | unit | import and subclass | Part is a class a model derives from | exact (stage 1) |
| TC-LIB-002 | REQ-LIB-002 | unit | annotations attribute[int], [float], [str] | annotations evaluate | exact (stage 1) |
| TC-LIB-003 | REQ-LIB-003 | unit | annotation Port[In, bool] | annotation evaluates | exact (stage 1) |
| TC-LIB-004 | REQ-LIB-004 | unit | names In and Out | two different markers | exact (stage 1) |
| TC-LIB-005 | REQ-LIB-005 | unit | decorated function | function stays callable and is marked | exact (stage 1) |
| TC-LIB-006 | REQ-LIB-006 | unit | imports of the library modules | only standard library | exact (stage 1) |
| TC-LIB-007 | REQ-LIB-007 | component | strict type check of the vocabulary module | no findings | exact (stage 1) |
| TC-LIB-008 | REQ-LIB-008 | component | strict type check of the example model | no findings | exact (stage 1) |
| TC-DIA-001 | REQ-DIA-001 | unit | one problem record | six fields readable | exact (stage 1) |
| TC-DIA-002 | REQ-DIA-002 | unit | kinds error, warning, info | only two accepted | exact (stage 1) |
| TC-DIA-003 | REQ-DIA-003 | unit | format of one problem | exact line | exact (stage 1) |
| TC-DIA-004 | REQ-DIA-004 | unit | three problems | order kept | exact (stage 1) |
| TC-DIA-005 | REQ-DIA-005 | unit | warnings only, then an error | flag follows | exact (stage 1) |
| TC-DIA-006 | REQ-DIA-006 | unit | names start and speed | warning for start only | exact (stage 1) |
| TC-DIA-007 | REQ-DIA-007 | unit | reserved-name list | contains start and self | exact (stage 1) |
| TC-RDR-001 | REQ-RDR-001 | component | model that writes a marker file at top level | marker not written, model read | exact (stage 1) |
| TC-RDR-002 | REQ-RDR-002 | component | the example model | parts and unit type read | exact (stage 1) |
| TC-RDR-003 | REQ-RDR-003 | component | file with a syntax error | error at the position | exact (stage 1) |
| TC-RDR-004 | REQ-RDR-004 | component | member without annotation | error naming it | exact (stage 1) |
| TC-RDR-005 | REQ-RDR-005 | component | annotation with an unknown type | error naming the type | exact (stage 1) |
| TC-RDR-006 | REQ-RDR-006 | component | if statement in a Part body | unsupported error | exact (stage 1) |
| TC-SRD-001 | REQ-SRD-001 | unit | source with a top-level call | call is not run | exact (stage 1) |
| TC-SRD-002 | REQ-SRD-002 | unit | class Heater(Part) at line 6 | part definition with name and line | exact (stage 1) |
| TC-SRD-003 | REQ-SRD-003 | unit | attributes with and without defaults | type and default | exact (stage 1) |
| TC-SRD-004 | REQ-SRD-004 | unit | member typed by a part class | part usage | exact (stage 1) |
| TC-SRD-005 | REQ-SRD-005 | unit | Port[In, bool] and Port[Out, Celsius] | two ports | exact (stage 1) |
| TC-SRD-006 | REQ-SRD-006 | unit | @port function with two inputs and a return | inputs and output | exact (stage 1) |
| TC-SRD-007 | REQ-SRD-007 | unit | class Celsius(float) | unit type | exact (stage 1) |
| TC-SRD-008 | REQ-SRD-008 | unit | parts and members out of alphabetical order | source order kept | exact (stage 1) |
| TC-SRD-009 | REQ-SRD-009 | unit | missing colon at line 4 column 18 | position of the first error | exact (stage 1) |
| TC-SRD-010 | REQ-SRD-010 | unit | `x = 5` in a Part class at line 5 | error naming member and line | exact (stage 1) |
| TC-SRD-011 | REQ-SRD-011 | unit | attribute[Foo] with Foo undefined | error naming the type | exact (stage 1) |
| TC-SRD-012 | REQ-SRD-012 | unit | if statement; pass; docstring | unsupported only for the if | exact (stage 1) |
| TC-WRT-001 | REQ-WRT-001 | component | structure model of the example | SysML text for it | exact (stage 1) |
| TC-WRT-002 | REQ-WRT-002 | component | same model written twice | identical text | exact (stage 1) |
| TC-SWR-001 | REQ-SWR-001 | unit | module thermostat_structure | package ThermostatStructure | exact (stage 1) |
| TC-SWR-002 | REQ-SWR-002 | unit | any model | import is the first line in the package | exact (stage 1) |
| TC-SWR-003 | REQ-SWR-003 | unit | attributes of type int, float, bool, str | four SysML types | exact (stage 1) |
| TC-SWR-004 | REQ-SWR-004 | unit | one part Heater | part def Heater | exact (stage 1) |
| TC-SWR-005 | REQ-SWR-005 | unit | part usage sensor of type Sensor | part usage line | exact (stage 1) |
| TC-SWR-006 | REQ-SWR-006 | unit | attributes with defaults of each kind | literal rules | exact (stage 1) |
| TC-SWR-007 | REQ-SWR-007 | unit | member max_safe | maxSafe | exact (stage 1) |
| TC-SWR-008 | REQ-SWR-008 | unit | port power_on of Heater, In bool | port def and usage | exact (stage 1) |
| TC-SWR-009 | REQ-SWR-009 | unit | signature port status(setpoint: Celsius) -> Celsius | in and out features | exact (stage 1) |
| TC-SWR-010 | REQ-SWR-010 | unit | unit type Celsius(float) | attribute def | exact (stage 1) |
| TC-SWR-011 | REQ-SWR-011 | unit | layout of the example | golden text | exact (stage 1) |
| TC-SWR-012 | REQ-SWR-012 | unit | member named start | warning to the Diagnostics | exact (stage 1) |
| TC-TRN-001 | REQ-TRN-001 | component | translate the example to stdout and with -o | same text as the golden file | exact (stage 1) |
| TC-TRN-002 | REQ-TRN-002 | component | clean model, model with an error, unreadable file | 0, 1, 2 | exact (stage 1) |
| TC-TRN-003 | REQ-TRN-003 | component | missing model file | path named, exit 2 | exact (stage 1) |
| TC-IFC-002 | IF-002 | contract | fake structure model and the real reader | same invariants | exact (stage 1) |
| TC-IFC-004 | IF-004 | contract | fake problem sink and the real Diagnostics | same invariants | exact (stage 1) |

| TC-SWR-013 | REQ-SWR-013 | unit | 1 | the 123 recorded keywords as member names | each written in single quotes | exact (stage 1) |
| TC-SWR-016 | REQ-SWR-013 | unit | 1 | odd names and package names | quoted exactly where needed | exact (stage 1) |
| TC-SWR-014 | REQ-SWR-014 | unit | 1 | eight member names | camel case rule | exact (stage 1) |
| TC-SWR-015 | REQ-SWR-015 | unit | 1 | four collisions | one error each naming both | exact (stage 1) |
| TC-SRD-013 | REQ-SRD-013 | unit | 1 | float defaults 1e999 and 1e-5 | only the infinite one reported | exact (stage 1) |

## Edge inputs
| Rule (REQ) | Edge or pair | Test ID | Expected result |
|---|---|---|---|
| REQ-CHK-005 | missing file | TC-CHK-005 | exit 2, runner not called |
| REQ-CHK-009 | empty list file | TC-CHK-009 | `0 accepted, 0 rejected`, exit 0 (covered as a second case of TC-CHK-010) |
| REQ-CHK-002, REQ-CHK-003 | warning only, no error | TC-CHK-002 | ACCEPTED, warning listed |
| REQ-CHK-004, REQ-CHK-002 | rejected and failing pilot together | TC-CHK-004 | failing pilot wins: exit 2 |
| REQ-ENV-005 to 007 | tool missing from PATH in local mode | TC-ENV-005 | non-zero exit and a message naming the tool |

## Statistical checks
none: all checks are deterministic.

## Benchmarks and baselines
none in slice 1 (no performance bound; HR decision).

## Smoke tests (run in Phase 6, target environment)
| Test ID | Verifies | Target | Conditions | Expected result |
|---|---|---|---|---|
| SMOKE-ENV-001 | REQ-ENV-001 | owner's machine | rootless podman, network | image builds |
| SMOKE-CHK-001 | REQ-CHK-001 | owner's machine | pinned release fetched | Flashlight accepted |
| SMOKE-CHK-002 | REQ-CHK-002 | owner's machine | pinned release fetched | broken file rejected |
| SMOKE-CHK-003 | REQ-CHK-001 | owner's machine | pinned release fetched, file directly in /tmp | file is checked, not refused by the container engine |
| TC-WRT-003 | REQ-WRT-003 | owner's machine | pinned release fetched, image built | translated example accepted |
| SMOKE-TRN-001 | REQ-REF-005 | owner's machine | same | translate output of the example accepted |

## Validation criteria (checked in Phase 7)
| ID | Criterion | How we check | Who | Agreement |
|---|---|---|---|---|
| VAL-003 | Further names the SysML libraries inherit (beyond start and self) are added to the reserved-name list as models meet them | Owner reviews the warnings of real models | Stefan Reiterer | descriptive |
| VAL-004 | The list of SysML keywords that must be quoted (123 words rejected by pilot 2026-09.1) is complete for the models people write; further words are added when found | Owner reviews pilot rejections of real models | Stefan Reiterer | descriptive |
| VAL-001 | The owner can run `./dev check <file>`-style checks on a SysML file and trusts the verdict | Owner runs the pilot on two own SysML files and compares with the pilot's GUI | Stefan Reiterer | descriptive |

## Scenarios

### TC-ENV-001 – Names a Python 3.12 install and a JDK 21 base
- Verifies: REQ-ENV-001
- Given: The container recipe `containers/Containerfile` as committed.
- When: The recipe text is read.
- Then: It names a Java 21 JDK base image and installs python3.12; it names no other Python version or JDK version.

### TC-ENV-002 – Every line is name==version; pytest, ruff, mypy present; Containerfile installs from the lock
- Verifies: REQ-ENV-002
- Given: The lock file `requirements-dev.lock` and the Containerfile.
- When: Both are read.
- Then: Every non-comment lock line has the form `name==version`; pytest, ruff and mypy are listed; the Containerfile installs from `requirements-dev.lock`.

### TC-ENV-003 – Printed command mounts the project folder at /work
- Verifies: REQ-ENV-003
- Given: A fake `podman` executable first on PATH; the project folder is /home/x/proj.
- When: `./dev --dry-run test` is run in container mode.
- Then: It prints a `podman run` command with `-v /home/x/proj:/work` (mount of the project folder) and runs nothing.

### TC-ENV-004 – Printed commands create a Python 3.12 venv and install from the lock
- Verifies: REQ-ENV-004
- Given: No tool is installed.
- When: `./dev --dry-run venv` is run.
- Then: It prints `python3.12 -m venv` for a folder `.venv` and `pip install -r requirements-dev.lock`, and runs nothing.

### TC-ENV-005 – Exit code follows the tool
- Verifies: REQ-ENV-005
- Given: Local mode (`DEV_MODE=local`); a fake `pytest` first on PATH that exits with 0 in one run and 1 in another.
- When: `./dev test` is run once with each fake.
- Then: It runs `pytest` with the project's test folder and ends with exit code 0 for the first and a non-zero exit code for the second.

### TC-ENV-006 – Exit code follows the tool
- Verifies: REQ-ENV-006
- Given: Local mode; a fake `ruff` first on PATH that exits 0 in one run and 1 in another.
- When: `./dev lint` is run once with each fake.
- Then: It runs `ruff check` on the project sources and ends with exit code 0 for the first and non-zero for the second.

### TC-ENV-007 – Exit code follows the tool
- Verifies: REQ-ENV-007
- Given: Local mode; a fake `mypy` first on PATH that exits 0 in one run and 1 in another.
- When: `./dev types` is run once with each fake.
- Then: It runs `mypy` on the project sources and ends with exit code 0 for the first and non-zero for the second.

### TC-ENV-008 – Message and non-zero exit
- Verifies: REQ-ENV-008
- Given: Container mode; an empty PATH folder without podman and docker.
- When: `./dev test` is run.
- Then: It prints a message containing `no container engine`, shows no stack trace and ends with a non-zero exit code.

### TC-CHK-001 – Runner called once with that file
- Verifies: REQ-CHK-001
- Given: A fake pilot runner that records its calls and a file `a.sysml`.
- When: `check a.sysml` is run.
- Then: The runner is called once with the path of `a.sysml`.

### TC-CHK-002 – Verdicts accepted, accepted, rejected
- Verifies: REQ-CHK-002
- Given: Three recorded real pilot transcripts: `accepted_clean`, `accepted_with_warning` (one warning, no error) and `rejected_broken` (errors).
- When: `check` is run with a fake runner returning each transcript.
- Then: The verdicts are ACCEPTED, ACCEPTED and REJECTED.

### TC-CHK-003 – Each message listed with severity, line and column
- Verifies: REQ-CHK-003
- Given: The recorded transcript `rejected_broken` with five errors, the first at line 3 column 20.
- When: `check` is run and its output is read.
- Then: The output lists all five messages, each with its severity, line and column; the first reads `ERROR line 3 column 20`.

### TC-CHK-004 – Exit codes 0, 1, 2
- Verifies: REQ-CHK-004
- Given: Fake runners for an accepted, a rejected and a failing pilot.
- When: `check` is run with each.
- Then: The exit codes are 0 (accepted), 1 (rejected) and 2 (the pilot failed to run).

### TC-CHK-005 – Message with path, exit 2, runner not called
- Verifies: REQ-CHK-005
- Given: No file `nope.sysml` exists.
- When: `check nope.sysml` is run.
- Then: The output names `nope.sysml` as missing, the exit code is 2 and the pilot runner is never called.

### TC-CHK-006 – Examples land under third_party/omg-examples
- Verifies: REQ-CHK-006
- Given: A fake downloader that supplies a small archive with the file `sysml/src/examples/Flashlight Example/Flashlight Example.sysml`; an empty project folder.
- When: `fetch` is run.
- Then: The file exists under `third_party/omg-examples/<tag>/` at the same relative path, and the exit code is 0.

### TC-CHK-007 – Download URL contains exactly the pinned tag
- Verifies: REQ-CHK-007
- Given: A pin file with `examples_tag = "T1"`, then one with `"T2"`; a recording fake downloader.
- When: `fetch` is run once for each pin file.
- Then: The first download URL contains `T1` and the second contains `T2`; no other tag appears.

### TC-CHK-008 – Message, files unchanged, exit 2
- Verifies: REQ-CHK-008
- Given: Existing example files under the third-party folder; a downloader that raises a download error.
- When: `fetch` is run.
- Then: The output reports the failure, the existing files are byte-identical to before, and the exit code is 2.

### TC-CHK-009 – One verdict per file
- Verifies: REQ-CHK-009
- Given: A list file naming three SysML files and a fake runner that accepts the first and the third and rejects the second.
- When: `corpus <list>` is run.
- Then: The output has one verdict line per file in list order: ACCEPTED, REJECTED, ACCEPTED.

### TC-CHK-010 – Last line reports the counts
- Verifies: REQ-CHK-010
- Given: The corpus run of TC-CHK-009.
- When: The output is read.
- Then: The last line is `2 accepted, 1 rejected`.

### TC-CHK-011 – Runner receives tag T1
- Verifies: REQ-CHK-011
- Given: A pin file with `pilot_tag = "T1"` and a recording fake runner.
- When: `check a.sysml` is run.
- Then: The runner receives the tag `T1`.

### SMOKE-ENV-001 – Image builds; python3.12 and javac 21 inside
- Verifies: REQ-ENV-001
- Given: podman rootless on the owner's machine and network access.
- When: `./dev image` is run, then `python3.12 --version` and `javac -version` inside the image.
- Then: The build succeeds; Python reports 3.12 and javac reports 21.

### SMOKE-CHK-001 – ACCEPTED
- Verifies: REQ-CHK-001
- Given: The pinned pilot release and the fetched OMG Flashlight example, real container engine.
- When: `check` is run on the Flashlight file.
- Then: The verdict is ACCEPTED and the exit code 0.

### SMOKE-CHK-002 – REJECTED with a line and column
- Verifies: REQ-CHK-002
- Given: The real pilot and a file with an undefined type.
- When: `check` is run on it.
- Then: The verdict is REJECTED, the exit code 1, and a message with line and column names the undefined type.

### SMOKE-CHK-003 – A file directly in /tmp is checked (amendment A-02)
- Verifies: REQ-CHK-001
- Given: The real pilot, a rootless podman with SELinux, and a file with an undefined type written directly into /tmp.
- When: `check` is run on it.
- Then: The verdict is REJECTED with exit code 1; it is not reported as a pilot failure (exit code 2).
- And: No folder of the user (here /tmp) is mounted into the container or relabeled.

### TC-LIB-001 – Part is a class a model derives from
- Verifies: REQ-LIB-001
- Given: The library `snakeoil`.
- When: `from snakeoil import Part` and `class Heater(Part): pass` are run.
- Then: Heater is a subclass of Part.

### TC-LIB-002 – Annotations evaluate
- Verifies: REQ-LIB-002
- Given: The library.
- When: `attribute[int]`, `attribute[float]` and `attribute[str]` are evaluated as annotations.
- Then: All three evaluate without error.

### TC-LIB-003 – Annotation evaluates
- Verifies: REQ-LIB-003
- Given: The library.
- When: `Port[In, bool]` and `Port[Out, float]` are evaluated as annotations.
- Then: Both evaluate without error.

### TC-LIB-004 – Two different markers
- Verifies: REQ-LIB-004
- Given: The library.
- When: In and Out are compared.
- Then: Both exist and In is not Out.

### TC-LIB-005 – Function stays callable and is marked
- Verifies: REQ-LIB-005
- Given: A function `status(self, x: float) -> float` decorated with `port`.
- When: The decorated function is called with arguments and inspected.
- Then: It returns what the function returns and carries the marker the reader looks for.

### TC-LIB-006 – Only standard library
- Verifies: REQ-LIB-006
- Given: The source files of the vocabulary module.
- When: Their import statements are read from the syntax tree.
- Then: Every imported top-level module is part of the Python standard library or of snakeoil.

### TC-LIB-007 – No findings
- Verifies: REQ-LIB-007
- Given: The vocabulary module of the library.
- When: The strict type checker is run on it.
- Then: It reports no findings.

### TC-LIB-008 – No findings
- Verifies: REQ-LIB-008
- Given: The example model `examples/thermostat_structure.pyio` copied to a .py file.
- When: The strict type checker is run on the copy.
- Then: It reports no findings.

### TC-DIA-001 – Six fields readable
- Verifies: REQ-DIA-001
- Given: A problem with file m.pyio, line 4, column 5, name Foo, kind error, message undefined type.
- When: The problem is reported to a Diagnostics and read back.
- Then: File, line, column, name, kind and message are the given values.

### TC-DIA-002 – Only two accepted
- Verifies: REQ-DIA-002
- Given: A Diagnostics.
- When: Problems of kind error, warning and info are reported.
- Then: error and warning are accepted; info raises a ValueError.

### TC-DIA-003 – Exact line
- Verifies: REQ-DIA-003
- Given: The problem of TC-DIA-001.
- When: The problem is formatted.
- Then: The result is `m.pyio:4:5: error: undefined type [Foo]`.

### TC-DIA-004 – Order kept
- Verifies: REQ-DIA-004
- Given: Problems A, B, C reported in this order, B at an earlier line than A.
- When: The problems are listed.
- Then: The list is A, B, C (reporting order, not line order).

### TC-DIA-005 – Flag follows
- Verifies: REQ-DIA-005
- Given: A Diagnostics with one warning.
- When: The error flag is read, then an error is reported and it is read again.
- Then: False for the warning only, True after the error.

### TC-DIA-006 – Warning for start only
- Verifies: REQ-DIA-006
- Given: A Diagnostics.
- When: The names `start` and `speed` are checked at line 7 column 9.
- Then: One warning naming `start` at 7:9 is recorded; none for `speed`.

### TC-DIA-007 – Contains start and self
- Verifies: REQ-DIA-007
- Given: The reserved-name list.
- When: It is read.
- Then: It contains `start` and `self`.

### TC-RDR-001 – Marker not written, model read
- Verifies: REQ-RDR-001
- Given: A model file whose top level writes a marker file next to it, and then defines a Part class.
- When: `read_model` is run on it.
- Then: The marker file does not exist, and the Part class is in the model.

### TC-RDR-002 – Parts and unit type read
- Verifies: REQ-RDR-002
- Given: The example model `examples/thermostat_structure.pyio`.
- When: `read_model` is run on it.
- Then: The model has the parts TemperatureSensor, Heater and Thermostat in this order and the unit type Celsius; no problem is reported.

### TC-RDR-003 – Error at the position
- Verifies: REQ-RDR-003
- Given: A model file with a missing colon at line 4.
- When: `read_model` is run on it.
- Then: An error is reported at line 4 and no part is returned.

### TC-RDR-004 – Error naming it
- Verifies: REQ-RDR-004
- Given: A Part class with the member `x = 5`.
- When: `read_model` is run on it.
- Then: An error names `x` and its line.

### TC-RDR-005 – Error naming the type
- Verifies: REQ-RDR-005
- Given: A Part class with `x: attribute[Foo]` and no Foo.
- When: `read_model` is run on it.
- Then: An error names `Foo`.

### TC-RDR-006 – Unsupported error
- Verifies: REQ-RDR-006
- Given: A Part class with an `if` statement in its body.
- When: `read_model` is run on it.
- Then: An error says the construct is unsupported, with its line.

### TC-SRD-001 – Call is not run
- Verifies: REQ-SRD-001
- Given: Model source whose top level calls a function that records a call.
- When: `read_source` is run on it.
- Then: The function was never called.

### TC-SRD-002 – Part definition with name and line
- Verifies: REQ-SRD-002
- Given: Model source with `class Heater(Part)` at line 6 and a class that is not a Part.
- When: `read_source` is run.
- Then: One part definition Heater at line 6; the other class is not a part.

### TC-SRD-003 – Type and default
- Verifies: REQ-SRD-003
- Given: A part with `width: attribute[int] = 20`, `name: attribute[str] = "a"`, `ok: attribute[bool] = True`, `gain: attribute[float] = -1.5` and `x: attribute[int]`.
- When: `read_source` is run.
- Then: Five attributes with types int, str, bool, float, int and defaults 20, "a", True, -1.5 and none; a default like `2 * 10` is reported as unsupported.

### TC-SRD-004 – Part usage
- Verifies: REQ-SRD-004
- Given: Parts Sensor and Thermostat; Thermostat has `sensor: Sensor`.
- When: `read_source` is run.
- Then: Thermostat has a part usage `sensor` of type Sensor.

### TC-SRD-005 – Two ports
- Verifies: REQ-SRD-005
- Given: A part with `a: Port[In, bool]` and `b: Port[Out, Celsius]`.
- When: `read_source` is run.
- Then: Port a with direction In and type bool; port b with direction Out and type Celsius.

### TC-SRD-006 – Inputs and output
- Verifies: REQ-SRD-006
- Given: A part with `@port def status(self, setpoint: Celsius, limit: float) -> Celsius: ...`.
- When: `read_source` is run.
- Then: A signature port status with inputs setpoint:Celsius and limit:float and output Celsius; `self` is not an input.

### TC-SRD-007 – Unit type
- Verifies: REQ-SRD-007
- Given: Model source with `class Celsius(float)` and `class Name(str)`.
- When: `read_source` is run.
- Then: Unit types Celsius with base float and Name with base str.

### TC-SRD-008 – Source order kept
- Verifies: REQ-SRD-008
- Given: Parts Zed, Alpha with members b, a.
- When: `read_source` is run.
- Then: Parts are Zed, Alpha and members b, a (source order).

### TC-SRD-009 – Position of the first error
- Verifies: REQ-SRD-009
- Given: Source `class A(Part)` without the colon at line 4.
- When: `read_source` is run.
- Then: An error with line 4 and the column of the syntax error is reported.

### TC-SRD-010 – Error naming member and line
- Verifies: REQ-SRD-010
- Given: A Part class with `x = 5` at line 5.
- When: `read_source` is run.
- Then: An error names `x` at line 5.

### TC-SRD-011 – Error naming the type
- Verifies: REQ-SRD-011
- Given: A Part class with `x: attribute[Foo]`.
- When: `read_source` is run.
- Then: An error names `Foo`; a unit type or a part defined later in the file is accepted as known.

### TC-SRD-012 – Unsupported only for the if
- Verifies: REQ-SRD-012
- Given: Three Part classes: one with an `if` statement, one with `pass`, one with a docstring only.
- When: `read_source` is run.
- Then: An unsupported error for the `if` only; `pass` and the docstring are accepted.

### TC-WRT-001 – SysML text for it
- Verifies: REQ-WRT-001
- Given: The structure model read from the example.
- When: `write_structure` is run on it.
- Then: The text starts with `package ThermostatStructure {` and contains a part definition for each part.

### TC-WRT-002 – Identical text
- Verifies: REQ-WRT-002
- Given: One structure model.
- When: `write_structure` is run twice.
- Then: The two texts are identical.

### TC-WRT-003 – ACCEPTED
- Verifies: REQ-WRT-003
- Given: The example translated by `write_structure` and the real pilot in the container.
- When: The text is checked with the reference check.
- Then: The verdict is ACCEPTED.

### TC-SWR-001 – Package ThermostatStructure
- Verifies: REQ-SWR-001
- Given: A model with module name thermostat_structure.
- When: It is written.
- Then: The first line is `package ThermostatStructure {`.

### TC-SWR-002 – Import is the first line in the package
- Verifies: REQ-SWR-002
- Given: A model with one part.
- When: It is written.
- Then: The first line inside the package is `    private import ScalarValues::*;`.

### TC-SWR-003 – Four SysML types
- Verifies: REQ-SWR-003
- Given: A part with attributes of type int, float, bool and str.
- When: It is written.
- Then: The attribute types are Integer, Real, Boolean and String.

### TC-SWR-004 – Part def Heater
- Verifies: REQ-SWR-004
- Given: A model with the part Heater.
- When: It is written.
- Then: The text contains `part def Heater {` and its closing brace.

### TC-SWR-005 – Part usage line
- Verifies: REQ-SWR-005
- Given: A part Thermostat with the part usage sensor : Sensor.
- When: It is written.
- Then: The text contains `part sensor : Sensor;` inside `part def Thermostat`.

### TC-SWR-006 – Literal rules
- Verifies: REQ-SWR-006
- Given: A part with width:int=20, gain:float=-1.5, ok:bool=True, name:str="a\"b".
- When: It is written.
- Then: The lines are `attribute width : Integer = 20;`, `attribute gain : Real = -1.5;`, `attribute ok : Boolean = true;` and `attribute name : String = "a\"b";`.

### TC-SWR-007 – MaxSafe
- Verifies: REQ-SWR-007
- Given: A part with the member max_safe and one with already camel-cased name Speed.
- When: It is written.
- Then: `max_safe` is written `maxSafe`; type names are unchanged.

### TC-SWR-008 – Port def and usage
- Verifies: REQ-SWR-008
- Given: A part Heater with the declarative port power_on, In, bool.
- When: It is written.
- Then: The text has `port def HeaterPowerOnPort {` with `in powerOn : Boolean;` and the usage `port powerOn : HeaterPowerOnPort;`; the port definition comes before `part def Heater`.

### TC-SWR-009 – In and out features
- Verifies: REQ-SWR-009
- Given: A part Heater with the signature port status(setpoint: Celsius) -> Celsius.
- When: It is written.
- Then: `port def HeaterStatusPort` has `in setpoint : Celsius;` and `out result : Celsius;`, and the part has `port status : HeaterStatusPort;`.

### TC-SWR-010 – Attribute def
- Verifies: REQ-SWR-010
- Given: A unit type Celsius with base float.
- When: It is written.
- Then: The text contains `attribute def Celsius :> Real;` before the first part.

### TC-SWR-011 – Golden text
- Verifies: REQ-SWR-011
- Given: The structure model of the example.
- When: It is written.
- Then: The text is byte-identical to the golden file (four-space indent, LF, one blank line between definitions, ends with one LF).

### TC-SWR-012 – Warning to the Diagnostics
- Verifies: REQ-SWR-012
- Given: A part with the member `start: attribute[int]`.
- When: It is written with a Diagnostics.
- Then: A warning naming `start` is recorded and the text is still written.

### TC-TRN-001 – Same text as the golden file
- Verifies: REQ-TRN-001
- Given: The example model and an output path.
- When: `translate examples/thermostat_structure.pyio` and `translate ... -o out.sysml` are run.
- Then: Without -o the text on standard output equals the golden file; with -o the file equals the golden file and standard output is empty.

### TC-TRN-002 – 0, 1, 2
- Verifies: REQ-TRN-002
- Given: A clean model, a model with an undefined type and a file that cannot be read.
- When: `translate` is run on each.
- Then: The exit codes are 0, 1 and 2; for the model with the error nothing is written to standard output.

### TC-TRN-003 – Path named, exit 2
- Verifies: REQ-TRN-003
- Given: No file nope.pyio.
- When: `translate nope.pyio` is run.
- Then: The path nope.pyio is named and the exit code is 2.

### TC-IFC-002 – Same invariants
- Verifies: IF-002
- Given: The fake structure-model builder (the stand-in of IF-002) and the real reader reading the example.
- When: The same invariant checks run on both.
- Then: Both provide parts, unit types, members in source order and line numbers for every element.

### TC-IFC-004 – Same invariants
- Verifies: IF-004
- Given: The fake problem sink (the stand-in of IF-004) and the real Diagnostics.
- When: The same checks run on both.
- Then: Both keep reporting order, accept the kinds error and warning and refuse others.

### SMOKE-TRN-001 – ACCEPTED
- Verifies: REQ-REF-005
- Given: The example translated by the command line and the real pilot in the container.
- When: `translate` output is checked with the reference check.
- Then: The verdict is ACCEPTED (the structure-only thermostat of OC-1).

### TC-SWR-013 – Each recorded keyword is written in single quotes
- Verifies: REQ-SWR-013
- Given: A part with one member named like each of the 123 SysML keywords the pilot rejects (tests/helpers/sysml_keywords.txt).
- When: The model is written.
- Then: Each member is written as `attribute 'word' : Integer;`.

### TC-SWR-016 – Odd names and package names are quoted, plain names are not
- Verifies: REQ-SWR-013
- Given: A member `größe`, a part `Größe`, a plain member `plain_x`, and models named `1model`, `my-model` and `it's`.
- When: Each model is written.
- Then: `größe` and `Größe` are in single quotes; `plainX` is not; the packages are `'1model'`, `'My-model'` and `'It\'s'`.

### TC-SWR-014 – Camel case rule
- Verifies: REQ-SWR-014
- Given: Members named max_safe, a__b, _x, _, x_, __x__, my_2nd and plain.
- When: They are written.
- Then: The SysML names are maxSafe, aB, _x, _, x_, __x__, my2nd and plain.

### TC-SWR-015 – One error each naming both
- Verifies: REQ-SWR-015
- Given: (1) members max_safe and maxSafe in one part; (2) ports p_q and pQ in one part; (3) a signature port with a parameter result and an output; (4) a part HPowerPort and a part H with a port power.
- When: Each model is written.
- Then: Each gives exactly one error, naming both names (for (3) the name result, for (4) the name HPowerPort).

### TC-SRD-013 – Only the infinite one reported
- Verifies: REQ-SRD-013
- Given: A part with `x: attribute[float] = 1e999` at line 5 and `y: attribute[float] = 1e-5` at line 6.
- When: `read_source` is run.
- Then: One error at line 5 naming x, saying unsupported; none for y.
