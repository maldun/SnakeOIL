# Test requirements: SnakeOIL slice 1

## Groups
| Order | Group | What it covers | Test requirements |
|---|---|---|---|
| 1 | Fakes | – | TR-ENV-001, TR-ENV-002, TR-CHK-003 |
| 2 | Pilot transcripts | – | TR-CHK-001, TR-CHK-002 |
| 3 | Exit codes | – | TR-CHK-004 |
| 4 | Environment | – | TR-GEN-001, TR-GEN-002 |
| 5 | Isolation | – | TR-GEN-003, TR-SL2-001, TR-SL2-008, TR-SL5-006, TR-SL6-005, TR-SL7-005, TR-SL8-005, TR-SL9-005, TR-A22-002, TR-A23-004, TR-A23-005, TR-A24-001, TR-A25-001, TR-A29-001, TR-A30-001, TR-A32-001, TR-A31-002, TR-A33-001, TR-A34-002, TR-A36-002, TR-A36-003 |
| 6 | Known answers | – | TR-SL2-002, TR-SL2-003, TR-SL5-004, TR-SL5-005, TR-SL6-002, TR-SL6-003, TR-SL7-002, TR-SL7-003, TR-SL8-002, TR-SL8-003, TR-SL8-006, TR-SL9-002, TR-SL9-003, TR-A23-001, TR-A24-002, TR-A25-002, TR-A29-002, TR-A30-002, TR-A32-002, TR-A31-001, TR-A34-001, TR-A35-001, TR-A36-001, TR-A45-001, TR-A48-001, TR-A52-001, TR-A56-001, TR-A59-001, TR-A60-001, TR-A57-001, TR-A66-001 |
| 7 | Golden file | – | TR-SL2-004 |
| 8 | Type check | – | TR-SL2-005, TR-SL5-003, TR-SL6-004, TR-SL7-004, TR-SL8-004, TR-SL9-004 |
| 9 | Contracts | – | TR-SL2-006, TR-A23-002 |
| 10 | Smoke | – | TR-SL2-007 |
| 11 | Stand-in fidelity | – | TR-SL4-001, TR-SL5-001, TR-SL6-001, TR-SL7-001, TR-SL8-001, TR-SL9-001, TR-A23-003 |
| 12 | Reference data | – | TR-SL4-002, TR-SL5-002, TR-A22-001, TR-A24-003 |
| 13 | Demand checks | – | TR-DEM-001, TR-DEM-002, TR-DEM-003, TR-DEM-004, TR-DEM-005 |
| 14 | Connecting checks | The checks of G-CONNECT.VALUE | TR-CON-001, TR-CON-002, TR-CON-003, TR-CON-004, TR-CON-005, TR-CON-006, TR-CON-007, TR-CON-008, TR-CON-009, TR-CON-010, TR-CON-011 |
| 15 | Relation checks | The checks of variant 3 | TR-CON-012, TR-CON-013, TR-CON-014 |
| 16 | Import checks | The checks of G-IMPORT.PAIR | TR-IMP-001, TR-IMP-002, TR-IMP-003, TR-IMP-004, TR-IMP-005, TR-IMP-006 |
| 17 | Replacement checks | The checks of A-92 | TR-RDF-001 |
| 18 | Effect checks | The checks of G-BEHAVIOR.EFFECT | TR-EFF-001, TR-EFF-002, TR-EFF-003, TR-EFF-004, TR-EFF-005, TR-EFF-006, TR-EFF-007, TR-EFF-008, TR-EFF-009 |


### TR-ENV-001 – Fake tools credibility
- Applies to: TC-ENV-005, TC-ENV-006, TC-ENV-007
- Requirement: REQ-ENV-005
- Group: Fakes
- Kind: setup
- Text: The fake tools shall be executables that record their arguments and exit with a code given by the test.
- Rationale: Real pytest, ruff and mypy would make the tests depend on the tools' own result; the exit code mapping is what is under test.
- Credibility aspect: stand-in fidelity
- Verified by: contract suite
- Status: Approved

### TR-ENV-003 – Recipe and lock inspection credibility
- Applies to: TC-ENV-001, TC-ENV-002
- Requirement: REQ-ENV-001
- Group: Fakes
- Kind: setup
- Text: The recipe and lock checks shall read the committed files as they are and shall not build an image.
- Rationale: Stage 0 checks run in seconds; the real build is SMOKE-ENV-001.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-ENV-002 – Dry-run and engine checks credibility
- Applies to: TC-ENV-003, TC-ENV-004, TC-ENV-008
- Requirement: REQ-ENV-003
- Group: Fakes
- Kind: setup
- Text: The dry-run and engine checks shall run with a fake container engine and shall start no container.
- Rationale: Stage 1 checks must stay below 2 minutes and need no engine (M27).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-CHK-001 – Recorded pilot transcripts credibility
- Applies to: TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-009, TC-CHK-010, TC-CHK-011
- Requirement: REQ-CHK-002
- Group: Pilot transcripts
- Kind: setup
- Text: The recorded pilot transcripts shall be unedited outputs of the pilot release in the pin file, recorded in a real container run, with only the library loading lines removed.
- Rationale: The verdict logic must be tested against the real output format, including a warning-only accepted case (round 03).
- Credibility aspect: stand-in fidelity
- Verified by: contract suite against the real pilot (SMOKE-CHK-001, SMOKE-CHK-002)
- Status: Approved

### TR-CHK-002 – Transcripts credibility
- Applies to: TC-CHK-001, TC-CHK-002, TC-CHK-003
- Requirement: REQ-CHK-002
- Group: Pilot transcripts
- Kind: setup
- Text: The transcripts shall be re-recorded and the tests re-run whenever the pilot release in the pin file changes.
- Rationale: A new pilot release may change message wording or format.
- Credibility aspect: reference accuracy
- Verified by: review
- Status: Approved

### TR-CHK-003 – Fake downloader credibility
- Applies to: TC-CHK-006, TC-CHK-007, TC-CHK-008
- Requirement: REQ-CHK-006
- Group: Fakes
- Kind: setup
- Text: The fake downloader shall raise the same error type as the real downloader on failure and shall never touch the network.
- Rationale: Stage 1 checks run offline (NFR-7 spirit) and must exercise the real error path.
- Credibility aspect: stand-in fidelity
- Verified by: contract suite
- Status: Approved

### TR-CHK-004 – Exit codes 0, 1 and 2 credibility
- Applies to: TC-CHK-004, TC-CHK-005, TC-CHK-008
- Requirement: REQ-CHK-004
- Group: Exit codes
- Kind: unit
- Text: The exit codes 0, 1 and 2 shall be asserted as exact numbers.
- Rationale: Scripts and CI depend on the numbers.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-GEN-001 – Stage 0 and 1 checks credibility
- Applies to: TC-ENV-001, TC-ENV-002, TC-ENV-003, TC-ENV-004, TC-ENV-005, TC-ENV-006, TC-ENV-007, TC-ENV-008, TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-005, TC-CHK-006, TC-CHK-007, TC-CHK-008, TC-CHK-009, TC-CHK-010, TC-CHK-011
- Requirement: REQ-REP-003
- Group: Environment
- Kind: setup
- Text: Stage 0 and 1 checks shall run in the Python 3.12 virtual environment with the tools of `requirements-dev.lock`, without network and without a container engine.
- Rationale: Reproducible and fast (stage 1: under 2 minutes).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-GEN-002 – Smoke checks credibility
- Applies to: SMOKE-ENV-001, SMOKE-CHK-001, SMOKE-CHK-002, SMOKE-CHK-003
- Requirement: REQ-REF-001
- Group: Environment
- Kind: setup
- Text: Smoke checks shall run on the owner's machine with rootless podman 5.7 or newer and network access, using the pins of `tools/pins.toml`.
- Rationale: Reference environment of ASM-001; slow stage 3 checks.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-GEN-003 – Each check credibility
- Applies to: TC-ENV-001, TC-ENV-002, TC-ENV-003, TC-ENV-004, TC-ENV-005, TC-ENV-006, TC-ENV-007, TC-ENV-008, TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-005, TC-CHK-006, TC-CHK-007, TC-CHK-008, TC-CHK-009, TC-CHK-010, TC-CHK-011
- Requirement: REQ-REP-001
- Group: Isolation
- Kind: setup
- Text: Each check shall work in its own temporary folder and leave the project folder unchanged.
- Rationale: Checks must not depend on each other's files.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved
### TR-SL2-001 – Slice 2 isolation credibility
- Applies to: TC-LIB-001, TC-LIB-002, TC-LIB-003, TC-LIB-004, TC-LIB-005, TC-LIB-006, TC-DIA-001, TC-DIA-002, TC-DIA-003, TC-DIA-004, TC-DIA-005, TC-DIA-006, TC-DIA-007, TC-RDR-001, TC-RDR-002, TC-RDR-003, TC-RDR-004, TC-RDR-005, TC-RDR-006, TC-SRD-001, TC-SRD-002, TC-SRD-003, TC-SRD-004, TC-SRD-005, TC-SRD-006, TC-SRD-007, TC-SRD-008, TC-SRD-009, TC-SRD-010, TC-SRD-011, TC-SRD-012, TC-SWR-001, TC-SWR-002, TC-SWR-003, TC-SWR-004, TC-SWR-005, TC-SWR-006, TC-SWR-007, TC-SWR-008, TC-SWR-009, TC-SWR-010, TC-SWR-011, TC-SWR-012, TC-WRT-001, TC-WRT-002, TC-TRN-001, TC-TRN-002, TC-TRN-003, TC-LIB-013, TC-LIB-014, TC-SRD-014, TC-SRD-015, TC-SRD-016, TC-SRD-017, TC-SRD-018, TC-SRD-019, TC-SRD-020, TC-SRD-021, TC-SRD-022, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-RDR-011, TC-WRT-006, TC-TRN-004, TC-SWR-017, TC-SWR-018, TC-SWR-019, TC-SWR-020, TC-SWR-021, TC-SWR-022, TC-SWR-023
- Requirement: REQ-SRD-001
- Group: Isolation
- Kind: setup
- Text: The unit and component checks of slice 2 shall run without network and without a container engine, each in its own temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL2-002 – Hand-counted model sources credibility
- Applies to: TC-SRD-001, TC-SRD-002, TC-SRD-003, TC-SRD-004, TC-SRD-005, TC-SRD-006, TC-SRD-007, TC-SRD-008, TC-SRD-009, TC-SRD-010, TC-SRD-011, TC-SRD-012, TC-RDR-001, TC-RDR-002, TC-RDR-003, TC-RDR-004, TC-RDR-005, TC-RDR-006, TC-SRD-014, TC-SRD-015, TC-SRD-016, TC-SRD-017, TC-SRD-018, TC-SRD-019, TC-SRD-020, TC-SRD-021, TC-SRD-022, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-RDR-011
- Requirement: REQ-SRD-002
- Group: Known answers
- Kind: unit
- Text: The model sources of the reader checks shall be complete small files whose expected line numbers are counted by hand and written next to the source.
- Rationale: The line numbers are the contract of IF-002; counting them by the same code would prove nothing.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL2-003 – Exact output text credibility
- Applies to: TC-SWR-001, TC-SWR-002, TC-SWR-003, TC-SWR-004, TC-SWR-005, TC-SWR-006, TC-SWR-007, TC-SWR-008, TC-SWR-009, TC-SWR-010, TC-SWR-011, TC-SWR-012, TC-DIA-003, TC-SWR-017, TC-SWR-018, TC-SWR-019, TC-SWR-020, TC-SWR-021, TC-SWR-022, TC-SWR-023, TC-WRT-006, TC-TRN-004
- Requirement: REQ-SWR-011
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the writer checks and the formatted problem line shall be asserted as exact strings.
- Rationale: The text is the product; any difference matters.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL2-004 – Golden SysML accepted by the pilot credibility
- Applies to: TC-SWR-011, TC-TRN-001, TC-WRT-003, SMOKE-TRN-001, TC-WRT-006, TC-TRN-004, SMOKE-TRN-002
- Requirement: REQ-SWR-011
- Group: Golden file
- Kind: setup
- Text: The golden SysML file shall be a file that the real pilot of the pinned release accepted, and it shall be checked again whenever the pin changes.
- Rationale: A golden file the pilot rejects would make the tests demand invalid output (round 03).
- Credibility aspect: reference accuracy
- Verified by: contract suite against the real pilot (TC-WRT-003)
- Status: Approved

