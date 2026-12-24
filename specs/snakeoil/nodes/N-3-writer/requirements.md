# Requirements: Writer N-3 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Writing | Writing the structure model as SysML | REQ-WRT-001, REQ-WRT-002, REQ-WRT-003, REQ-WRT-004, REQ-WRT-005, REQ-WRT-006, REQ-WRT-007, REQ-WRT-008, REQ-WRT-009, REQ-WRT-010, REQ-WRT-011, REQ-WRT-012, REQ-WRT-013, REQ-WRT-014 |
| 2 | Interface contracts | What the node hands to others | IF-003 |
| 3 | Demand writing (node) | What the writer adds for demands. Suggestion: accept – internal | REQ-WRT-015 |


## Requirements

### REQ-WRT-001 – SysML text
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write a structure model as SysML v2 textual notation.
- Rationale: IF-003.
- Parent: REQ-STR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-WRT-002 – Same output
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the same text for the same structure model.
- Rationale: REQ-REP-001.
- Parent: REQ-REP-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-WRT-003 – Accepted by the pilot
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write text that the OMG pilot implementation accepts for a valid structure model.
- Rationale: REQ-REF-005; checked by SMOKE tests in the container.
- Parent: REQ-REF-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-003
- Whole-node: the pilot judges the whole text; decided at integration step 3 of N-3
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-WRT-004 – Requirement definitions
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the requirements of a model as SysML requirement definitions inside the package.
- Rationale: REQ-RQT-001, REQ-RQT-002.
- Parent: REQ-RQT-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-004
- Status: Approved
- History: –; A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-005 – Prose warning
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall report a warning for the prose of every requirement.
- Rationale: REQ-RQT-004.
- Parent: REQ-RQT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-WRT-006 – Port, attribute and nesting forms in SysML
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the additions of the structure model as SysML text accepted by the pilot.
- Rationale: Flashlight structure half is accepted by the pilot (prototype test PRT-07).
- Parent: REQ-STR-011, REQ-STR-012, REQ-STR-013, REQ-STR-014, REQ-STR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-006
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-007 – Action forms in SysML
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the action additions of the structure model as SysML text accepted by the pilot.
- Rationale: Flashlight with `action def` plus an action usage is accepted by the pilot (prototype test PRT-09, 2026-11-25).
- Parent: REQ-STR-016, REQ-STR-017, REQ-STR-018, REQ-STR-019, REQ-STR-020
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-007
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-008 – State machine forms in SysML
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the state machine additions of the structure model as SysML text accepted by the pilot.
- Rationale: Round 01 target `snake_expected.sysml` (PRT-05) and the pilot spike of 2026-11-28: a state definition with `ref` to the subject and guards on its features is accepted.
- Parent: REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006, REQ-REF-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-008
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved confirmed in Emacs on 2026-11-28

