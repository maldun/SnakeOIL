# Requirements: Diagnostics N-4 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Problem record | What a problem carries and how it reads | REQ-DIA-001, REQ-DIA-002, REQ-DIA-003, REQ-DIA-004, REQ-DIA-005, IF-004 |
| 2 | Reserved names | Names the SysML libraries already use | REQ-DIA-006, REQ-DIA-007 |

## Requirements

### REQ-DIA-001 – Record fields
- Level: high   Subject: Diagnostics
- Group: Problem record
- Text: The Diagnostics shall record each problem with file, line, column, name, kind and message.
- Rationale: IF-004; FR-13: file, line and name of the offending element.
- Parent: REQ-DGN-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-DIA-002 – Problem kinds
- Level: high   Subject: Diagnostics
- Group: Problem record
- Text: The Diagnostics shall accept the problem kinds error and warning only.
- Rationale: Warnings do not stop the output (REQ-DGN-004), errors do (REQ-DGN-005).
- Parent: REQ-DGN-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-DIA-003 – Message format
- Level: high   Subject: Diagnostics
- Group: Problem record
- Text: The Diagnostics shall format a problem as file:line:column: kind: message [name].
- Rationale: Same shape as compilers and linters, so editors can jump to the place. Example: `m.pyoil:4:5: error: undefined type Foo [Foo]`.
- Parent: REQ-DGN-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-DIA-004 – Reporting order
- Level: high   Subject: Diagnostics
- Group: Problem record
- Text: The Diagnostics shall list problems in the order they were reported.
- Rationale: Identical output for identical input (REQ-REP-001).
- Parent: REQ-REP-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-DIA-005 – Error flag
- Level: high   Subject: Diagnostics
- Group: Problem record
- Text: The Diagnostics shall report that errors exist when at least one problem has the kind error.
- Rationale: Basis of the exit code and of REQ-DGN-005.
- Parent: REQ-DGN-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-DIA-006 – Reserved name warning
- Level: high   Subject: Diagnostics
- Group: Reserved names
- Text: If a name equals an entry of the reserved-name list, then the Diagnostics shall report a warning naming it.
- Rationale: Round 03: the pilot only warned for `start`.
- Parent: REQ-DGN-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-DIA-007 – Reserved name list
- Level: high   Subject: Diagnostics
- Group: Reserved names
- Text: The Diagnostics shall keep a reserved-name list that contains the names start and self.
- Rationale: Both seen as inherited names in round 03 (`start` of StateAction, `self`). Further names are expected from later models.
- Parent: REQ-DGN-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DIA-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; Provisional VAL-003 settled (confirmed for 0.1.0, A-65 2026-12-22): further inherited names found in real models come as feedback items, first from G-CONCEPT.OWN

### IF-004 – Problem record interface
- Level: high   Subject: Diagnostics
- Group: Problem record
- Text: The Diagnostics shall accept a problem record from any node and keep it in reporting order.
- Rationale: Contract between the nodes and the diagnostics (IF-004). The stand-in is the fake problem sink; see contracts/IF-004-problem-record.md.
- Parent: REQ-DIA-001, REQ-DGN-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-004
- Status: Approved
- History: A-23 proposed 2026-12-05: parent REQ-DGN-001 added (one level up); A-23 Approved by maldun 2026-12-05, executed by agent at their request

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-DIA-001 | high | REQ-DGN-001 | Diagnostics | – | – | TC-DIA-001 | Draft |
| REQ-DIA-002 | high | REQ-DGN-005 | Diagnostics | – | – | TC-DIA-002 | Draft |
| REQ-DIA-003 | high | REQ-DGN-001 | Diagnostics | – | – | TC-DIA-003 | Draft |
| REQ-DIA-004 | high | REQ-REP-001 | Diagnostics | – | – | TC-DIA-004 | Draft |
| REQ-DIA-005 | high | REQ-DGN-005 | Diagnostics | – | – | TC-DIA-005 | Draft |
| REQ-DIA-006 | high | REQ-DGN-004 | Diagnostics | – | – | TC-DIA-006 | Draft |
| REQ-DIA-007 | high | REQ-DGN-004 | Diagnostics | – | – | TC-DIA-007 | Draft |
| IF-004 | high | REQ-DIA-001 | Diagnostics | – | IF-004 | TC-IFC-004 | Draft |
