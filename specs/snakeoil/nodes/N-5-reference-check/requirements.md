# Requirements: Reference check N-5 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Approved   **Plan baseline:** plan-baseline

<!-- Low-level requirements of node N-5. Refines the system-level requirements of specs/snakeoil/requirements.md. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Check one file | Run the pilot on one SysML file | REQ-CHK-001, REQ-CHK-002, REQ-CHK-003, REQ-CHK-004, REQ-CHK-005 |
| 2 | Fetch the examples | Download the OMG examples | REQ-CHK-006, REQ-CHK-007, REQ-CHK-008, REQ-CHK-014 |
| 3 | Check the corpus | Run the pilot on many files, compare models | REQ-CHK-009, REQ-CHK-010, REQ-CHK-012, REQ-CHK-017 |
| 4 | Environment | Pinned release and library | REQ-CHK-011, REQ-CHK-013, REQ-CHK-015 |
| 5 | Interface contracts | What the node hands to others | IF-005 |

## Requirements

### REQ-CHK-001 – Run the pilot
- Level: high   Subject: ReferenceCheck
- Group: Check one file
- Text: When a SysML file is checked, the ReferenceCheck shall run the pinned pilot implementation on the file.
- Rationale: REF-001; round 03: the Java checker around `SysMLInteractive` works in the container.
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-002 – Verdict
- Level: high   Subject: ReferenceCheck
- Group: Check one file
- Text: The ReferenceCheck shall report the file as accepted if the pilot finds no error and as rejected otherwise.
- Rationale: Round 03: warnings do not reject (thermostat `start` warning).
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-003 – Pilot messages
- Level: high   Subject: ReferenceCheck
- Group: Check one file
- Text: The ReferenceCheck shall report every error and warning of the pilot with its line and column.
- Rationale: Round 03 shows the messages carry line and column.
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-004 – Exit code
- Level: high   Subject: ReferenceCheck
- Group: Check one file
- Text: The ReferenceCheck shall end with exit code 0 for accepted, 1 for rejected and 2 if the pilot failed to run.
- Rationale: Lets scripts and CI tell a bad model from a broken setup.
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-005 – Missing file
- Level: high   Subject: ReferenceCheck
- Group: Check one file
- Text: If the file to check does not exist, then the ReferenceCheck shall report the missing path and end with exit code 2.
- Rationale: Unhappy path.
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-006 – Download
- Level: high   Subject: ReferenceCheck
- Group: Fetch the examples
- Text: When the fetch script is run, the ReferenceCheck shall download the OMG example models of the pinned release into the untracked third-party folder.
- Rationale: REF-002; owner decision: EPL-2.0 examples are never committed.
- Parent: REQ-REF-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-007 – Pinned release
- Level: high   Subject: ReferenceCheck
- Group: Fetch the examples
- Text: The ReferenceCheck shall download exactly the release tag fixed in the pin file.
- Rationale: Reproducible results; tag chosen in task T-01 (2026-09.1 used in round 03).
- Parent: REQ-REF-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-008 – No network
- Level: high   Subject: ReferenceCheck
- Group: Fetch the examples
- Text: If the download fails, then the ReferenceCheck shall report the failure, leave existing files unchanged and end with exit code 2.
- Rationale: Unhappy path; offline use of already fetched files stays possible.
- Parent: REQ-REF-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-009 – Corpus verdicts
- Level: high   Subject: ReferenceCheck
- Group: Check the corpus
- Text: When the corpus is checked, the ReferenceCheck shall report accepted or rejected for each file of the chosen example set.
- Rationale: REF-003; the example set is a list of paths in a file.
- Parent: REQ-REF-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-009
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-010 – Corpus summary
- Level: high   Subject: ReferenceCheck
- Group: Check the corpus
- Text: The ReferenceCheck shall report the number of accepted and rejected files at the end of a corpus run.
- Rationale: FR-10 outcome: the accepted share per example is reported.
- Parent: REQ-REF-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-010
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-CHK-011 – Pinned pilot release
- Level: high   Subject: ReferenceCheck
- Group: Environment
- Text: The ReferenceCheck shall use the pilot release fixed in the pin file.
- Rationale: DEP-5; round 03 used 2026-09.1 (kernel 0.63.1).
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-011
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20


### REQ-CHK-012 – The model comparison reports changes
- Level: high   Subject: ReferenceCheck
- Group: Check the corpus
- Text: When the model comparison is given files that differ in a name, type, multiplicity, specialization, direction, connection end, parameter order, annotation target, string value, text paragraph or element count, the ReferenceCheck shall report the difference.
- Rationale: Refines REQ-REF-012 at the level of the ReferenceCheck (A-37). The order of other members and the wrapping of a paragraph are no difference, nor is `[1]` against `[1..1]`; the type, the parameters and the place of an element without a name among alike ones are (A-35, A-36).
- Parent: REQ-REF-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-012, TC-REF-013, TC-REF-017, TC-REF-018, TC-REF-019, TC-REF-020, TC-REF-021, TC-REF-022
- Status: Approved
- History: A-37 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-CHK-013 – The pilot archive is checked
- Level: high   Subject: ReferenceCheck
- Group: Environment
- Text: When the pilot archive is downloaded, the ReferenceCheck shall compare its SHA-256 with the value in the pin file and, if they differ, report both values and unpack nothing.
- Rationale: M-1 of report 4: the pilot zip (126 MB) was downloaded by tag with no checksum and unpacked. ASM-003.
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-013
- Quality: security measure: pilot archives unpacked whose SHA-256 differs from the pin; target: none; context: the first run of the pilot check on a machine
- Status: Approved
- History: A-52 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-56 Quality line added 2026-12-21

