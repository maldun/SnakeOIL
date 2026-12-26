# Requirements: Reader N-2 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Reading | Reading a model into a structure model | REQ-RDR-001, REQ-RDR-002, IF-002, REQ-RDR-007, REQ-RDR-008, IF-006, REQ-RDR-011, REQ-RDR-012, REQ-RDR-013, REQ-RDR-014, REQ-RDR-015, REQ-RDR-016 |
| 2 | Problems | What is reported and when | REQ-RDR-003, REQ-RDR-004, REQ-RDR-005, REQ-RDR-006, REQ-RDR-009, REQ-RDR-010 |
| 3 | Interface contracts | What the node hands to others | IF-007 |
| 4 | Demand reading (node) | What the reader hands on for a demand. Suggestion: accept – internal | REQ-RDR-017, REQ-RDR-018 |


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
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### IF-002 – Structure model interface
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall provide the structure model as a list of unit types and a list of parts, each with its name and line, in source order.
- Rationale: Contract between reader and writer (IF-002). The stand-in is the fake structure-model builder of the writer's checks; the contract is described in contracts/IF-002-structure-model.md.
- Parent: REQ-RDR-002, REQ-STR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-002
- Whole-node: interface of the whole reader; decided at integration step 1 of N-2
- Status: Approved
- History: A-23 proposed 2026-12-05: parent REQ-STR-004 added (one level up); A-23 Approved by maldun 2026-12-05, executed by agent at their request

### REQ-RDR-007 – Requirement model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall provide the requirements of a model as a requirement model.
- Rationale: IF-006.
- Parent: REQ-RQT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RDR-008 – Constraint expressions
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall provide the constraint of a requirement as expression trees over attribute paths, requirement values, literals, comparisons, logic, arithmetic, implication, conditional expressions and always.
- Rationale: IF-006. Subset decided by the owner 2026-11-16 (OQ-9): locals are replaced by their expressions (A-68), no ports, no calls except implies and always.
- Parent: REQ-SYN-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; 2026-12-23 changed by amendment A-68 (signed by maldun)

### REQ-RDR-009 – Requirement problems
- Level: high   Subject: Reader
- Group: Problems
- Text: If a requirement or its constraint is wrong, then the Reader shall report a problem naming the place and the name.
- Rationale: REQ-DGN-001, REQ-DGN-003.
- Parent: REQ-DGN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-009
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RDR-010 – Problem names
- Level: high   Subject: Reader
- Group: Problems
- Text: When the Reader reports a problem about a construct, it shall name the problem after the class, function or member concerned, else after the source text of the construct cut at 40 characters.
- Rationale: Owner decision 2026-11-19 (F-5 of the slice 3 verification; written down by F-4 of the verification of A-04 to A-06): the name in brackets is what the author wrote, not a class of the syntax tree. Example: `print('x')` in a part gives `[print('x')]`; a constraint expression longer than 40 characters ends with three dots at length 40.
- Parent: REQ-DGN-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-010
- Whole-node: holds for all readers of the node; decided at integration step 1 of N-2
- Status: Approved
- History: A-07 (amendments verification F-4), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### IF-006 – Requirement model interface
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall provide the requirement model as contract IF-006 v2 describes, listing the requirements in source order.
- Rationale: Contract between reader and writer (IF-006); see contracts/IF-006-requirement-model.md.
- Parent: REQ-RDR-007, REQ-RQT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-IFC-006
- Whole-node: interface of the whole reader; decided at integration step 2 of N-2
- Status: Approved
- History: A-23 proposed 2026-12-05: parent REQ-RQT-001 added (one level up); A-23 Approved by maldun 2026-12-05, executed by agent at their request; 2026-12-23 changed by amendment A-70 (signed by maldun)

### REQ-RDR-011 – Port, attribute and nesting forms in the model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall hand attribute definitions, port definitions, conjugated and typed port usages, nested part usages and interfaces to the Writer in the structure model.
- Rationale: IF-002 is extended to v2 by the slice 4 plan (no amendment: planned before implementation); the additions keep the old fields.
- Parent: REQ-SYN-012, REQ-SYN-013, REQ-SYN-014, REQ-SYN-015, REQ-SYN-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-011
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RDR-012 – Action forms in the model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall hand action definitions, action usages, parameters, succession flows and performs to the Writer in the structure model.
- Rationale: IF-002 is extended to v3 by the slice 5 plan (planned before implementation, no amendment); the additions keep the old fields. The contract file is protected and staged for the owner.
- Parent: REQ-SYN-017, REQ-SYN-018, REQ-SYN-019, REQ-SYN-020, REQ-SYN-021, REQ-SYN-022
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-012
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-RDR-013 – State machine forms in the model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall hand state machines with their subject, states, initial state, entry and exit actions and transitions with guards to the Writer in the structure model.
- Rationale: IF-002 is extended to v4 by the slice 6 plan (planned before implementation); the additions keep the old fields. The contract file is protected and staged for the owner.
- Parent: REQ-SYN-006, REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-013
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved confirmed in Emacs on 2026-11-28

