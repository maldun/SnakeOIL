# Requirements: Reader N-2 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Reading | Reading a model into a structure model | REQ-RDR-001, REQ-RDR-002, IF-002 |
| 2 | Problems | What is reported and when | REQ-RDR-003, REQ-RDR-004, REQ-RDR-005, REQ-RDR-006 |

## Requirements

### REQ-RDR-001 – Read without running
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall read a model file into a structure model without executing the file.
- Rationale: REQ-SYN-002: models are data, never run.
- Parent: REQ-SYN-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-001
- Status: Draft
- History: –

### REQ-RDR-002 – Structure model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall provide the parts, attributes, ports and unit types of a model as a structure model.
- Rationale: IF-002.
- Parent: REQ-STR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-002
- Status: Draft
- History: –

### REQ-RDR-003 – Invalid Python
- Level: high   Subject: Reader
- Group: Problems
- Text: If a model file is not valid Python 3.12 source, then the Reader shall report a problem with the position of the first error.
- Rationale: REQ-SYN-001.
- Parent: REQ-SYN-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-003
- Status: Draft
- History: –

### REQ-RDR-004 – Missing annotation
- Level: high   Subject: Reader
- Group: Problems
- Text: If a member of a part has no type annotation, then the Reader shall report a problem naming it.
- Rationale: REQ-SYN-003.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-004
- Status: Draft
- History: –

### REQ-RDR-005 – Undefined type
- Level: high   Subject: Reader
- Group: Problems
- Text: If a member uses a type that is not a scalar type, a unit type or a part of the model, then the Reader shall report the undefined type.
- Rationale: REQ-DGN-002.
- Parent: REQ-DGN-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-005
- Status: Draft
- History: –

### REQ-RDR-006 – Unsupported construct
- Level: high   Subject: Reader
- Group: Problems
- Text: If a model uses a construct outside the supported subset, then the Reader shall report it as unsupported.
- Rationale: REQ-DGN-003.
- Parent: REQ-DGN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-006
- Status: Draft
- History: –

### IF-002 – Structure model interface
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall provide the structure model as a list of unit types and a list of parts, each with its name and line, in source order.
- Rationale: Contract between reader and writer (IF-002). The stand-in is the fake structure-model builder of the writer's checks; the contract is described in contracts/IF-002-structure-model.md.
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-002
- Status: Draft
- History: –

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-RDR-001 | high | REQ-SYN-002 | Reader | – | – | TC-RDR-001 | Draft |
| REQ-RDR-002 | high | REQ-STR-004 | Reader | – | – | TC-RDR-002 | Draft |
| REQ-RDR-003 | high | REQ-SYN-001 | Reader | – | – | TC-RDR-003 | Draft |
| REQ-RDR-004 | high | REQ-SYN-003 | Reader | – | – | TC-RDR-004 | Draft |
| REQ-RDR-005 | high | REQ-DGN-002 | Reader | – | – | TC-RDR-005 | Draft |
| REQ-RDR-006 | high | REQ-DGN-003 | Reader | – | – | TC-RDR-006 | Draft |
| IF-002 | high | REQ-RDR-002 | Reader | – | IF-002 | TC-IFC-002 | Draft |