### REQ-CHK-014 – The examples archive is checked
- Level: high   Subject: ReferenceCheck
- Group: Fetch the examples
- Text: When the examples archive is downloaded, the ReferenceCheck shall compare the SHA-256 of its uncompressed tar with the value in the pin file and, if they differ, report both values and write nothing into `third_party/`.
- Rationale: M-1 of report 4. The tar and not the `.tar.gz` is hashed: the compression of a tag archive is GitHub's choice and has changed before.
- Parent: REQ-REF-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-014
- Quality: security measure: examples archives unpacked whose SHA-256 differs from the pin; target: none; context: the fetch of the OMG examples
- Status: Approved
- History: A-52 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-56 Quality line added 2026-12-21

### REQ-CHK-015 – Container without network and extra rights
- Level: high   Subject: ReferenceCheck
- Group: Environment
- Text: The ReferenceCheck shall run every container command with no network, with all capabilities dropped, without a gain of privileges and with a read-only root file system and a writable `/tmp`, and shall mount the folder of the pilot read-write only to compile the checker.
- Rationale: THR-006 and THR-008 of `threat-model.md`: the container ran with the network and the default capabilities while it read files of strangers and held the files of the user; the Java pilot needs neither (measured with the real pilot on 2026-12-21).
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-015, TC-CHK-016
- Quality: security measure: container commands that can reach the network or hold a capability; target: none; context: the check of one file and of the corpus
- Status: Approved
- History: A-60 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; Frozen: G-MVP by A-62 2026-12-21

### REQ-CHK-017 – Names of a translation in the style of the originals
- Level: high   Subject: ReferenceCheck
- Group: Check the corpus
- Text: When the ReferenceCheck compares the translation of a port with its OMG original, it shall first convert the names of the translation into the style of the original: an underscore between two letters or digits, unless both are digits, is removed and the next character capitalized; the package name starts with a capital; a usage that is declared with a capital first letter gets a lower-case first letter, in its declaration and in its references, but not where a name stands for a type; one leading underscore is removed.
- Rationale: A-57, A-58: the translator writes names as they are (`max_safe`, `part Lamp`), the OMG originals use camel case and small first letters (`maxSafe`, `part lamp`). The conversion is the rule of the withdrawn camel case conversion, now in `tools/model_names.py`, and the only place that knows the style of the originals. Example: `flashlight.pyoil` still equals the OMG `Flashlight.sysml` after the conversion.
- Parent: REQ-REF-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-CHK-017
- Status: Approved
- History: A-57 and A-58 proposed 2026-12-21; Approved in batch in Emacs on 2026-12-21; Frozen: G-MVP by A-62 2026-12-21

## Assumptions

### ASM-003 – Pilot release available
- Text: The pinned pilot release stays downloadable from its GitHub release page.
- Rationale: Round 03 used release 2026-09.1; if it vanishes the pin must change (DEP-5).
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-CHK-001 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-001 | Draft |
| REQ-CHK-002 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-002 | Draft |
| REQ-CHK-003 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-003 | Draft |
| REQ-CHK-004 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-004 | Draft |
| REQ-CHK-005 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-005 | Draft |
| REQ-CHK-006 | high | REQ-REF-002 | ReferenceCheck | – | – | TC-CHK-006 | Draft |
| REQ-CHK-007 | high | REQ-REF-002 | ReferenceCheck | – | – | TC-CHK-007 | Draft |
| REQ-CHK-008 | high | REQ-REF-002 | ReferenceCheck | – | – | TC-CHK-008 | Draft |
| REQ-CHK-009 | high | REQ-REF-003 | ReferenceCheck | – | – | TC-CHK-009 | Draft |
| REQ-CHK-010 | high | REQ-REF-003 | ReferenceCheck | – | – | TC-CHK-010 | Draft |
| REQ-CHK-011 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-011 | Draft |
| REQ-CHK-013 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-013 | Draft |
| REQ-CHK-014 | high | REQ-REF-002 | ReferenceCheck | – | – | TC-CHK-014 | Draft |
| REQ-CHK-015 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-015, TC-CHK-016 | Draft |
| REQ-CHK-017 | high | REQ-REF-013 | ReferenceCheck | – | – | TC-CHK-017 | Draft |

### IF-005 – Check report interface
- Level: high   Subject: ReferenceCheck
- Group: Interface contracts
- Text: The ReferenceCheck shall provide the result of a check as a report with the verdict accepted or rejected and each pilot message with its severity, text, line and column.
- Rationale: Contract between the reference check and the author (IF-005). A message without a position has no line and column. The stand-in replays recorded reports.
- Parent: REQ-REF-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Frozen: G-MVP
- Verified by: TC-IFC-005
- Status: Approved
- History: A-23 proposed 2026-12-05; A-23 Approved by maldun 2026-12-05, executed by agent at their request
