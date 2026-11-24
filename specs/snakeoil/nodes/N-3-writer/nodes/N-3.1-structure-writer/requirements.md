# Requirements: Structure writer N-3.1 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Package and types | Package, imports and type names | REQ-SWR-001, REQ-SWR-002, REQ-SWR-003 |
| 2 | Structure elements | Parts, attributes, ports, unit types | REQ-SWR-004, REQ-SWR-005, REQ-SWR-006, REQ-SWR-007, REQ-SWR-008, REQ-SWR-009, REQ-SWR-010, REQ-SWR-016, REQ-SWR-017, REQ-SWR-018, REQ-SWR-019, REQ-SWR-020 |
| 3 | Layout and problems | Layout of the text, name warnings | REQ-SWR-011, REQ-SWR-012, REQ-SWR-021 |
| 4 | Names | Names the SysML text can hold | REQ-SWR-013, REQ-SWR-014, REQ-SWR-015 |

## Requirements

### REQ-SWR-001 – Package name
- Level: low   Subject: StructureWriter
- Group: Package and types
- Text: The StructureWriter shall name the package after the model module in upper camel case.
- Rationale: Example: module `thermostat_structure` gives `package ThermostatStructure`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-001
- Status: Draft
- History: –

### REQ-SWR-002 – Scalar import
- Level: low   Subject: StructureWriter
- Group: Package and types
- Text: The StructureWriter shall write the scalar value library import as the first line inside the package.
- Rationale: Round 03. Example: `private import ScalarValues::*;`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-002
- Status: Draft
- History: –

### REQ-SWR-003 – Scalar types
- Level: low   Subject: StructureWriter
- Group: Package and types
- Text: The StructureWriter shall write the types int, float, bool and str as Integer, Real, Boolean and String.
- Rationale: REQ-STR-003.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-003
- Status: Draft
- History: –

### REQ-SWR-004 – Part definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each part as a SysML part definition of the same name.
- Rationale: Example: `part def Heater { }`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-004
- Status: Draft
- History: –

### REQ-SWR-005 – Part usages
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each part-typed member as a SysML part usage.
- Rationale: Example: `part sensor : Sensor;`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-005
- Status: Draft
- History: –

### REQ-SWR-006 – Attribute usages
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each attribute as a SysML attribute usage with its type and default value.
- Rationale: Example: `attribute width : Integer = 20;`. Defaults are written as: int and float as in the source, bool as `true` or `false`, str in double quotes with backslash and quote escaped.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-006
- Status: Draft
- History: –

### REQ-SWR-007 – Member names
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write member names in lower camel case.
- Rationale: REQ-STR-007. Example: `max_safe` gives `maxSafe`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-007
- Status: Draft
- History: –

### REQ-SWR-008 – Declarative port definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write a declarative port as a port definition named after its owner and the port, with one directed feature, and a port usage typed by it.
- Rationale: REQ-STR-008. The owner is the part, followed by the names of the nested parts around the port; the port name is written in upper camel case. Example: port power_on of Heater gives `port def HeaterPowerOnPort { in powerOn : Boolean; }` and `port powerOn : HeaterPowerOnPort;`; the same port in the nested part Coil of Heater gives `port def HeaterCoilPowerOnPort`. The same rule holds for signature ports (REQ-SWR-009).
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-008, TC-SWR-023
- Status: Draft
- History: A-11 approved 2026-11-25 (maldun), wording follows the implemented behavior

### REQ-SWR-009 – Signature port definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write a signature port as a port definition with one in feature per input and one out feature for the output.
- Rationale: REQ-STR-009. Example: `status(setpoint: Celsius) -> Celsius` gives in setpoint and out result.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-009
- Status: Draft
- History: –

### REQ-SWR-010 – Unit type definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each unit type as an attribute definition that specializes its SysML base type.
- Rationale: REQ-STR-010. Example: `attribute def Celsius :> Real;`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-010
- Status: Draft
- History: –

### REQ-SWR-011 – Layout
- Level: low   Subject: StructureWriter
- Group: Layout and problems
- Text: The StructureWriter shall indent with four spaces, end lines with LF and end the text with one LF.
- Rationale: REQ-REP-001 across machines.
- Parent: REQ-WRT-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-011
- Status: Draft
- History: –

### REQ-SWR-012 – Reserved name warning
- Level: low   Subject: StructureWriter
- Group: Layout and problems
- Text: When a member name equals a reserved name, the StructureWriter shall report a warning to the Diagnostics.
- Rationale: REQ-DGN-004.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-012
- Status: Draft
- History: –

