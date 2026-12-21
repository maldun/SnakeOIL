# Requirements: Dev environment N-6 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Low-level requirements of node N-6. Refines the system-level requirements of specs/snakeoil/requirements.md. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Container | Image with the toolchain | REQ-ENV-001, REQ-ENV-002, REQ-ENV-003, REQ-ENV-009, REQ-ENV-010 |
| 2 | Virtual environment | Translator-only setup without Java | REQ-ENV-004 |
| 3 | Check commands | One command per check | REQ-ENV-005, REQ-ENV-006, REQ-ENV-007 |
| 4 | Environment problems | What the developer sees when something is missing | REQ-ENV-008 |

## Requirements

### REQ-ENV-001 – Container image
- Level: high   Subject: DevEnvironment
- Group: Container
- Text: The DevEnvironment shall provide a container recipe whose image contains Python 3.12 and a Java 21 JDK.
- Rationale: Round 03: the host has only a Java runtime; `javac` is in the JDK image.
- Parent: REQ-REP-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-002 – Pinned tools
- Level: high   Subject: DevEnvironment
- Group: Container
- Text: The DevEnvironment shall install the test, style and type tools at the versions fixed in the lock file.
- Rationale: HR-004, DEP-2 to DEP-4: same versions everywhere (NFR-2).
- Parent: REQ-REP-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-003 – Project mounted
- Level: high   Subject: DevEnvironment
- Group: Container
- Text: The DevEnvironment shall run commands in the container on the project folder of the host.
- Rationale: Developers edit on the host and run in the container; changes are visible at once.
- Parent: REQ-REP-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-004 – Venv recipe
- Level: high   Subject: DevEnvironment
- Group: Virtual environment
- Text: The DevEnvironment shall provide a recipe that creates a Python 3.12 virtual environment with the pinned tools.
- Rationale: HR-004: the translator alone needs no Java.
- Parent: REQ-REP-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-005 – Test command
- Level: high   Subject: DevEnvironment
- Group: Check commands
- Text: When the test command is run, the DevEnvironment shall run all tests and report their result with exit code 0 only if all pass.
- Rationale: One command per check (REQ-REP-003).
- Parent: REQ-REP-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-006 – Style command
- Level: high   Subject: DevEnvironment
- Group: Check commands
- Text: When the style command is run, the DevEnvironment shall run the style check on all project sources and fail on any finding.
- Rationale: FR-1: PEP 8 checking.
- Parent: REQ-REP-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-007 – Type command
- Level: high   Subject: DevEnvironment
- Group: Check commands
- Text: When the type command is run, the DevEnvironment shall run the type check on all project sources and fail on any finding.
- Rationale: ASM-7: type hints must pass a checker.
- Parent: REQ-REP-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-008 – Missing engine
- Level: high   Subject: DevEnvironment
- Group: Environment problems
- Text: If neither podman nor docker is found, then the DevEnvironment shall report that no container engine is installed and stop.
- Rationale: A clear message, not a stack trace.
- Parent: REQ-REP-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-ENV-009 – Hashes in the lock file
- Level: high   Subject: DevEnvironment
- Group: Container
- Text: The DevEnvironment shall list in the lock file every package that the tools need, each with the SHA-256 hashes of its files, and shall install from the lock file with hash checking switched on.
- Rationale: M-1 of report 4: a lock file without hashes is not a lock, the installed tools differ with the day. HR-004, DEP-2 to DEP-4.
- Parent: REQ-REP-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-009
- Quality: security measure: packages of the lock file without a SHA-256 hash; target: none; context: installation of the tools and of the image
- Status: Approved
- History: A-52 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-56 Quality line added 2026-12-21

### REQ-ENV-010 – Base image by digest
- Level: high   Subject: DevEnvironment
- Group: Container
- Text: The DevEnvironment shall build the image from a base image that the container recipe names with its SHA-256 digest.
- Rationale: M-1 of report 4: a tag moves (the tag of the Temurin image did between 2026-11-11 and 2026-12-21); all checks ran against one image.
- Parent: REQ-REP-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-ENV-010
- Quality: security measure: base images of the container recipe named without a digest; target: none; context: building the image
- Status: Approved
- History: A-52 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-56 Quality line added 2026-12-21

## Assumptions

### ASM-002 – Container engine
- Text: podman or docker is installed and can run containers without administrator rights.
- Rationale: Read on the owner's machine 2026-11-16 (podman 5.7.1 rootless).
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-ENV-001 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-001 | Draft |
| REQ-ENV-002 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-002 | Draft |
| REQ-ENV-003 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-003 | Draft |
| REQ-ENV-004 | high | REQ-REP-003 | DevEnvironment | – | – | TC-ENV-004 | Draft |
| REQ-ENV-005 | high | REQ-REP-003 | DevEnvironment | – | – | TC-ENV-005 | Draft |
| REQ-ENV-006 | high | REQ-REP-003 | DevEnvironment | – | – | TC-ENV-006 | Draft |
| REQ-ENV-007 | high | REQ-REP-003 | DevEnvironment | – | – | TC-ENV-007 | Draft |
| REQ-ENV-008 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-008 | Draft |
| REQ-ENV-009 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-009 | Draft |
| REQ-ENV-010 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-010 | Draft |