### TR-SL2-005 – Strict type checker settings credibility
- Applies to: TC-LIB-007, TC-LIB-008, TC-LIB-015, TC-LIB-016, TC-LIB-017
- Requirement: REQ-LIB-007
- Group: Type check
- Kind: setup
- Text: The type checks shall use the strict mode of the mypy version in the lock file and shall run on the committed files.
- Rationale: Models must pass the checker people use (FR-1, ASM-7); a looser mode would hide findings.
- Credibility aspect: numerical settings
- Verified by: inspection
- Status: Approved

### TR-SL2-006 – Stand-in and real provider run the same suite credibility
- Applies to: TC-IFC-002, TC-IFC-004
- Requirement: IF-002
- Group: Contracts
- Kind: setup
- Text: Each contract suite shall run the same invariant checks against the stand-in and against the real provider.
- Rationale: Writer checks are built against the stand-in; the suite keeps it honest (decomposition rules).
- Credibility aspect: stand-in fidelity
- Verified by: contract suite
- Status: Approved

### TR-SL2-007 – Slice 2 smoke conditions credibility
- Applies to: TC-WRT-003, SMOKE-TRN-001, SMOKE-TRN-002
- Requirement: REQ-REF-005
- Group: Smoke
- Kind: setup
- Text: The smoke checks of slice 2 shall run on the owner's machine with rootless podman 5.7 or newer, network access and the pins of tools/pins.toml.
- Rationale: Same reference environment as TR-GEN-002.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL2-008 – Marker file proves no execution credibility
- Applies to: TC-RDR-001, TC-SRD-001
- Requirement: REQ-SRD-001
- Group: Isolation
- Kind: setup
- Text: The no-execution checks shall use a model that would leave an observable trace (a written file or a recorded call) if it were run.
- Rationale: Absence of a trace is the only evidence that the model was not executed.
- Credibility aspect: power and false-alarm rate
- Verified by: mutation
- Status: Approved
### TR-SL2-009 – Recorded keyword list credibility
- Applies to: TC-SWR-013
- Requirement: REQ-SWR-013
- Group: Golden file
- Kind: setup
- Text: The list of keywords used by the name checks shall be recorded from the real pilot of the pinned release, and re-recorded when the pin changes.
- Rationale: A made-up list would test our own guess, not the pilot (round of 2026-11-16: 123 of 126 tried words rejected).
- Credibility aspect: reference accuracy
- Verified by: contract suite against the real pilot (keyword spike)
- Status: Approved

### TR-SL2-010 – Names and defaults as known answers credibility
- Applies to: TC-SWR-014, TC-SWR-015, TC-SWR-016, TC-SRD-013
- Requirement: REQ-SWR-014
- Group: Known answers
- Kind: unit
- Text: The expected names, the collision messages and the rejected default of the name checks shall be asserted as exact values written next to the inputs.
- Rationale: The rules are small and exact; any difference matters (findings F-5, F-6).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved
### TR-SL3-001 – Slice 3 isolation credibility
- Applies to: TC-IFC-006, TC-LIB-009, TC-LIB-010, TC-LIB-011, TC-RDR-007, TC-RDR-008, TC-RDR-009, TC-RDR-010, TC-RQR-001, TC-RQR-002, TC-RQR-003, TC-RQR-004, TC-RQR-005, TC-RQR-006, TC-RQR-007, TC-RQR-008, TC-RQR-009, TC-RQR-010, TC-RQR-011, TC-RQR-012, TC-RQR-013, TC-RQR-014, TC-RQR-015, TC-RQR-016, TC-RQR-017, TC-RQR-018, TC-RQR-019, TC-RQR-020, TC-RQR-021, TC-RQR-022, TC-RQR-023, TC-RQR-024, TC-RQR-025, TC-RQR-026, TC-RQR-027, TC-RQR-028, TC-RQR-029, TC-RQR-030, TC-RQR-031, TC-RQT-001, TC-RQT-002, TC-RQT-003, TC-RQT-004, TC-RQT-005, TC-RQW-001, TC-RQW-002, TC-RQW-003, TC-RQW-004, TC-RQW-005, TC-RQW-006, TC-RQW-007, TC-RQW-008, TC-RQW-009, TC-RQW-010, TC-RQW-011, TC-RQW-012, TC-RQW-013, TC-RQW-014, TC-RQW-015, TC-SYN-004, TC-SYN-005, TC-SYN-008, TC-SYN-011, TC-WRT-004, TC-WRT-005
- Requirement: REQ-RQR-001
- Group: Isolation
- Kind: setup
- Text: The unit and component checks of slice 3 shall run without network and without a container engine, each in its own temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL3-002 – Hand-counted requirement sources credibility
- Applies to: TC-IFC-006, TC-RDR-007, TC-RDR-008, TC-RDR-009, TC-RDR-010, TC-RQR-001, TC-RQR-002, TC-RQR-003, TC-RQR-004, TC-RQR-005, TC-RQR-006, TC-RQR-007, TC-RQR-008, TC-RQR-009, TC-RQR-010, TC-RQR-011, TC-RQR-012, TC-RQR-013, TC-RQR-014, TC-RQR-015, TC-RQR-016, TC-RQR-017, TC-RQR-018, TC-RQR-019, TC-RQR-020, TC-RQR-021, TC-RQR-022, TC-RQR-023, TC-RQR-024, TC-RQR-025, TC-RQR-026, TC-RQR-027, TC-RQR-028, TC-RQR-029, TC-RQR-030, TC-RQR-031
- Requirement: REQ-RQR-001
- Group: Known answers
- Kind: unit
- Text: The model sources of the reader checks shall be complete small files whose expected line numbers and expression trees are written next to the source and counted by hand.
- Rationale: The line numbers and the trees are the contract of IF-006; computing them with the same code would prove nothing.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL3-003 – Exact requirement text credibility
- Applies to: TC-RQT-001, TC-RQT-003, TC-RQT-004, TC-RQT-005, TC-RQW-001, TC-RQW-002, TC-RQW-003, TC-RQW-004, TC-RQW-005, TC-RQW-006, TC-RQW-007, TC-RQW-008, TC-RQW-009, TC-RQW-010, TC-RQW-011, TC-RQW-012, TC-RQW-013, TC-RQW-014, TC-RQW-015, TC-SYN-004, TC-SYN-005, TC-SYN-008, TC-SYN-011
- Requirement: REQ-RQW-010
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the requirement checks shall be asserted as exact strings, including every parenthesis.
- Rationale: The text is the product; the parenthesization rule is the part most likely to be wrong by a character.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL3-004 – Golden requirements file accepted by the pilot credibility
- Applies to: TC-WRT-004, TC-RQT-002, SMOKE-RQT-001
- Requirement: REQ-WRT-004
- Group: Golden file
- Kind: setup
- Text: The golden SysML file of the example with requirements shall be a file that the real pilot of the pinned release accepted, and it shall be checked again whenever the pin changes.
- Rationale: A golden file the pilot rejects would make the tests demand invalid output (round 03).
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-SL3-005 – Strict type check of the example with requirements credibility
- Applies to: TC-LIB-012
- Requirement: REQ-LIB-012
- Group: Type check
- Kind: setup
- Text: The type check shall use the strict mode of the mypy version in the lock file on a copy of the committed example.
- Rationale: Models must pass the checker people use (FR-1).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL3-006 – Requirement model stand-in and reader credibility
- Applies to: TC-IFC-006
- Requirement: IF-006
- Group: Contracts
- Kind: setup
- Text: The contract suite of IF-006 shall run the same invariant checks against the stand-in and against the real reader, and the reader shall equal the stand-in for the example.
- Rationale: The writer checks are built against the stand-in; the suite keeps it honest.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-SL3-007 – Slice 3 smoke conditions credibility
- Applies to: SMOKE-RQT-001
- Requirement: REQ-RQT-002
- Group: Smoke
- Kind: setup
- Text: The smoke check of slice 3 shall run on the owner's machine with rootless podman 5.7 or newer, network access and the pins of tools/pins.toml.
- Rationale: Same reference environment as TR-GEN-002.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL4-001 – Lamp example is a faithful stand-in credibility
- Applies to: TC-LIB-017, TC-RDR-011, TC-WRT-006, TC-TRN-004, SMOKE-TRN-002
- Requirement: REQ-STR-014
- Group: Stand-in fidelity
- Kind: setup
- Text: The lamp example shall use every structure construct of the Flashlight structure half (attribute definitions, port definitions with an out feature, typed and conjugated ports, nested part usages, one interface) and no other construct.
- Rationale: The committed checks cannot use the OMG file (EPL-2.0, never committed, owner decision 2026-11-16); the look-alike must stand for it, so that a pass means the same constructs work.
- Credibility aspect: stand-in fidelity
- Verified by: review of the example against third_party/omg-examples (Flashlight Example.sysml) at the plan gate
- Status: Approved