### REQ-SWR-013 – Quoted names
- Level: low   Subject: StructureWriter
- Group: Names
- Text: The StructureWriter shall write a name in single quotes if it is a SysML keyword, starts with a digit or contains a character other than an ASCII letter, digit or underscore.
- Rationale: Found by the slice 2 verification (F-5) and the pilot: `part`, `1model` and `größe` are rejected unquoted, `'part'`, `'1model'` and `'größe'` are accepted. A single quote inside a name is escaped with a backslash. Example: member `in` gives `attribute 'in' : Integer;`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Provisional: VAL-004 – the list of SysML keywords (123 words rejected by pilot 2026-09.1 as names, listed in the test spec)
- Verified by: TC-SWR-013
- Status: Draft
- History: –

### REQ-SWR-014 – Camel case rule
- Level: low   Subject: StructureWriter
- Group: Names
- Text: The StructureWriter shall remove an underscore between two letters or digits and capitalize the character after it, and keep every other underscore.
- Rationale: Replaces the reading of REQ-SWR-007 for odd names (F-5). Examples: `max_safe` gives `maxSafe`, `a__b` gives `aB`, `_x` and `_` stay as they are, `x_` stays `x_`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-014
- Status: Draft
- History: –

### REQ-SWR-015 – Name collisions
- Level: low   Subject: StructureWriter
- Group: Names
- Text: If two definitions of the package, two members of a part or two features of a port definition get the same SysML name, then the StructureWriter shall report an error naming both.
- Rationale: Found by the slice 2 verification (F-6): `max_safe` and `maxSafe`, port `p_q` and `pQ` and a signature parameter called `result` all collide; the pilot only warns. Example: error naming `max_safe` and `maxSafe`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-015
- Status: Draft
- History: –

### REQ-SWR-016 – Attribute definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each attribute definition as `attribute def Name;`.
- Rationale: Example: `attribute def Light;`.
- Parent: REQ-WRT-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-017
- Status: Draft
- History: slice 4 draft, 2026-11-19

### REQ-SWR-017 – Port definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each port definition with one `in` or `out` feature per member, typed by the written type name.
- Rationale: Example: `port def LightPort { out light : Light; }`.
- Parent: REQ-WRT-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-018
- Status: Draft
- History: slice 4 draft, 2026-11-19

### REQ-SWR-018 – Typed and conjugated port usages
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write a port usage as `port name : Type;`, with a tilde before the type if it is conjugated.
- Rationale: Example: `port lightPort : ~LightPort;`.
- Parent: REQ-WRT-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-019
- Status: Draft
- History: slice 4 draft, 2026-11-19

### REQ-SWR-019 – Nested part usages
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write a nested part as `part name { ... }` with its members inside, one indentation step deeper, and its name in camel case with a lower-case first letter.
- Rationale: Example: `ReflectingSource` gives `part reflectingSource {`. The first letter is lower-cased also if the class name has no underscore.
- Parent: REQ-WRT-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-020, TC-SWR-023
- Status: Draft
- History: slice 4 draft, 2026-11-19; A-11 approved 2026-11-25 (maldun), wording follows the implemented behavior

### REQ-SWR-020 – Interfaces
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write each interface as `interface name connect a.p to b.q;`.
- Rationale: Example: `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort;`.
- Parent: REQ-WRT-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-021
- Status: Draft
- History: slice 4 draft, 2026-11-19

### REQ-SWR-021 – Order of definitions
- Level: low   Subject: StructureWriter
- Group: Layout and problems
- Text: The StructureWriter shall write unit types, attribute definitions and port definitions before the part definitions, each kind in source order.
- Rationale: Keeps the output the same for the same model (REQ-WRT-002). The port definitions that the reader derives from a part's own ports keep their place before that part (REQ-SWR-008). Example: `Request` before `RequestPort` before `Room`.
- Parent: REQ-WRT-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-022
- Status: Draft
- History: slice 4 draft, 2026-11-19

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-SWR-001 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-001 | Draft |
| REQ-SWR-002 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-002 | Draft |
| REQ-SWR-003 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-003 | Draft |
| REQ-SWR-004 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-004 | Draft |
| REQ-SWR-005 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-005 | Draft |
| REQ-SWR-006 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-006 | Draft |
| REQ-SWR-007 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-007 | Draft |
| REQ-SWR-008 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-008, TC-SWR-023 | Draft |
| REQ-SWR-009 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-009 | Draft |
| REQ-SWR-010 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-010 | Draft |
| REQ-SWR-011 | low | REQ-WRT-002 | StructureWriter | – | – | TC-SWR-011 | Draft |
| REQ-SWR-012 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-012 | Draft |
| REQ-SWR-013 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-013 | Draft |
| REQ-SWR-014 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-014 | Draft |
| REQ-SWR-015 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-015 | Draft |
| REQ-SWR-016 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-017 | Draft |
| REQ-SWR-017 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-018 | Draft |
| REQ-SWR-018 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-019 | Draft |
| REQ-SWR-019 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-020, TC-SWR-023 | Draft |
| REQ-SWR-020 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-021 | Draft |
| REQ-SWR-021 | low | REQ-WRT-002 | StructureWriter | – | – | TC-SWR-022 | Draft |
