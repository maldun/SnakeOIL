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

## Validation criteria (checked in Phase 7)
| ID | Criterion | How we check | Who | Agreement |
|---|---|---|---|---|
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