### TR-SL4-002 – Flashlight reference data credibility
- Applies to: TC-REF-004
- Requirement: REQ-REF-004
- Group: Reference data
- Kind: setup
- Text: The Flashlight check shall use the example of the pinned release fetched by the fetch script and the pilot of the pinned release, and shall be skipped, not passed, if the example is absent.
- Rationale: The check must not claim acceptance of a file it did not read; the pin makes the result repeatable.
- Credibility aspect: reference accuracy
- Verified by: the check reads the pin file and skips with a message if the example folder is missing
- Status: Approved

### TR-SL5-001 – Action look-alike is a faithful stand-in credibility
- Applies to: TC-LIB-021, TC-RDR-012, TC-WRT-007, TC-TRN-005, SMOKE-TRN-003
- Requirement: REQ-STR-016
- Group: Stand-in fidelity
- Kind: setup
- Text: The action look-alike `examples/lamp_actions.pyoil` shall use every action construct of the Flashlight example (an action with nested actions, typed and untyped parameters, succession flows, a package-level action usage, performs with bindings in parts, performs in interfaces) and no other construct.
- Rationale: The committed checks cannot use the OMG file (EPL-2.0, never committed, owner decision 2026-11-16); the look-alike must stand for it, so that a pass means the same constructs work. Its golden text was accepted by the real pilot on 2026-11-27 (release 2026-09.1).
- Credibility aspect: stand-in fidelity
- Verified by: review of the example against third_party/omg-examples (Flashlight Example.sysml) at the plan gate
- Status: Approved

### TR-SL5-002 – Flashlight full reference data credibility
- Applies to: TC-REF-004
- Requirement: REQ-REF-004
- Group: Reference data
- Kind: setup
- Text: The extended Flashlight check (structure and actions) shall use the example of the pinned release fetched by the fetch script and the pilot of the pinned release, and shall be skipped, not passed, if the example is absent; its only allowed differences to the example are the deviations recorded in docs/deviations.md.
- Rationale: Same as TR-SL4-002; the slice 5 extension adds the action half and the class-plus-instance form (D-7).
- Credibility aspect: reference accuracy
- Verified by: the check reads the pin file and skips with a message if the example folder is missing
- Status: Approved

### TR-SL5-003 – Action type check credibility
- Applies to: TC-LIB-019, TC-LIB-020, TC-LIB-021
- Requirement: REQ-LIB-021
- Group: Type check
- Kind: setup
- Text: The type checks of the action forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project.
- Rationale: Models must pass the checkers people use (FR-1, OC-2); the bare `In` annotation and a port name used in a perform binding are the two forms the checker may reject (spike in T-24: mypy accepts both, ruff reports F821 for the port name; decision of maldun 2026-11-27: the bindings carry `# noqa: F821`, deviation D-8).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL5-004 – Located model sources credibility
- Applies to: TC-SRD-030, TC-SRD-031, TC-SRD-032, TC-SRD-033, TC-SRD-034, TC-SRD-035, TC-SRD-036, TC-SRD-037, TC-SRD-038, TC-SRD-039, TC-SRD-040, TC-SRD-041, TC-SRD-042, TC-SRD-043, TC-SRD-044, TC-SRD-045, TC-SRD-046, TC-RDR-012
- Requirement: REQ-SRD-029
- Group: Known answers
- Kind: unit
- Text: The model sources of the action reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v3; reading them from the reader's own output would prove nothing. Locating the snippet in the source is an independent count that does not break when the sources change.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL5-005 – Exact action text credibility
- Applies to: TC-SWR-024, TC-SWR-025, TC-SWR-026, TC-SWR-027, TC-SWR-028, TC-SWR-029, TC-SWR-030, TC-SWR-031, TC-SWR-032, TC-SWR-033
- Requirement: REQ-SWR-022
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the action writer checks shall be asserted as exact strings, including indentation, and the problems of the collision and reserved-name checks by kind, name and line.
- Rationale: The text is the product; any difference matters (same as TR-SL2-003). The golden text of the whole look-alike is covered by TR-SL5-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL5-006 – Slice 5 isolation credibility
- Applies to: TC-LIB-018, TC-SRD-030, TC-SRD-031, TC-SRD-032, TC-SRD-033, TC-SRD-034, TC-SRD-035, TC-SRD-036, TC-SRD-037, TC-SRD-038, TC-SRD-039, TC-SRD-040, TC-SRD-041, TC-SRD-042, TC-SRD-043, TC-SRD-044, TC-SRD-045, TC-SRD-046, TC-SWR-024, TC-SWR-025, TC-SWR-026, TC-SWR-027, TC-SWR-028, TC-SWR-029, TC-SWR-030, TC-SWR-031, TC-SWR-032, TC-SWR-033
- Requirement: REQ-SRD-029
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 5 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL6-001 – Snake model is a faithful stand-in credibility
- Applies to: TC-LIB-024, TC-RDR-013, TC-WRT-008, TC-TRN-006, SMOKE-TRN-004, TC-REF-006
- Requirement: REQ-REF-006
- Group: Stand-in fidelity
- Kind: setup
- Text: The Snake model `examples/snake.pyoil` shall use every state machine construct of REQ-BEH-001 to REQ-BEH-006 (a machine with a subject, an initial state, states with entry and exit actions, transitions with a guard; the trigger lambda is covered by the unit checks TC-SRD-051, TC-SWR-037 and TC-LIB-023) and the structure forms of the Snake sketch of round 01, and no other construct.
- Rationale: The Snake model is the acceptance example of G-MVP.SNAKE (OC-1, OC-2); it must stand for the whole state machine vocabulary, so that a pass means all forms work. Its golden text is accepted by the real pilot (PRT-12, release 2026-09.1).
- Credibility aspect: stand-in fidelity
- Verified by: review of the example against `prototype/rounds/01/snake_sketch.pyoil` at the plan gate
- Status: Approved

### TR-SL6-002 – Located state machine sources credibility
- Applies to: TC-SRD-047, TC-SRD-048, TC-SRD-049, TC-SRD-050, TC-SRD-051, TC-SRD-052, TC-SRD-053, TC-SRD-054, TC-SRD-055, TC-SRD-056, TC-SRD-057, TC-SRD-058, TC-RDR-013
- Requirement: REQ-SRD-047
- Group: Known answers
- Kind: unit
- Text: The model sources of the state machine reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v4; reading them from the reader's own output would prove nothing (same as TR-SL5-004).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL6-003 – Exact state text credibility
- Applies to: TC-SWR-034, TC-SWR-035, TC-SWR-036, TC-SWR-037, TC-SWR-038, TC-SWR-039, TC-BEH-001, TC-BEH-002, TC-BEH-003, TC-BEH-004, TC-BEH-005, TC-BEH-006, TC-SWR-040
- Requirement: REQ-SWR-030
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the state machine writer checks shall be asserted as exact strings, including indentation and the comment of an action, and the problems of the name checks by kind, name and line.
- Rationale: The text is the product; any difference matters (same as TR-SL2-003 and TR-SL5-005). The golden text of the whole Snake model is covered by TR-SL6-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL6-004 – State machine type check credibility
- Applies to: TC-LIB-023, TC-LIB-024
- Requirement: REQ-LIB-024
- Group: Type check
- Kind: setup
- Text: The type checks of the state machine forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are a lambda trigger that reads a feature of the subject (`g.key_in`), a guard function whose parameter has no annotation, and the class attributes `subject` and `initial`; the spike of T-29 settles them.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL6-005 – Slice 6 isolation credibility
- Applies to: TC-LIB-022, TC-SRD-047, TC-SRD-048, TC-SRD-049, TC-SRD-050, TC-SRD-051, TC-SRD-052, TC-SRD-053, TC-SRD-054, TC-SRD-055, TC-SRD-056, TC-SRD-057, TC-SRD-058, TC-SWR-040, TC-SWR-034, TC-SWR-035, TC-SWR-036, TC-SWR-037, TC-SWR-038, TC-SWR-039
- Requirement: REQ-SRD-047
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 6 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL7-001 – Corpus examples are faithful stand-ins credibility
- Applies to: TC-LIB-029, TC-RDR-014, TC-WRT-009, TC-TRN-007, SMOKE-TRN-005, TC-REF-007
- Requirement: REQ-REF-007
- Group: Stand-in fidelity
- Kind: setup
- Text: The four examples `examples/corpus_parts.pyoil`, `corpus_generalization.pyoil`, `corpus_subsetting.pyoil` and `corpus_redefinition.pyoil` shall hold every structure form of REQ-SYN-023 to REQ-SYN-029 and the same elements as OMG training lessons 02 to 05, with the deviations of `docs/deviations.md` (the named redefinition instead of the anonymous one, D-11) as the only differences, and no other construct.
- Rationale: The examples are the acceptance examples of slice 7 (OC-1, OC-2 of G-MVP.CORPUS); a pass has to mean that the OMG forms work. The golden texts are the target forms accepted by the real pilot (PRT-13 to PRT-17, release 2026-09.1).
- Credibility aspect: stand-in fidelity
- Verified by: review of the examples against the OMG files in `third_party/omg-examples/` at the plan gate
- Status: Approved

### TR-SL7-002 – Located structure form sources credibility
- Applies to: TC-SRD-059, TC-SRD-060, TC-SRD-061, TC-SRD-062, TC-SRD-063, TC-SRD-064, TC-SRD-065, TC-SRD-066, TC-SRD-067, TC-SRD-068, TC-SRD-069, TC-SRD-070, TC-RDR-014
- Requirement: REQ-SRD-059
- Group: Known answers
- Kind: unit
- Text: The model sources of the structure form reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v5; reading them from the reader's own output would prove nothing (same as TR-SL5-004 and TR-SL6-002).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL7-003 – Exact structure form text credibility
- Applies to: TC-SWR-041, TC-SWR-042, TC-SWR-043, TC-SWR-044, TC-SWR-045, TC-SWR-046, TC-SWR-047, TC-TRN-007
- Requirement: REQ-SWR-037
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the structure form writer checks shall be asserted as exact strings, including indentation, the order of keywords (`ref part`, `abstract part def`, `:>`, the multiplicity directly after the type, then `subsets` or `redefines`) and the separators.
- Rationale: The text is the product; any difference matters (same as TR-SL2-003, TR-SL5-005 and TR-SL6-003). The golden texts of the whole examples are covered by TR-SL7-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL7-004 – Structure form type check credibility
- Applies to: TC-LIB-025, TC-LIB-026, TC-LIB-027, TC-LIB-028, TC-LIB-029
- Requirement: REQ-LIB-028
- Group: Type check
- Kind: setup
- Text: The type checks of the structure forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are the literal bounds of Many, the string argument of subsets, the argument `Vehicle.eng` of redefines, a redefinition with a more special type and several part bases; the spike of 2026-11-28 settled the first two, T-34 settles the rest.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL7-005 – Slice 7 isolation credibility
- Applies to: TC-LIB-025, TC-LIB-026, TC-LIB-027, TC-SRD-059, TC-SRD-060, TC-SRD-061, TC-SRD-062, TC-SRD-063, TC-SRD-064, TC-SRD-065, TC-SRD-066, TC-SRD-067, TC-SRD-068, TC-SRD-069, TC-SRD-070, TC-SWR-041, TC-SWR-042, TC-SWR-043, TC-SWR-044, TC-SWR-045, TC-SWR-046, TC-SWR-047
- Requirement: REQ-SRD-059
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 7 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL8-001 – Package examples are faithful stand-ins credibility
- Applies to: TC-LIB-033, TC-RDR-015, TC-WRT-010, TC-TRN-008, SMOKE-TRN-006, TC-REF-008
- Requirement: REQ-REF-008
- Group: Stand-in fidelity
- Kind: setup
- Text: The three examples `examples/corpus_packages.pyoil`, `corpus_comments.pyoil` and `corpus_documentation.pyoil` shall hold every package form of REQ-SYN-030 to REQ-SYN-037 and the same elements as the three files of OMG training lesson 01, with the deviation of `docs/deviations.md` (no keyword on an alias, D-13) as the only difference, and no other construct.
- Rationale: The examples are the acceptance examples of slice 8 (OC-1, OC-2 of G-MVP.CORPUS); a pass has to mean that the OMG forms work. The golden texts are accepted by the real pilot (spike of 2026-11-29, release 2026-09.1). The library names of the stubs `snakeoil.lib.isq` and `scalar_values` exist in the pilot's library, so that the stubs do not invent names.
- Credibility aspect: stand-in fidelity
- Verified by: review of the examples against the OMG files in `third_party/omg-examples/` at the plan gate
- Status: Approved