### REQ-WRT-009 – Structure forms in SysML
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the structure form additions of the structure model as SysML text accepted by the pilot.
- Rationale: PRT-13 to PRT-17: the pilot accepts the target forms of training 02 to 05.
- Parent: REQ-STR-021, REQ-STR-022, REQ-STR-023, REQ-STR-024, REQ-STR-025, REQ-STR-026, REQ-STR-027, REQ-REF-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-009
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-010 – Package forms in SysML
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the package form additions of the structure model as SysML text accepted by the pilot.
- Rationale: The pilot accepts the target forms of training 01 (spike 2026-11-29).
- Parent: REQ-STR-028, REQ-STR-029, REQ-STR-030, REQ-STR-031, REQ-STR-032, REQ-STR-033, REQ-STR-034, REQ-REF-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-010
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-011 – Derivation forms in SysML
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the derivation form additions of the structure model as SysML text accepted by the pilot.
- Rationale: The pilot accepts the target forms of the RequirementDerivationExample (spike 2026-12-01).
- Parent: REQ-STR-035, REQ-STR-036, REQ-STR-037, REQ-STR-038, REQ-STR-039, REQ-STR-040, REQ-REF-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-WRT-011
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-012 – Members of a usage context
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write each part class member of a class marked usage as it writes that member of a part definition, inside the part usage.
- Rationale: Refines REQ-STR-041 at the level of the Writer (A-37); the check of its name rules is REQ-WRT-014.
- Parent: REQ-STR-041
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-069, TC-TRN-012
- Status: Approved
- History: A-37 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-013 – Order of the model file
- Level: high   Subject: Writer
- Group: Writing
- Text: The Writer shall write the elements of a package in the order of their statements in the model file, after the documentation and the imports.
- Rationale: Refines REQ-STR-042 at the level of the Writer (A-37).
- Parent: REQ-STR-042
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-TRN-013
- Status: Approved
- History: A-37 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-014 – No hidden names
- Level: high   Subject: Writer
- Group: Writing
- Text: If a name in a body, or a name the library gives that body, would hide an element that a statement there refers to, then the Writer shall report an error naming it.
- Rationale: Refines REQ-STR-043 at the level of the Writer (A-37); the rule is written once in the structure writer (REQ-SWR-066, REQ-SWR-067).
- Parent: REQ-STR-043
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085, TC-SWR-086, TC-SWR-087, TC-SWR-088, TC-SWR-089, TC-SWR-090
- Status: Approved
- History: A-37 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-WRT-015 – Demand forms in SysML
- Level: high   Subject: Writer
- Group: Demand writing (node)
- Text: The Writer shall write the demand additions of the requirement model as SysML text accepted by the pilot.
- Rationale: Conditions, values, versions and the conditional expression of IF-006 v2.
- Parent: REQ-RQT-006, REQ-RQT-007, REQ-RQT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-WRT-001 | high | REQ-STR-001 | Writer | – | – | TC-WRT-001 | Draft |
| REQ-WRT-002 | high | REQ-REP-001 | Writer | – | – | TC-WRT-002 | Draft |
| REQ-WRT-003 | high | REQ-REF-005 | Writer | – | – | TC-WRT-003 | Draft |
| REQ-WRT-004 | high | REQ-RQT-002 | Writer | – | – | TC-WRT-004 | Draft |
| REQ-WRT-005 | high | REQ-RQT-004 | Writer | – | – | TC-WRT-005 | Draft |
| REQ-WRT-006 | high | REQ-STR-011, REQ-STR-012, REQ-STR-013, REQ-STR-014, REQ-STR-015 | Writer | – | – | TC-WRT-006 | Draft |
| REQ-WRT-007 | high | REQ-STR-016, REQ-STR-017, REQ-STR-018, REQ-STR-019, REQ-STR-020 | Writer | – | – | TC-WRT-007 | Draft |
| REQ-WRT-008 | high | REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006, REQ-REF-006 | Writer | – | – | TC-WRT-008 | Draft |
| REQ-WRT-009 | high | REQ-STR-021, REQ-STR-022, REQ-STR-023, REQ-STR-024, REQ-STR-025, REQ-STR-026, REQ-STR-027, REQ-REF-007 | Writer | – | – | TC-WRT-009 | Draft |
| REQ-WRT-010 | high | REQ-STR-028, REQ-STR-029, REQ-STR-030, REQ-STR-031, REQ-STR-032, REQ-STR-033, REQ-STR-034, REQ-REF-008 | Writer | – | – | TC-WRT-010 | Draft |
| REQ-WRT-011 | high | REQ-STR-035, REQ-STR-036, REQ-STR-037, REQ-STR-038, REQ-STR-039, REQ-STR-040, REQ-REF-009 | Writer | – | – | TC-WRT-011 | Draft |
| REQ-WRT-015 | high | REQ-RQT-006, REQ-RQT-007, REQ-RQT-008 | Writer | – | – | – | Approved |

### IF-003 – SysML text interface
- Level: high   Subject: Writer
- Group: Interface contracts
- Text: The Writer shall provide the translation of a model as one SysML v2 package in text with line feeds as line ends, ending with one.
- Rationale: Contract between the writer, the reference check and a reading agent (IF-003). The stand-in replays pilot-accepted expected files. Example: `package Snake {` ... `}`.
- Parent: REQ-STR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-003
- Whole-node: interface of the whole writer; decided at integration step 1 of N-3
- Status: Approved
- History: A-23 proposed 2026-12-05; A-23 Approved by maldun 2026-12-05, executed by agent at their request
