# Requirements: Structure reader N-2.1 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Reading | Structure elements read from the syntax tree | REQ-SRD-001, REQ-SRD-002, REQ-SRD-003, REQ-SRD-004, REQ-SRD-005, REQ-SRD-006, REQ-SRD-007, REQ-SRD-008 |
| 2 | Problems | Problems found while reading | REQ-SRD-009, REQ-SRD-010, REQ-SRD-011, REQ-SRD-012, REQ-SRD-013 |

## Requirements

### REQ-SRD-001 – Syntax tree only
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall obtain the structure of a model from its syntax tree only.
- Rationale: Example: a model whose top level writes a file is read and the file is not written.
- Parent: REQ-RDR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-001
- Status: Draft
- History: –

### REQ-SRD-002 – Part classes
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each class derived from Part as a part definition with its name and line.
- Rationale: Example: `class Heater(Part)` gives part definition Heater at its line.
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-002
- Status: Draft
- History: –

### REQ-SRD-003 – Attributes
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each member annotated attribute[T] as an attribute with its type and default value.
- Rationale: Example: `width: attribute[int] = 20` gives attribute width, type int, default 20. A default must be a plain int, float, str or bool literal, also a negative number; any other default is unsupported (REQ-SRD-012).
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-003
- Status: Draft
- History: –

### REQ-SRD-004 – Part usages
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each member annotated with a part class of the model as a part usage.
- Rationale: Example: `sensor: Sensor` in Thermostat.
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-004
- Status: Draft
- History: –

### REQ-SRD-005 – Declarative ports
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each member annotated Port[direction, T] as a port with its direction and type.
- Rationale: Example: `power_on: Port[In, bool]`.
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-005
- Status: Draft
- History: –

### REQ-SRD-006 – Signature ports
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each function decorated with port as a port whose parameters are inputs and whose return type is the output.
- Rationale: The first parameter self is not an input. Example: `status(self, setpoint: Celsius) -> Celsius` has input setpoint and output Celsius.
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-006
- Status: Draft
- History: –

### REQ-SRD-007 – Unit types
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each class derived from int, float, bool or str as a unit type of that base type.
- Rationale: REQ-SYN-009. Example: `class Celsius(float)`.
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-007
- Status: Draft
- History: –

### REQ-SRD-008 – Source order
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall list parts, members and unit types in the order of the source file.
- Rationale: Identical output for identical input (REQ-REP-001).
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-008
- Status: Draft
- History: –

### REQ-SRD-009 – Syntax error position
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If the source has a syntax error, then the StructureReader shall report the line and column of the first error.
- Rationale: Example: a missing colon at line 4 column 14.
- Parent: REQ-RDR-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-009
- Status: Draft
- History: –

### REQ-SRD-010 – Missing annotation member
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a member of a part has no type annotation, then the StructureReader shall report an error naming the member and its line.
- Rationale: Example: `x = 5` in a Part class.
- Parent: REQ-RDR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-010
- Status: Draft
- History: –

### REQ-SRD-011 – Undefined type member
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If an annotation names a type that is no scalar type, unit type or part of the model, then the StructureReader shall report an error naming the type.
- Rationale: Example: `x: attribute[Foo]` where Foo is not defined.
- Parent: REQ-RDR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-011
- Status: Draft
- History: –

### REQ-SRD-012 – Unsupported statement
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If the body of a part contains anything but annotated members, a docstring, pass or a port function, then the StructureReader shall report it as unsupported.
- Rationale: Example: an `if` statement in a Part class. `pass` is allowed so an empty part can be written `class A(Part): pass`; comments are not statements.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-012
- Status: Draft
- History: –

### REQ-SRD-013 – Finite defaults
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a float default is not a finite number, then the StructureReader shall report it as unsupported.
- Rationale: Found by the slice 2 verification (F-5): `1e999` is read as infinity and written as `inf`, which the pilot rejects. Example: `x: attribute[float] = 1e999` at line 5.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-013
- Status: Draft
- History: –

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-SRD-001 | low | REQ-RDR-001 | StructureReader | – | – | TC-SRD-001 | Draft |
| REQ-SRD-002 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-002 | Draft |
| REQ-SRD-003 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-003 | Draft |
| REQ-SRD-004 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-004 | Draft |
| REQ-SRD-005 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-005 | Draft |
| REQ-SRD-006 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-006 | Draft |
| REQ-SRD-007 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-007 | Draft |
| REQ-SRD-008 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-008 | Draft |
| REQ-SRD-009 | low | REQ-RDR-003 | StructureReader | – | – | TC-SRD-009 | Draft |
| REQ-SRD-010 | low | REQ-RDR-004 | StructureReader | – | – | TC-SRD-010 | Draft |
| REQ-SRD-011 | low | REQ-RDR-005 | StructureReader | – | – | TC-SRD-011 | Draft |
| REQ-SRD-012 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-012 | Draft |
| REQ-SRD-013 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-013 | Draft |