### TR-SL8-002 – Located package form sources credibility
- Applies to: TC-SRD-071, TC-SRD-072, TC-SRD-073, TC-SRD-074, TC-SRD-075, TC-SRD-076, TC-SRD-077, TC-SRD-078, TC-SRD-079, TC-SRD-080, TC-SRD-081, TC-SRD-082, TC-SRD-083, TC-SRD-084, TC-SRD-085, TC-RDR-015, TC-SRD-086, TC-SRD-087, TC-SRD-088, TC-SRD-089, TC-SRD-090, TC-SRD-091, TC-SRD-092, TC-SRD-093, TC-SRD-094, TC-SRD-095, TC-SRD-096, TC-SRD-097, TC-SRD-098, TC-SRD-099
- Requirement: REQ-SRD-071
- Group: Known answers
- Kind: unit
- Text: The model sources of the package form reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v6; reading them from the reader's own output would prove nothing (same as TR-SL7-002).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL8-003 – Exact package form text credibility
- Applies to: TC-SWR-048, TC-SWR-049, TC-SWR-050, TC-SWR-051, TC-SWR-052, TC-SWR-053, TC-SWR-054, TC-SWR-055, TC-SWR-056, TC-SWR-057, TC-TRN-008, TC-WRT-010, TC-SWR-058, TC-SWR-059, TC-SWR-060
- Requirement: REQ-SWR-044
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the package form writer checks shall be asserted as exact strings, including indentation, the order of the elements of a package (documentation, imports, definitions, aliases, comments), the keywords (`private`, `public`, `alias ... for`, `comment about`) and the blank lines.
- Rationale: The text is the product; any difference matters (same as TR-SL7-003). The golden texts of the whole examples are covered by TR-SL8-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL8-004 – Package form type check credibility
- Applies to: TC-LIB-030, TC-LIB-031, TC-LIB-032, TC-LIB-033
- Requirement: REQ-LIB-033
- Group: Type check
- Kind: setup
- Text: The type checks of the package forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project, and the stubs of `snakeoil.lib` shall be found as in an installed package.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are the module alias `isq.TorqueValue` as a type, an alias assignment as a type, `public_import` and a `comment` call as a statement; the spike of 2026-11-29 settled them for a stub, T-39 settles them for the package.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL8-005 – Slice 8 isolation credibility
- Applies to: TC-LIB-030, TC-LIB-031, TC-LIB-032, TC-LIB-033, TC-SRD-071, TC-SRD-072, TC-SRD-073, TC-SRD-074, TC-SRD-075, TC-SRD-076, TC-SRD-077, TC-SRD-078, TC-SRD-079, TC-SRD-080, TC-SRD-081, TC-SRD-082, TC-SRD-083, TC-SRD-084, TC-SRD-085, TC-SWR-048, TC-SWR-049, TC-SWR-050, TC-SWR-051, TC-SWR-052, TC-SWR-053, TC-SWR-054, TC-SWR-055, TC-SWR-056, TC-SWR-057, TC-SRD-086, TC-SRD-087, TC-SRD-088, TC-SRD-089, TC-SRD-090, TC-SRD-091, TC-SRD-092, TC-SRD-093, TC-SRD-094, TC-SRD-095, TC-SRD-096, TC-SRD-097, TC-SRD-098, TC-SWR-058, TC-SWR-059, TC-SRD-099, TC-SWR-060
- Requirement: REQ-SRD-071
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 8 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL8-006 – Golden files changed by the documentation amendment credibility
- Applies to: TC-TRN-007, TC-TRN-008, TC-WRT-009, TC-WRT-010
- Requirement: REQ-SYN-035
- Group: Known answers
- Kind: setup
- Text: Every golden text of an earlier slice that the amendment for REQ-SYN-035 changes shall differ from its previous version by added `doc` blocks only, and each added block shall repeat the docstring of the source class or module word for word.
- Rationale: The change of the goldens is a consequence of the decision of maldun of 2026-11-29 (docstrings are documentation); it must not hide any other change of the expected output. Checked by a diff of the old and the new golden file with the `doc` blocks removed.
- Credibility aspect: reference accuracy
- Verified by: diff of each changed golden file at the plan gate
- Status: Approved

### TR-SL8-007 – Golden files changed by amendment A-21 credibility
- Applies to: TC-TRN-001, TC-SWR-011, TC-IFC-002, TC-RQT-002, TC-WRT-004, TC-TRN-005, TC-WRT-007, TC-TRN-006, TC-WRT-008
- Requirement: REQ-SRD-080, REQ-SWR-049
- Group: Known answers
- Kind: setup
- Text: Every golden text that amendment A-21 changes shall differ from its previous version by added `doc` blocks only (with the body braces a unit type needs for it), and each added block shall repeat the docstring of the source class word for word.
- Rationale: The four goldens (thermostat, thermostat_structure, lamp_actions, snake) change because maldun decided on 2026-11-30 that the docstrings of all elements are documentation; the change must not hide any other change of the expected output (as TR-SL8-006).
- Credibility aspect: reference accuracy
- Verified by: diff of each changed golden file at the plan gate (printed by install-a21.sh)
- Status: Approved

### TR-SL9-001 – Derivation example is a faithful stand-in credibility
- Applies to: TC-LIB-035, TC-RDR-016, TC-WRT-011, TC-TRN-009, SMOKE-TRN-007, TC-REF-009
- Requirement: REQ-REF-009
- Group: Stand-in fidelity
- Kind: setup
- Text: The example `examples/corpus_derivation.pyoil` shall hold every form of REQ-SYN-038 to REQ-SYN-042 and the same kinds of elements as the OMG RequirementDerivationExample (requirement definitions, a derivation connection definition with one original and two derived ends, part definitions, a part usage with two nested usages, a context with a reference, three satisfy declarations and a derivation usage), with the deviations of `docs/deviations.md` only.
- Rationale: The example is the acceptance example of slice 9 (OC-1, OC-2 of G-MVP.CORPUS); a pass has to mean that the OMG forms work. The golden text and the target of the OMG file are accepted by the real pilot (spike of 2026-12-01, release 2026-09.1). The names are the original's own, the structure is the OMG one.
- Credibility aspect: stand-in fidelity
- Verified by: review of the example against `RequirementDerivationExample.sysml` in `third_party/omg-examples/` at the plan gate
- Status: Approved

### TR-SL9-002 – Located derivation form sources credibility
- Applies to: TC-SRD-100, TC-SRD-101, TC-SRD-102, TC-SRD-103, TC-SRD-104, TC-SRD-105, TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-109, TC-SRD-110, TC-SRD-111, TC-SRD-112, TC-RDR-016
- Requirement: REQ-SRD-095
- Group: Known answers
- Kind: unit
- Text: The model sources of the derivation form reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v8; reading them from the reader's own output would prove nothing (same as TR-SL8-002).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL9-003 – Exact derivation form text credibility
- Applies to: TC-SWR-061, TC-SWR-062, TC-SWR-063, TC-SWR-064, TC-SWR-065, TC-SWR-066, TC-SWR-067, TC-SWR-068, TC-TRN-009, TC-WRT-011
- Requirement: REQ-SWR-055
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the derivation form writer checks shall be asserted as exact strings, including indentation, the order of the blocks of a package, the metadata prefixes (`#derivation`, `#original`, `#derive`), the keywords (`ref :>>`, `satisfy requirement ... by`, `::>`) and the blank lines.
- Rationale: The text is the product; any difference matters (same as TR-SL8-003). The golden text of the whole example is covered by TR-SL9-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-SL9-004 – Derivation form type check credibility
- Applies to: TC-LIB-034, TC-LIB-035
- Requirement: REQ-LIB-034
- Group: Type check
- Kind: setup
- Text: The type checks of the derivation forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project, and the names of `snakeoil` shall be found as in an installed package.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are a class body that reads a module-level name (`vehicle = ref(vehicle)`), a call statement for the anonymous derivation, and `Original[R]` and `Derived[R]` as annotations; the spike of 2026-12-01 settled them for a stand-in vocabulary, T-44 settles them for the package.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-SL9-005 – Slice 9 isolation credibility
- Applies to: TC-LIB-034, TC-SRD-100, TC-SRD-101, TC-SRD-102, TC-SRD-103, TC-SRD-104, TC-SRD-105, TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-109, TC-SRD-110, TC-SRD-111, TC-SRD-112, TC-SWR-061, TC-SWR-062, TC-SWR-063, TC-SWR-064, TC-SWR-065, TC-SWR-066, TC-SWR-067, TC-SWR-068
- Requirement: REQ-SRD-095
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 9 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A22-001 – OMG ports reference data credibility
- Applies to: TC-REF-010
- Requirement: REQ-REF-010
- Group: Reference data
- Kind: setup
- Text: The check of the OMG examples shall use the ports in `third_party/omg-ports/` of the examples of the pinned release and the pilot of that release, shall be skipped, not passed, for a port that is absent, and shall allow no difference to the example except the deviations recorded in docs/deviations.md.
- Rationale: The OMG files and their ports are EPL-2.0 and never committed (owner decision 2026-11-16); a pass must not claim a file that was not read. The listed names show that the example's own declarations are there; whether the structure is the same is confirmed by a person.
- Credibility aspect: reference accuracy
- Verified by: review of each port and its translation against the OMG file by a SysML-literate person
- Status: Approved