### REQ-RDR-014 – Structure forms in the model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall hand attribute definition members, reference parts, abstract parts, general types, multiplicities, subsettings and redefinitions to the Writer in the structure model.
- Rationale: IF-002 is extended to v5 by the slice 7 plan (planned before implementation); the additions keep the old fields. The contract file is protected and staged for the owner.
- Parent: REQ-SYN-023, REQ-SYN-024, REQ-SYN-025, REQ-SYN-026, REQ-SYN-027, REQ-SYN-028, REQ-SYN-029
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RDR-014
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-RDR-015 – Package forms in the model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall hand imports, visibilities, aliases, documentation and comments to the Writer in the structure model.
- Rationale: IF-002 is extended to v6 by the slice 8 plan (planned before implementation) and to v7 by A-21 (documentation of the other elements); the additions keep the old fields. The contract file is protected and staged for the owner.
- Parent: REQ-SYN-030, REQ-SYN-031, REQ-SYN-032, REQ-SYN-033, REQ-SYN-034, REQ-SYN-035, REQ-SYN-036, REQ-SYN-037
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-RDR-015
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-RDR-016 – Derivation forms in the model
- Level: high   Subject: Reader
- Group: Reading
- Text: The Reader shall hand requirement definitions, derivation definitions, part usages with nested usages and usage contexts to the Writer in the structure model.
- Rationale: IF-002 is extended to v8 by the slice 9 plan (planned before implementation); the additions keep the old fields. The contract file is protected and staged for the owner.
- Parent: REQ-SYN-038, REQ-SYN-039, REQ-SYN-040, REQ-SYN-041, REQ-SYN-042
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-RDR-016
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-RDR-017 – Demand forms in the model
- Level: high   Subject: Reader
- Group: Demand reading (node)
- Text: The Reader shall provide each requirement with its subject, its conditions in source order, its own values and the name of the requirement that it is a version of.
- Rationale: Needs a new version of IF-006: several conditions, values, base requirement, conditional expression.
- Parent: REQ-SYN-043
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RDR-018 – Unmarked functions
- Level: high   Subject: Reader
- Group: Demand reading (node)
- Text: The Reader shall leave out each top-level function that is no part of the model, with a warning naming the function and its line.
- Rationale: maldun, 2026-12-23: also an `unsafe` function warns. A function that takes a part or a machine stays an error (REQ-SRD-127).
- Parent: REQ-DGN-020
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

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
| REQ-RDR-007 | high | REQ-RQT-001 | Reader | – | – | TC-RDR-007 | Draft |
| REQ-RDR-008 | high | REQ-SYN-004 | Reader | – | – | TC-RDR-008 | Draft |
| REQ-RDR-009 | high | REQ-DGN-003 | Reader | – | – | TC-RDR-009 | Draft |
| REQ-RDR-010 | high | REQ-DGN-001 | Reader | – | – | TC-RDR-010 | Draft |
| REQ-RDR-011 | high | REQ-SYN-012, REQ-SYN-013, REQ-SYN-014, REQ-SYN-015, REQ-SYN-016 | Reader | – | – | TC-RDR-011 | Draft |
| IF-006 | high | REQ-RDR-007 | Reader | – | – | TC-IFC-006 | Draft |
| REQ-RDR-012 | high | REQ-SYN-017, REQ-SYN-018, REQ-SYN-019, REQ-SYN-020, REQ-SYN-021, REQ-SYN-022 | Reader | – | – | TC-RDR-012 | Draft |
| REQ-RDR-013 | high | REQ-SYN-006, REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006 | Reader | – | – | TC-RDR-013 | Draft |
| REQ-RDR-014 | high | REQ-SYN-023, REQ-SYN-024, REQ-SYN-025, REQ-SYN-026, REQ-SYN-027, REQ-SYN-028, REQ-SYN-029 | Reader | – | – | TC-RDR-014 | Draft |
| REQ-RDR-015 | high | REQ-SYN-030, REQ-SYN-031, REQ-SYN-032, REQ-SYN-033, REQ-SYN-034, REQ-SYN-035, REQ-SYN-036, REQ-SYN-037 | Reader | – | – | TC-RDR-015 | Draft |
| REQ-RDR-016 | high | REQ-SYN-038, REQ-SYN-039, REQ-SYN-040, REQ-SYN-041, REQ-SYN-042 | Reader | – | – | TC-RDR-016 | Draft |
| REQ-RDR-017 | high | REQ-SYN-043 | Reader | – | – | – | Approved |
| REQ-RDR-018 | high | REQ-DGN-020 | Reader | – | – | – | Approved |

### IF-007 – Behavior model interface
- Level: high   Subject: Reader
- Group: Interface contracts
- Text: The Reader shall provide the state machines of a model as a list in the structure model, each with its name, line, subject, states and transitions, in source order.
- Rationale: Contract between behavior reader and behavior writer (IF-007): the list `state_machines` of the structure model (IF-002 v4); no separate model. The stand-in is built from fixed data of the Snake example.
- Parent: REQ-BEH-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-007
- Whole-node: interface of the whole reader; decided at integration step 3 of N-2
- Status: Approved
- History: A-23 proposed 2026-12-05; A-23 Approved by maldun 2026-12-05, executed by agent at their request
