# Test requirements: SnakeOIL slice 1

## Groups
| Order | Group | What it covers | Test requirements |
|---|---|---|---|
| 1 | Fakes | – | TR-ENV-001, TR-ENV-002, TR-CHK-003 |
| 2 | Pilot transcripts | – | TR-CHK-001, TR-CHK-002 |
| 3 | Exit codes | – | TR-CHK-004 |
| 4 | Environment | – | TR-GEN-001, TR-GEN-002 |
| 5 | Isolation | – | TR-GEN-003 |

### TR-ENV-001 – Fake tools credibility
- Applies to: TC-ENV-005, TC-ENV-006, TC-ENV-007
- Requirement: REQ-ENV-005
- Group: Fakes
- Kind: setup
- Text: The fake tools shall be executables that record their arguments and exit with a code given by the test.
- Rationale: Real pytest, ruff and mypy would make the tests depend on the tools' own result; the exit code mapping is what is under test.
- Credibility aspect: stand-in fidelity
- Verified by: contract suite
- Status: Draft

### TR-ENV-003 – Recipe and lock inspection credibility
- Applies to: TC-ENV-001, TC-ENV-002
- Requirement: REQ-ENV-001
- Group: Fakes
- Kind: setup
- Text: The recipe and lock checks shall read the committed files as they are and shall not build an image.
- Rationale: Stage 0 checks run in seconds; the real build is SMOKE-ENV-001.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-ENV-002 – Dry-run and engine checks credibility
- Applies to: TC-ENV-003, TC-ENV-004, TC-ENV-008
- Requirement: REQ-ENV-003
- Group: Fakes
- Kind: setup
- Text: The dry-run and engine checks shall run with a fake container engine and shall start no container.
- Rationale: Stage 1 checks must stay below 2 minutes and need no engine (M27).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-CHK-001 – Recorded pilot transcripts credibility
- Applies to: TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-009, TC-CHK-010, TC-CHK-011
- Requirement: REQ-CHK-002
- Group: Pilot transcripts
- Kind: setup
- Text: The recorded pilot transcripts shall be unedited outputs of the pilot release in the pin file, recorded in a real container run, with only the library loading lines removed.
- Rationale: The verdict logic must be tested against the real output format, including a warning-only accepted case (round 03).
- Credibility aspect: stand-in fidelity
- Verified by: contract suite against the real pilot (SMOKE-CHK-001, SMOKE-CHK-002)
- Status: Draft

### TR-CHK-002 – Transcripts credibility
- Applies to: TC-CHK-001, TC-CHK-002, TC-CHK-003
- Requirement: REQ-CHK-002
- Group: Pilot transcripts
- Kind: setup
- Text: The transcripts shall be re-recorded and the tests re-run whenever the pilot release in the pin file changes.
- Rationale: A new pilot release may change message wording or format.
- Credibility aspect: reference accuracy
- Verified by: review
- Status: Draft

### TR-CHK-003 – Fake downloader credibility
- Applies to: TC-CHK-006, TC-CHK-007, TC-CHK-008
- Requirement: REQ-CHK-006
- Group: Fakes
- Kind: setup
- Text: The fake downloader shall raise the same error type as the real downloader on failure and shall never touch the network.
- Rationale: Stage 1 checks run offline (NFR-7 spirit) and must exercise the real error path.
- Credibility aspect: stand-in fidelity
- Verified by: contract suite
- Status: Draft

### TR-CHK-004 – Exit codes 0, 1 and 2 credibility
- Applies to: TC-CHK-004, TC-CHK-005, TC-CHK-008
- Requirement: REQ-CHK-004
- Group: Exit codes
- Kind: unit
- Text: The exit codes 0, 1 and 2 shall be asserted as exact numbers.
- Rationale: Scripts and CI depend on the numbers.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-GEN-001 – Stage 0 and 1 checks credibility
- Applies to: TC-ENV-001, TC-ENV-002, TC-ENV-003, TC-ENV-004, TC-ENV-005, TC-ENV-006, TC-ENV-007, TC-ENV-008, TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-005, TC-CHK-006, TC-CHK-007, TC-CHK-008, TC-CHK-009, TC-CHK-010, TC-CHK-011
- Requirement: REQ-REP-003
- Group: Environment
- Kind: setup
- Text: Stage 0 and 1 checks shall run in the Python 3.12 virtual environment with the tools of `requirements-dev.lock`, without network and without a container engine.
- Rationale: Reproducible and fast (stage 1: under 2 minutes).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-GEN-002 – Smoke checks credibility
- Applies to: SMOKE-ENV-001, SMOKE-CHK-001, SMOKE-CHK-002, SMOKE-CHK-003
- Requirement: REQ-REF-001
- Group: Environment
- Kind: setup
- Text: Smoke checks shall run on the owner's machine with rootless podman 5.7 or newer and network access, using the pins of `tools/pins.toml`.
- Rationale: Reference environment of ASM-001; slow stage 3 checks.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-GEN-003 – Each check credibility
- Applies to: TC-ENV-001, TC-ENV-002, TC-ENV-003, TC-ENV-004, TC-ENV-005, TC-ENV-006, TC-ENV-007, TC-ENV-008, TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-005, TC-CHK-006, TC-CHK-007, TC-CHK-008, TC-CHK-009, TC-CHK-010, TC-CHK-011
- Requirement: REQ-REP-001
- Group: Isolation
- Kind: setup
- Text: Each check shall work in its own temporary folder and leave the project folder unchanged.
- Rationale: Checks must not depend on each other's files.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