### TR-A22-002 – A-22 isolation credibility
- Applies to: TC-SRD-113, TC-TRN-010, TC-SWR-014
- Requirement: REQ-SRD-108
- Group: Isolation
- Kind: setup
- Text: The unit checks of A-22 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A23-001 – A-23 known answers
- Applies to: TC-SYN-001, TC-SYN-002, TC-SYN-003, TC-SYN-006, TC-SYN-007, TC-SYN-009, TC-SYN-010, TC-STR-001, TC-STR-002, TC-STR-003, TC-STR-004, TC-STR-005, TC-STR-006, TC-STR-007, TC-STR-008, TC-STR-009, TC-STR-010, TC-DGN-001, TC-DGN-002, TC-DGN-003, TC-DGN-004, TC-DGN-005, TC-REP-001, TC-REP-002, TC-REP-003, TC-REP-004, TC-REF-001, TC-REF-002, TC-REF-003, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-SWR-023
- Requirement: REQ-STR-001
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines, messages and exit codes of these checks shall be written by hand in the check, from the scenario, and not taken from a run of the product.
- Rationale: An expected value copied from the product only repeats it.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A23-002 – A-23 contract suites
- Applies to: TC-IFC-001, TC-IFC-003, TC-IFC-005, TC-IFC-007, TC-IFC-008
- Requirement: IF-001
- Group: Contracts
- Kind: setup
- Text: Each contract suite shall run the same checks against the stand-in and against the real provider, and each stand-in shall be built from hand-written or recorded data without calling the provider.
- Rationale: A stand-in that calls the provider cannot disagree with it.
- Credibility aspect: stand-in fidelity
- Verified by: inspection
- Status: Approved

### TR-A23-003 – A-23 integration steps
- Applies to: TC-INT-001, TC-INT-002, TC-INT-003, TC-INT-004, TC-INT-005, TC-INT-006, TC-INT-007, TC-INT-008, TC-INT-009, TC-INT-010, TC-INT-011, TC-INT-012, TC-INT-013, TC-INT-014, TC-INT-015
- Requirement: IF-002
- Group: Stand-in fidelity
- Kind: setup
- Text: An integration step shall use the real parts of its own and earlier steps and stand-ins for the later ones; where the code offers no way to swap a part, the step shall compare that part's share of the result with its stand-in's.
- Rationale: The readers and writers of one node call each other directly; a step cannot always replace one in a running translation. This limit is accepted rather than changing the code.
- Credibility aspect: stand-in fidelity
- Verified by: inspection
- Status: Approved

### TR-A23-004 – A-23 ability to fail
- Applies to: TC-SYN-001, TC-SYN-002, TC-SYN-003, TC-SYN-006, TC-SYN-007, TC-SYN-009, TC-SYN-010, TC-STR-001, TC-STR-002, TC-STR-003, TC-STR-004, TC-STR-005, TC-STR-006, TC-STR-007, TC-STR-008, TC-STR-009, TC-STR-010, TC-DGN-001, TC-DGN-002, TC-DGN-003, TC-DGN-004, TC-DGN-005, TC-REP-001, TC-REP-002, TC-REP-003, TC-REP-004, TC-REF-001, TC-REF-002, TC-REF-003, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-SWR-023, TC-IFC-001, TC-IFC-003, TC-IFC-005, TC-IFC-007, TC-IFC-008, TC-INT-001, TC-INT-002, TC-INT-003, TC-INT-004, TC-INT-005, TC-INT-006, TC-INT-007, TC-INT-008, TC-INT-009, TC-INT-010, TC-INT-011, TC-INT-012, TC-INT-013, TC-INT-014, TC-INT-015
- Requirement: REQ-DGN-001
- Group: Isolation
- Kind: setup
- Text: Because the product already exists, each new check shall be shown to fail once against a deliberately broken expected value, stand-in or copy of the product, and the run shall be recorded in the implementation log.
- Rationale: These checks cannot be red before the code; without this they could pass whatever the product does.
- Credibility aspect: power and false-alarm rate
- Verified by: mutation
- Status: Approved

### TR-A23-005 – A-23 isolation
- Applies to: TC-SYN-001, TC-SYN-002, TC-SYN-003, TC-SYN-006, TC-SYN-007, TC-SYN-009, TC-SYN-010, TC-STR-001, TC-STR-002, TC-STR-003, TC-STR-004, TC-STR-005, TC-STR-006, TC-STR-007, TC-STR-008, TC-STR-009, TC-STR-010, TC-DGN-001, TC-DGN-002, TC-DGN-003, TC-DGN-004, TC-DGN-005, TC-REP-001, TC-REP-002, TC-REP-003, TC-REP-004, TC-REF-001, TC-REF-002, TC-REF-003, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-SWR-023, TC-IFC-001, TC-IFC-003, TC-IFC-005, TC-IFC-007, TC-IFC-008, TC-INT-001, TC-INT-002, TC-INT-003, TC-INT-004, TC-INT-005, TC-INT-006, TC-INT-007, TC-INT-008, TC-INT-009, TC-INT-010, TC-INT-011, TC-INT-012, TC-INT-013, TC-INT-014, TC-INT-015
- Requirement: REQ-REP-002
- Group: Isolation
- Kind: setup
- Text: The stage 0 and 1 checks of A-23 shall run without network and without a container engine and write no file outside a temporary folder; only the pilot parts of TC-INT-007 and TC-INT-015 are marked large and use the pinned real pilot.
- Rationale: Stage 1 stays below 2 minutes (M27).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A24-001 – A-24 isolation credibility
- Applies to: TC-SRD-114, TC-SRD-115, TC-SRD-116, TC-SRD-117, TC-SRD-118, TC-SRD-119, TC-SRD-120, TC-SRD-121, TC-SRD-122, TC-SRD-123, TC-RQR-032, TC-RQR-033, TC-RQR-034, TC-RQR-035, TC-RQR-036, TC-RQR-037, TC-SRD-125, TC-SRD-126, TC-SRD-127, TC-SRD-128, TC-SRD-129, TC-SRD-130, TC-TRN-011
- Requirement: REQ-SRD-109
- Group: Isolation
- Kind: setup
- Text: The checks of A-24 shall run without network and without a container engine, build their models from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A24-002 – A-24 known answers
- Applies to: TC-SRD-114, TC-SRD-115, TC-SRD-116, TC-SRD-117, TC-SRD-118, TC-SRD-119, TC-SRD-120, TC-SRD-121, TC-SRD-122, TC-SRD-123, TC-RQR-032, TC-RQR-033, TC-RQR-034, TC-RQR-035, TC-RQR-036, TC-RQR-037, TC-SRD-125, TC-SRD-126, TC-SRD-127, TC-SRD-128, TC-SRD-129, TC-SRD-130, TC-TRN-011
- Requirement: REQ-SRD-109
- Group: Known answers
- Kind: unit
- Text: Each check shall compare the complete list of problems, by kind and line, with the expected one, and look for the named elements in the message, not for its wording.
- Rationale: A check that only finds one expected problem would pass with a second, misleading one.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A24-003 – Large acceptance checks in the stages
- Applies to: TC-REF-004, TC-REF-010
- Requirement: REQ-REF-010
- Group: Reference data
- Kind: setup
- Text: Stage 3 of stages.yaml, which the merge requires, shall run every check marked large under tests/acceptance through tools/no_skips.py, so that a skipped check fails the step (A-26, F-1).
- Rationale: Verification of G-MVP (second), G-2: no stage ran them, so the evidence for the OMG examples came only from runs by hand.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A25-001 – A-25 isolation
- Applies to: TC-SRD-124
- Requirement: REQ-SRD-119
- Group: Isolation
- Kind: setup
- Text: The checks of A-25 shall run without network and without a container engine, build their models from small source strings, and write no file.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A25-002 – A-25 known answers
- Applies to: TC-SRD-124
- Requirement: REQ-SRD-119
- Group: Known answers
- Kind: unit
- Text: Each check of an attribute form shall compare with the same source written with the plain mark, and assert the mark or the complete list of problems itself.
- Rationale: A comparison alone would pass if both forms were read wrongly.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A29-001 – A-29 isolation
- Applies to: TC-SRD-131, TC-SRD-132, TC-SRD-133, TC-SWR-069, TC-SWR-070, TC-SWR-071, TC-TRN-012
- Requirement: REQ-SRD-101
- Group: Isolation
- Kind: setup
- Text: The checks of A-29 shall run without network and without a container engine, build their models from source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A29-002 – A-29 known answers from the part definition
- Applies to: TC-SRD-131, TC-SWR-069
- Requirement: REQ-SRD-101
- Group: Known answers
- Kind: unit
- Text: The expected members and text of a context shall be those of the same class as a part definition, compared completely.
- Rationale: A list of expected substrings would miss a dropped member, which is the defect of A-29.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A30-001 – A-30 isolation
- Applies to: TC-SWR-072, TC-SWR-073, TC-TRN-013
- Requirement: REQ-SWR-065
- Group: Isolation
- Kind: setup
- Text: The checks of A-30 shall run without network and without a container engine, build their models from source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A30-002 – A-30 order compared completely
- Applies to: TC-SWR-072, TC-SWR-073, TC-TRN-013
- Requirement: REQ-SWR-065
- Group: Known answers
- Kind: unit
- Text: Each check shall take the expected order from the order of the statements in its source, require every mark exactly once or find its first place, and compare the whole list of places.
- Rationale: A check of one pair of elements would pass while another kind is still grouped.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A32-001 – A-32 isolation
- Applies to: TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-077, TC-SWR-078, TC-SWR-079, TC-SWR-080
- Requirement: REQ-SWR-066
- Group: Isolation
- Kind: setup
- Text: The checks of A-32 shall run without network and without a container engine and build their models from source strings.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A32-002 – A-32 every problem counted
- Applies to: TC-SWR-074, TC-SWR-075, TC-SWR-076
- Requirement: REQ-SWR-066
- Group: Known answers
- Kind: unit
- Text: Each check shall require exactly the expected problems, one error for a hiding member and none for the counter case.
- Rationale: A second error for one fault, or an error for a harmless name, must not pass.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A31-001 – A-31 reference files independent
- Applies to: TC-REF-011
- Requirement: REQ-REF-011
- Group: Known answers
- Kind: setup
- Text: A reference file shall be written without sight of the translator or its output and shall not be changed to make a check pass without the decision of maldun.
- Rationale: A reference taken from the output shows only that nothing changed.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A31-002 – A-31 real pilot, no shared folder
- Applies to: TC-REF-011, TC-REF-012, TC-REF-013, TC-REF-014
- Requirement: REQ-REF-012
- Group: Isolation
- Kind: setup
- Text: The checks of A-31 shall resolve their files with the pinned pilot in the development container, mount only the pilot folder and a temporary folder, and write no file elsewhere.
- Rationale: A recorded transcript would not notice a change of the translator.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A33-001 – A-33 isolation
- Applies to: TC-REF-015, TC-REF-016
- Requirement: REQ-REF-014
- Group: Isolation
- Kind: setup
- Text: The checks of A-33 shall translate the example into a temporary folder and write no file elsewhere.
- Rationale: A check must not change the example tree.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A34-001 – A-34 one error per hidden name
- Applies to: TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085, TC-SWR-086
- Requirement: REQ-SWR-066
- Group: Known answers
- Kind: unit
- Text: Each check shall require exactly one error naming the member for a hiding name, and no error for the counter case.
- Rationale: A second error for one fault, or an error for a harmless name, must not pass.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A34-002 – A-34 real pilot, no shared folder
- Applies to: TC-REF-017, TC-REF-018, TC-REF-019, TC-REF-020
- Requirement: REQ-REF-012
- Group: Isolation
- Kind: setup
- Text: The checks of A-34 shall resolve their files with the pinned pilot in the development container and write only into a temporary folder.
- Rationale: A recorded transcript would not notice a change of the comparison.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-A35-001 – A-35 the library features come from the pinned pilot
- Applies to: TC-SWR-087
- Requirement: REQ-SWR-067
- Group: Known answers
- Kind: unit
- Text: The check shall use names written out in the test, a library feature and names the pilot resolves to the package, and require an error for the first and none for the second.
- Rationale: A table of library names that is too short misses a name; one that is too long rejects a harmless name.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A36-001 – A-36 each place has its own names, apart from the table
- Applies to: TC-SWR-088, TC-SWR-089
- Requirement: REQ-SWR-067
- Group: Known answers
- Kind: unit
- Text: The check shall use names written out in the test, one that means a library feature and one that means the model in each place, and require an error for the first and none for the second.
- Rationale: A check that takes its names from the table cannot find a wrong or a missing name (verification of A-35, M-4).
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A36-002 – A-36 the table equals the pilot
- Applies to: TC-SWR-090
- Requirement: REQ-SWR-067
- Group: Isolation
- Kind: setup
- Text: The check shall probe every feature name of the kernel and systems libraries of the pinned pilot release in every place, in the development container and a temporary folder, and require the sets of the module to equal the names the pilot reads as a library feature.
- Rationale: A table that is too short misses a name and one that is too long rejects a harmless name; the probe is the independent reference.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A36-003 – A-36 unnamed elements are told apart
- Applies to: TC-REF-021, TC-REF-022
- Requirement: REQ-REF-012
- Group: Isolation
- Kind: setup
- Text: The check shall compare pairs of files with the pinned pilot in the development container, one pair for each kind of unnamed element that differs and for each form that means the same, and require a difference for the first and none for the second.
- Rationale: The comparison named unnamed elements by a content hash without their references, parameter order or place (verification of A-35, M-1, M-2).
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Approved

### TR-A45-001 – A-45 the licence checks can fail
- Applies to: TC-REP-005
- Requirement: REQ-REP-005
- Group: Known answers
- Kind: unit
- Text: The check shall write out the identifier line, the first line of the licence text and the licence name of the project in the check itself, not read them from the files it checks, and it shall be shown to report a file without the line and a file with another identifier.
- Rationale: A scan that takes its expectation from the files, or one that never reports, passes whatever the files say.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A48-001 – A-48 the graph comparison can fail and has independent expectations
- Applies to: TC-REF-023, TC-REF-024, TC-REF-025
- Requirement: REQ-REF-015
- Group: Known answers
- Kind: unit
- Text: The differences allowed for each port shall be written in `tests/helpers/omg_patterns.toml` from `docs/deviations.md`, not taken from a run of the tool; the check shall be shown to fail when any one of them is left out, and to report a change of kind, attribute, owner, typing target, order of the ends of a connection, a removed member, an added member and a conjugated port, and to report none when only the names or the order of two members change.
- Rationale: A comparison whose expected differences come from its own output, or one that cannot fail, passes whatever the models say.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A52-001 – A-52 the supply chain checks have outside expectations and can fail
- Applies to: TC-ENV-009, TC-ENV-010, TC-CHK-013, TC-CHK-014, TC-REP-006
- Requirement: REQ-ENV-009
- Group: Known answers
- Kind: unit
- Text: The hashes and the digest shall come from outside the code under test (the file hashes of each package from PyPI, the hashes of the downloads from a download of the pinned release, the digest from the registry), not from a run of the check; each check shall be shown to fail on a planted change: a lock entry without a hash, a base image named by its tag, a downloaded archive with other content, a bill that does not match its sources.
- Rationale: A hash taken from the file that it is meant to protect protects nothing, and a check that cannot fail passes whatever the files say.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A56-001 – A-56 the code standard check has its expectations from the standard and can fail
- Applies to: TC-REP-007
- Requirement: REQ-REP-007
- Group: Known answers
- Kind: unit
- Text: The gates, the limit 8 and the rules shall come from the standard of the workflow (`CLAUDE.md`, `language-standards.md`), not from a run of the tools; the check shall be shown to fail on a ladder whose complexity limit is raised, on a ladder without the step `ty`, and on a file of `src` or `tools` with `type: ignore`.
- Rationale: A check that reads its expectations from the file it guards passes whatever the file says.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A59-001 – A-59 the checks of the translate command come from the documents and can fail
- Applies to: TC-TRN-014, TC-TRN-015, TC-TRN-016, TC-TRN-017, TC-TRN-018, TC-DGN-006, TC-DGN-007
- Requirement: REQ-TRN-004
- Group: Known answers
- Kind: unit
- Text: The expected values shall come from the documents, not from a run of the translator: UTF-8 and its byte order mark (`EF BB BF`), the integers the pilot reads (-2147483647 to 2147483647), the exit code 2 of REQ-TRN-002, the cut at 40 characters of REQ-DGN-007; each check shall be shown to fail on a planted change: a locale encoding for the output, an output replaced by a new file, an old output lost after a failed write, an output equal to the model written, a model with a byte order mark refused, an integer at the limit rejected, a text of 40 characters cut.
- Rationale: A check whose expected values are read from the code under test passes whatever the code does, and these seven behaviours had no requirement until A-59.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A60-001 – A-60 the container check has its expectations from the engine documents and can fail
- Applies to: TC-CHK-015, TC-CHK-016
- Requirement: REQ-CHK-015
- Group: Known answers
- Kind: unit
- Text: The five options (`--network none`, `--cap-drop all`, `--security-opt no-new-privileges`, `--read-only`, `--tmpfs /tmp`) shall come from the documents of the engines, not from a run of the code under test; the fast check shall be shown to fail on a command without `--network none` and on a check that mounts the pilot folder read-write, and the large check shall show with the real engine that no connection can be made and that `/` cannot be written.
- Rationale: A check that reads its options from the constant under test passes whatever the constant says; only the real engine shows that the options do what they promise.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A57-001 – A-57 the conversion into the style of the originals has outside expectations and can fail
- Applies to: TC-CHK-017
- Requirement: REQ-CHK-017
- Group: Known answers
- Kind: unit
- Text: The expected names shall come from the OMG originals (their camel case names) and from the rules of the withdrawn conversion of the writer, not from a run of `tools/model_names.py`; the check shall be shown to fail on a planted change: a conversion that lowers the first letter of a type, that removes the underscore between two digits, or that keeps the leading underscore of `_SnakeGame`.
- Rationale: A conversion whose expected values come from itself passes whatever it does; the golden texts of the writer before A-57 were its oracle in the dry run (staging/a57).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-A66-001 – A-66 the checks of example runs come from the amendment and can fail
- Applies to: TC-SRD-134
- Requirement: REQ-SRD-127
- Group: Known answers
- Kind: unit
- Text: The expected name and line shall be counted in the source text of the check, not taken from a run of the reader; the check shall be shown to fail on the reader before the change (every run dropped in silence) and on a reader that reports every top-level function.
- Rationale: The run was dropped with exit code 0, so a check that only looks for a clean exit would pass; a rule that is too wide would refuse the helpers that REQ-SRD-027 allows.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-001 – Expected results of the forms come from outside the code
- Applies to: TC-CON-001, TC-CON-002, TC-CON-003, TC-CON-004, TC-CON-005
- Requirement: REQ-SYN-065
- Group: Connecting checks
- Kind: unit
- Text: The expected bindings, member names, names in messages and lines shall be taken from the scenario and counted in the source text of the check, not from a run of the reader; each check shall be shown to fail on the code before the change.
- Rationale: An expected value copied from the reader passes whatever the reader does.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-002 – Expected SysML text is written from the language, not from the writer
- Applies to: TC-CON-005, TC-CON-008, TC-CON-011, TC-CON-012, TC-CON-013
- Requirement: REQ-STR-044
- Group: Connecting checks
- Kind: unit
- Text: The expected `bind`, `attribute` and `interface` lines shall be written from the SysML v2 forms (the `#|` comments of the sketch and the pilot probes), not copied from a run of the writer, and compared as whole lines in their order.
- Rationale: A golden file made by the writer proves only that the writer repeats itself; the order of the members is part of the requirement.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-003 – The real pilot judges the results
- Applies to: TC-CON-011, TC-CON-012, TC-CON-038
- Requirement: REQ-STR-044
- Group: Connecting checks
- Kind: setup
- Text: The acceptance shall come from the pinned pilot release on the freshly translated text; an unavailable pilot shall fail the check and not skip it; the same check shall be shown to report the warning of a planted bind between a text and a number.
- Rationale: Only the pilot is an independent judge (HR-002); a run that skips or cannot report a warning would show 0 warnings for anything.
- Credibility aspect: stand-in fidelity
- Verified by: known answer
- Status: Approved

### TR-CON-004 – The real checkers, with the project's settings
- Applies to: TC-CON-010
- Requirement: REQ-SYN-074
- Group: Connecting checks
- Kind: setup
- Text: ruff, mypy `--strict`, pyright and ty shall run at the versions of `requirements-dev.lock` with the project's configuration on the model files, which shall hold no `noqa` or `type: ignore`; the check shall be shown to fail on the same model without the values.
- Rationale: A suppressed or unchecked file passes by definition; without the values three of the checkers report the names (tried 2026-12-25).
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Approved

### TR-CON-005 – The models are run by a real interpreter
- Applies to: TC-CON-009
- Requirement: REQ-SYN-073
- Group: Connecting checks
- Kind: setup
- Text: Each model shall be run as a file by Python 3.12 in a process of its own with the library of the tree under test, and no stand-in for `bind` or for the part classes; a model that raises shall fail the check.
- Rationale: A stand-in function or a placeholder of the test would hide the lookup that the library has to provide.
- Credibility aspect: stand-in fidelity
- Verified by: known answer
- Status: Approved

### TR-CON-006 – A value changes nothing in the result
- Applies to: TC-CON-006, TC-CON-007
- Requirement: REQ-SYN-070
- Group: Connecting checks
- Kind: unit
- Text: The two results shall be compared byte for byte after both runs ended with exit code 0, and the compared text shall be shown to hold the member.
- Rationale: Two empty or two failed results are also equal.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-007 – Each fault is the only fault
- Applies to: TC-CON-014, TC-CON-015, TC-CON-016, TC-CON-017, TC-CON-018, TC-CON-019, TC-CON-020, TC-CON-021, TC-CON-022, TC-CON-023, TC-CON-026, TC-CON-027, TC-CON-028
- Requirement: REQ-DGN-031
- Group: Connecting checks
- Kind: unit
- Text: Each fault shall have a model of its own, whose corrected form translates without a message; the check shall require exactly the listed errors at the counted lines, exit code 1, and no output file.
- Rationale: With two faults in a model, or a second unexpected message, a wrong rule can still give the expected line; an output written beside an error is the failure NFR-3 forbids.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-008 – The type verdicts come from the requirement
- Applies to: TC-CON-018, TC-CON-019, TC-CON-027
- Requirement: REQ-DGN-035
- Group: Connecting checks
- Kind: unit
- Text: Each pair of types shall be checked in a model of its own, with the verdict taken from REQ-DGN-035 or REQ-DGN-036 and not from a run of mypy, of the pilot or of the reader.
- Rationale: The three judge differently on purpose: the pilot accepts a `Real` value in an `Integer` attribute, the translator does not.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-009 – A warning is counted
- Applies to: TC-CON-024, TC-CON-025, TC-CON-029, TC-CON-030, TC-DGN-045, TC-STR-048, TC-STR-049, TC-STR-050, TC-DGN-052, TC-DGN-053, TC-DGN-054, TC-DGN-055
- Requirement: REQ-SRD-134, REQ-DGN-044, REQ-DGN-045
- Group: Connecting checks
- Kind: unit
- Text: The check shall require exactly the warnings that its scenario names, exit code 0 and, where the scenario has one, the written statement. For TC-CON-030 this is the second model.
- Rationale: A check that only looks for exit code 0 passes without the warning.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-010 – Isolation of the connecting checks
- Applies to: TC-CON-001, TC-CON-002, TC-CON-003, TC-CON-004, TC-CON-005, TC-CON-006, TC-CON-007, TC-CON-008, TC-CON-009, TC-CON-010, TC-CON-011, TC-CON-012, TC-CON-013, TC-CON-014, TC-CON-015, TC-CON-016, TC-CON-017, TC-CON-018, TC-CON-019, TC-CON-020, TC-CON-021, TC-CON-022, TC-CON-023, TC-CON-024, TC-CON-025, TC-CON-026, TC-CON-027, TC-CON-028, TC-CON-029, TC-CON-030, TC-CON-031, TC-CON-032, TC-CON-033, TC-CON-034, TC-CON-035, TC-CON-036, TC-CON-037, TC-CON-038, TC-CON-039, TC-CON-040, TC-DGN-051, TC-STR-048, TC-STR-049, TC-STR-050, TC-DGN-052, TC-DGN-053, TC-DGN-054, TC-DGN-055, TC-SRD-138, TC-SWR-091, TC-STR-051, TC-SWR-092, TC-SWR-093, TC-SWR-094, TC-SWR-095
- Requirement: REQ-SYN-065
- Group: Connecting checks
- Kind: setup
- Text: Each check shall write its models and results in a temporary folder of its own, use no network, and pass in any order and alone.
- Rationale: A result left by another check could be read in place of a missing one.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-CON-011 – The OMG statements come from the fetched original
- Applies to: TC-CON-025, TC-CON-038
- Requirement: REQ-STR-044
- Group: Connecting checks
- Kind: unit
- Text: Each expected statement shall be found in the fetched file of the pinned release before it is compared with the result; a missing file shall fail the check and not skip it.
- Rationale: A statement typed into the check could differ from the original, and the example is what HR-012 compares with.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-012 – Expected relations are written by hand
- Applies to: TC-CON-031, TC-CON-032, TC-CON-033, TC-CON-034, TC-CON-035, TC-CON-036, TC-CON-037, TC-CON-038, TC-CON-039, TC-CON-040, TC-DGN-051
- Requirement: REQ-SWR-070
- Group: Relation checks
- Kind: unit
- Text: The expected statements shall be written from the requirement texts and the SysML of the examples, not taken from the output of the translator.
- Rationale: A copied output passes whatever it says.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-013 – One fault for each model
- Applies to: TC-CON-033, TC-CON-034, TC-CON-035, TC-CON-036, TC-CON-039, TC-CON-040, TC-DGN-051
- Requirement: REQ-DGN-046
- Group: Relation checks
- Kind: unit
- Text: Each faulty model shall hold one fault, and its check shall require an error at that line and no output file.
- Rationale: Two faults hide which one stopped the run.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-CON-014 – The tools are run
- Applies to: TC-CON-031
- Requirement: REQ-LIB-043
- Group: Relation checks
- Kind: setup
- Text: The check shall run Python, ruff, mypy --strict, pyright and ty on the model file, at the pins of the lock and with the project's settings.
- Rationale: A model that only translates may still be wrong for an editor.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Approved

### TR-DEM-001 – Expected results of the demand forms come from the requirements
- Applies to: TC-SYN-043, TC-SYN-044, TC-SYN-045, TC-SYN-046, TC-SYN-047, TC-SYN-048, TC-SYN-049, TC-SYN-050, TC-SYN-061, TC-SYN-063, TC-RQT-006, TC-RQT-007, TC-IFC-009, TC-RQR-057, TC-SYN-075
- Requirement: REQ-RQT-006
- Group: Demand checks
- Kind: unit
- Text: The expected blocks, attributes and model values shall be written by hand from the requirement texts and compared exactly, not taken from a run of the translator.
- Rationale: The code exists before these checks (prototype run 07), so a copied output would pass whatever it says.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-DEM-002 – Problems are checked by kind, line, name and effect
- Applies to: TC-SYN-062, TC-DGN-008, TC-DGN-009, TC-DGN-010, TC-DGN-011, TC-DGN-012, TC-DGN-017, TC-DGN-018, TC-DGN-019, TC-DGN-020, TC-DGN-021, TC-DGN-022, TC-DGN-023, TC-DGN-024, TC-DGN-025, TC-DGN-026, TC-DGN-027, TC-DGN-028, TC-DGN-029, TC-TRN-019, TC-TRN-020, TC-TRN-021, TC-TRN-022, TC-SYN-064, TC-DGN-030, TC-DGN-041, TC-LIB-040, TC-RQR-055, TC-RQW-024, TC-SYN-075, TC-DGN-045
- Requirement: REQ-DGN-008
- Group: Demand checks
- Kind: unit
- Text: Each check shall assert the kind of the problem, its line counted in the source text of the check, the name it mentions, and that nothing is written after an error; a check of a problem shall have a counter-case that gives no problem.
- Rationale: A check that only asks for some error passes on the wrong one; a rule that is too wide passes without a counter-case.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-DEM-003 – The new checks can fail
- Applies to: TC-SYN-043, TC-SYN-044, TC-SYN-045, TC-SYN-046, TC-SYN-047, TC-SYN-048, TC-SYN-049, TC-SYN-050, TC-SYN-061, TC-SYN-062, TC-SYN-063, TC-RQT-006, TC-RQT-007, TC-RQT-008, TC-DGN-008, TC-DGN-009, TC-DGN-010, TC-DGN-011, TC-DGN-012, TC-DGN-017, TC-DGN-018, TC-DGN-019, TC-DGN-020, TC-DGN-021, TC-DGN-022, TC-DGN-023, TC-DGN-024, TC-DGN-025, TC-DGN-026, TC-DGN-027, TC-DGN-028, TC-DGN-029, TC-TRN-019, TC-TRN-020, TC-TRN-021, TC-TRN-022, TC-SYN-064, TC-DGN-030, TC-DGN-041, TC-LIB-040, TC-IFC-009, TC-RQR-055, TC-RQR-057, TC-WRT-015, TC-RQW-024, TC-LIB-038, TC-LIB-039, TC-SYN-075, TC-DGN-045
- Requirement: REQ-SYN-043
- Group: Demand checks
- Kind: setup
- Text: Each check shall be shown to fail on the source of commit `b63f62e`, or, where it passes there, on a planted change that breaks its requirement.
- Rationale: A check that passes on its first run proves nothing until it has failed once.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-DEM-004 – Pilot checks of the demand forms
- Applies to: TC-RQT-008, TC-WRT-015
- Requirement: REQ-WRT-015
- Group: Demand checks
- Kind: setup
- Text: The pilot checks shall run the pinned release of `tools/pins.toml` on the text the translator wrote, count only the verdict ACCEPTED without warnings, run at stage 4, and be shown to reject a version that overrides a value bound with `=`.
- Rationale: The pilot accepts some ambiguous models with a warning (run 07, F-1 and F-2); the rejected case is PRT-21.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Approved

### TR-DEM-005 – Checks of the language library with the usual tools
- Applies to: TC-LIB-038, TC-LIB-039
- Requirement: REQ-LIB-038
- Group: Demand checks
- Kind: setup
- Text: The checks shall run strict mypy and `ruff check` with the project's `ruff.toml` at the versions of `requirements-dev.lock` on a copy of the model named `.py`, with `src` as the only added path; the misspelt member shall be asserted by its name and both lines.
- Rationale: Other versions or settings give other findings; a failing tool call must not count as a finding.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Approved

### TR-IMP-001 – Isolation of the import checks
- Applies to: TC-IMP-001, TC-IMP-002, TC-IMP-003, TC-IMP-004, TC-IMP-005, TC-IMP-006, TC-IMP-007, TC-IMP-008, TC-IMP-009, TC-IMP-010, TC-IMP-011, TC-IMP-012, TC-IMP-013, TC-IMP-014, TC-IMP-015, TC-IMP-016, TC-IMP-017, TC-IMP-018, TC-IMP-019, TC-IMP-020, TC-IMP-021, TC-IMP-022, TC-IMP-023, TC-IMP-024, TC-IMP-025, TC-IMP-026, TC-IMP-027, TC-IMP-028
- Requirement: REQ-IMP-001
- Group: Import checks
- Kind: setup
- Text: Each check shall write its files and results in a temporary folder of its own, use no network, and pass in any order and alone.
- Rationale: An imported file left by another check could be found in place of a missing one.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Approved

### TR-IMP-002 – One fault for each set
- Applies to: TC-IMP-008, TC-IMP-009, TC-IMP-010, TC-IMP-011, TC-IMP-012, TC-IMP-013, TC-IMP-014, TC-IMP-015, TC-IMP-016, TC-IMP-017, TC-IMP-018, TC-IMP-027, TC-IMP-028
- Requirement: REQ-IMP-008
- Group: Import checks
- Kind: unit
- Text: Each set shall hold one fault; the check shall require exactly one error at the line counted in the source, exit code 1 and no new result file.
- Rationale: With two faults or an uncounted second message a wrong rule can still give the expected line. For TC-IMP-009, 012, 013, 015, 017 and 027 the same set without the fault is translated too.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-IMP-003 – Expected results are written by hand
- Applies to: TC-IMP-001, TC-IMP-002, TC-IMP-003, TC-IMP-004, TC-IMP-005, TC-IMP-006, TC-IMP-019, TC-IMP-020, TC-IMP-021, TC-IMP-022, TC-IMP-026
- Requirement: REQ-IMP-003
- Group: Import checks
- Kind: unit
- Text: The expected lines and golden files shall be written from the requirement texts and the SysML v2 forms, not copied from a run of the translator.
- Rationale: A copied output passes whatever it says. TC-IMP-022 compares two results with each other and first requires that both exist.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-IMP-004 – A file that must not be read shows itself
- Applies to: TC-IMP-007
- Requirement: REQ-IMP-007
- Group: Import checks
- Kind: setup
- Text: The file in the other folder shall be no valid Python, and the check shall require that no syntax error is reported.
- Rationale: A valid file could be read without a trace.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Approved

### TR-IMP-005 – The stand-in for the pilot
- Applies to: TC-IMP-023, TC-IMP-024
- Requirement: REQ-IMP-023
- Group: Import checks
- Kind: setup
- Text: The stand-in shall record every session with its files in order and answer in the form of the recorded transcripts of the real pilot; every order of the arguments shall be tried.
- Rationale: The real pilot does not say in which order it was given the files. TC-IMP-026 runs the same command with the real pilot.
- Credibility aspect: stand-in fidelity
- Verified by: known answer
- Status: Approved

### TR-IMP-006 – The real pilot and the real container
- Applies to: TC-IMP-025, TC-IMP-026
- Requirement: REQ-IMP-022
- Group: Import checks
- Kind: setup
- Text: The checks shall use the pinned pilot and the development image; an unavailable pilot or container shall fail the check and not skip it; the pilot shall reject the importing file alone.
- Rationale: Only the pilot is an independent judge (HR-002); if it accepted the file alone, it would not look at the imports.
- Credibility aspect: stand-in fidelity
- Verified by: known answer
- Status: Approved

### TR-RDF-001 – Both sides of a replacement are seen
- Applies to: TC-STR-048, TC-STR-049, TC-STR-050, TC-STR-051
- Requirement: REQ-STR-048, REQ-STR-049, REQ-STR-050
- Group: Replacement checks
- Kind: setup
- Text: The check shall require that the pilot reports no warning.
- Rationale: The pilot accepts today's text too, with a warning; a check on acceptance alone passes without the change.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Approved

### TR-EFF-001 – Isolation of the effect checks
- Applies to: TC-EFF-001, TC-EFF-002, TC-EFF-003, TC-EFF-004, TC-EFF-005, TC-EFF-006, TC-EFF-007, TC-EFF-008, TC-EFF-009, TC-EFF-010, TC-EFF-011, TC-EFF-012, TC-EFF-013, TC-EFF-014, TC-EFF-015, TC-EFF-016, TC-EFF-017, TC-EFF-018, TC-EFF-019, TC-EFF-020, TC-EFF-021, TC-EFF-022, TC-EFF-023, TC-EFF-024, TC-EFF-025, TC-EFF-026, TC-EFF-027, TC-EFF-028, TC-EFF-029, TC-EFF-030, TC-EFF-031, TC-EFF-032, TC-EFF-033, TC-EFF-034, TC-EFF-035, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-039, TC-EFF-040, TC-EFF-041, TC-EFF-042, TC-EFF-043, TC-EFF-044, TC-EFF-045, TC-EFF-046, TC-EFF-048, TC-EFF-047
- Requirement: REQ-EFF-001
- Group: Effect checks
- Kind: setup
- Text: Each check shall write its models and results in a temporary folder of its own, use no network, and pass in any order and alone.
- Rationale: A model or a result left by another check could give a pass for a check that has not run its own translation.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-EFF-002 – One fault in each faulty model
- Applies to: TC-EFF-014, TC-EFF-015, TC-EFF-020, TC-EFF-021, TC-EFF-028, TC-EFF-029, TC-EFF-031, TC-EFF-034, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-040, TC-EFF-043, TC-EFF-045, TC-EFF-048
- Requirement: REQ-EFF-014
- Group: Effect checks
- Kind: setup
- Text: Each faulty model shall differ from a model that translates without a message only by the one fault under test, shall be translated with `-o` to a path that does not exist before, and the check shall assert that the path still does not exist and that the message names the line of the fault as it stands in the model text.
- Rationale: A model with a second fault would pass for the wrong reason; "no file is written" can only be seen if the file was absent before.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft

### TR-EFF-003 – The pilot judges and resolves
- Applies to: TC-EFF-010, TC-EFF-018, TC-EFF-023, TC-EFF-024, TC-EFF-033, TC-EFF-047
- Requirement: REQ-EFF-023
- Group: Effect checks
- Kind: setup
- Text: The check shall run the pinned pilot release (2026-09.1) on the result, shall require 0 errors and no warning, and where the check names a reference (REQ-EFF-016, REQ-EFF-017, REQ-EFF-047) shall resolve it with the dump of the pilot.
- Rationale: The pilot accepts a wrong kind with a warning and accepts a plain argument name that means the wrong parameter (round 09); acceptance alone passes without the intended meaning.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-EFF-004 – Golden files of the pilot forms
- Applies to: TC-EFF-047
- Requirement: HR-035
- Group: Effect checks
- Kind: setup
- Text: The golden files shall be written by hand from text that the pilot has accepted and resolved, shall not be written by the translator under test, and no run shall rewrite them.
- Rationale: A golden file made by the translator agrees with it by construction.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-EFF-005 – Order of the changes is seen
- Applies to: TC-EFF-005, TC-EFF-009, TC-EFF-010, TC-EFF-018
- Requirement: REQ-EFF-005
- Group: Effect checks
- Kind: setup
- Text: The check shall decide order by the line positions of the elements in the result, and for each order it checks it shall also translate the model with the source lines swapped and require a different result.
- Rationale: A check that holds for both orders is no check of the order.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft

### TR-EFF-006 – The models of the checks
- Applies to: TC-EFF-001, TC-EFF-002, TC-EFF-003, TC-EFF-004, TC-EFF-005, TC-EFF-006, TC-EFF-007, TC-EFF-008, TC-EFF-009, TC-EFF-010, TC-EFF-011, TC-EFF-012, TC-EFF-013, TC-EFF-014, TC-EFF-015, TC-EFF-016, TC-EFF-017, TC-EFF-018, TC-EFF-019, TC-EFF-020, TC-EFF-021, TC-EFF-022, TC-EFF-023, TC-EFF-024, TC-EFF-025, TC-EFF-026, TC-EFF-027, TC-EFF-028, TC-EFF-029, TC-EFF-030, TC-EFF-031, TC-EFF-032, TC-EFF-033, TC-EFF-034, TC-EFF-035, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-039, TC-EFF-040, TC-EFF-041, TC-EFF-042, TC-EFF-043, TC-EFF-044, TC-EFF-045, TC-EFF-046
- Requirement: REQ-EFF-001
- Group: Effect checks
- Kind: setup
- Text: The models shall be built from one helper in `tests/helpers` that holds the pomodoro model and the fixed choice, so that a check names only what differs from it.
- Rationale: One copy of the base model keeps the checks comparable; a copy that drifts changes what a check proves.
- Credibility aspect: stand-in fidelity
- Verified by: inspection
- Status: Draft

### TR-EFF-007 – Exact lines
- Applies to: TC-EFF-001, TC-EFF-002, TC-EFF-003, TC-EFF-004, TC-EFF-005, TC-EFF-006, TC-EFF-007, TC-EFF-008, TC-EFF-009, TC-EFF-010, TC-EFF-011, TC-EFF-012, TC-EFF-013, TC-EFF-014, TC-EFF-015, TC-EFF-016, TC-EFF-017, TC-EFF-018, TC-EFF-019, TC-EFF-020, TC-EFF-021, TC-EFF-022, TC-EFF-023, TC-EFF-024, TC-EFF-025, TC-EFF-026, TC-EFF-027, TC-EFF-028, TC-EFF-029, TC-EFF-030, TC-EFF-031, TC-EFF-032, TC-EFF-033, TC-EFF-034, TC-EFF-035, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-039, TC-EFF-040, TC-EFF-041, TC-EFF-042, TC-EFF-043, TC-EFF-044, TC-EFF-045, TC-EFF-046
- Requirement: REQ-EFF-001
- Group: Effect checks
- Kind: unit
- Text: An expected text of a result shall be compared as a whole line of the result, with its indentation stripped, and not as a part of a line.
- Rationale: A part of a line also matches `default =` inside `default :=` and a name inside a longer name.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-EFF-008 – Open prototype tests are run once
- Applies to: TC-EFF-002, TC-EFF-010, TC-EFF-018
- Requirement: REQ-EFF-010
- Group: Effect checks
- Kind: setup
- Text: Before the task that implements the requirement, the form that the check expects shall be tried once with the pilot (two constraints in one `needs`, a call inside an `if`, an `action` usage with an `inout ref part` parameter in a `state def`), and the result shall be in the notes of the plan.
- Rationale: Round 09 did not try these forms; a red test for a form that the pilot refuses can never turn green.
- Credibility aspect: reference accuracy
- Verified by: demonstration
- Status: Draft

### TR-EFF-009 – Messages name the place
- Applies to: TC-EFF-014, TC-EFF-015, TC-EFF-020, TC-EFF-021, TC-EFF-028, TC-EFF-029, TC-EFF-031, TC-EFF-034, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-040, TC-EFF-043, TC-EFF-045, TC-EFF-048
- Requirement: REQ-EFF-014
- Group: Effect checks
- Kind: unit
- Text: A message of a fault shall hold the name of the file and the number of the line, in the form of the existing messages, and the name of the form or the member where the requirement says so.
- Rationale: OC-3: the author is told where; a message without a place is a different result.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
