# Requirements: Structure writer N-3.1 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Package and types | Package, imports and type names | REQ-SWR-001, REQ-SWR-002, REQ-SWR-003 |
| 2 | Structure elements | Parts, attributes, ports, unit types | REQ-SWR-004, REQ-SWR-005, REQ-SWR-006, REQ-SWR-007, REQ-SWR-008, REQ-SWR-009, REQ-SWR-010, REQ-SWR-016, REQ-SWR-017, REQ-SWR-018, REQ-SWR-019, REQ-SWR-020 |
| 3 | Layout and problems | Layout of the text, name warnings | REQ-SWR-011, REQ-SWR-012, REQ-SWR-021, REQ-SWR-065 |
| 4 | Names | Names the SysML text can hold | REQ-SWR-013, REQ-SWR-014, REQ-SWR-015 |
| 5 | Action elements | Action elements written as SysML | REQ-SWR-022, REQ-SWR-023, REQ-SWR-024, REQ-SWR-025, REQ-SWR-026, REQ-SWR-027 |
| 6 | Action layout and problems | Order and name collisions for actions | REQ-SWR-028, REQ-SWR-029 |
| 7 | Structure form elements | Structure forms written as SysML (slice 7) | REQ-SWR-037, REQ-SWR-038, REQ-SWR-039, REQ-SWR-040, REQ-SWR-041, REQ-SWR-042, REQ-SWR-043 |
| 8 | Package form elements | Package forms written as SysML (slice 8) | REQ-SWR-044, REQ-SWR-045, REQ-SWR-046, REQ-SWR-047, REQ-SWR-048, REQ-SWR-049, REQ-SWR-050, REQ-SWR-051, REQ-SWR-052, REQ-SWR-053, REQ-SWR-054 |
| 9 | Derivation form elements | Derivation forms written as SysML (slice 9) | REQ-SWR-055, REQ-SWR-056, REQ-SWR-057, REQ-SWR-058, REQ-SWR-059, REQ-SWR-060, REQ-SWR-061, REQ-SWR-062, REQ-SWR-063, REQ-SWR-064, REQ-SWR-066, REQ-SWR-067 |
| 10 | Interface contracts | What the node hands to others | IF-008 |
| 11 | Connection writing | Writing bind and bound attributes | REQ-SWR-068, REQ-SWR-069 |
| 12 | Relation writing | Writing asserted relations and formulas | REQ-SWR-070, REQ-SWR-071 |
| 13 | Writing flows and links | directed attributes, flows, connections and definitions with ends; G-CONNECT.LINK | REQ-SWR-073, REQ-SWR-074, REQ-SWR-075, REQ-SWR-076, REQ-SWR-077, REQ-SWR-078 |

## Requirements

### REQ-SWR-001 – Package name
- Level: low   Subject: StructureWriter
- Group: Package and types
- Text: The StructureWriter shall name the package after the model module as it is written.
- Rationale: Example: module `thermostat_structure` gives `package thermostat_structure`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

### REQ-SWR-007 – Member names
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write member names exactly as they are in the model: it shall neither remove nor add an underscore and shall not change the case of a letter.
- Rationale: REQ-STR-007; A-57 withdrew REQ-SWR-014 (the camel case rule) and this requirement carries its place. Examples: `max_safe`, `a__b`, `_x`, `x_`, `r1_1` and `a_1` stay as they are. The old conversion lives on in the comparison with the originals (REQ-CHK-017).
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-007, TC-SWR-014
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57); REQ-SWR-014 withdrawn into this requirement 2026-12-21 (maldun)

### REQ-SWR-008 – Declarative port definitions
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write a declarative port as a port definition named after its owner and the port, with one directed feature, and a port usage typed by it.
- Rationale: REQ-STR-008. The owner is the part, followed by the names of the nested parts around the port; owner, nested parts and port name are joined with underscores and end in `_Port` (A-57). Example: port power_on of Heater gives `port def Heater_power_on_Port { in power_on : Boolean; }` and `port power_on : Heater_power_on_Port;`; the same port in the nested part Coil of Heater gives `port def Heater_Coil_power_on_Port`. The same rule holds for signature ports (REQ-SWR-009).
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-008, TC-SWR-023
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun), wording follows the implemented behavior; Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

### REQ-SWR-012 – Reserved name warning
- Level: low   Subject: StructureWriter
- Group: Layout and problems
- Text: When a member name or an action member name equals a reserved name, the StructureWriter shall report a warning to the Diagnostics.
- Rationale: REQ-DGN-004. An action member is a parameter, a nested action or a flow of an action definition, at any depth (A-13). Example: `start` as a parameter.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-012, TC-SWR-033
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27; A-13 approved 2026-11-28 (maldun), wording follows the implemented behavior

### REQ-SWR-013 – Quoted names
- Level: low   Subject: StructureWriter
- Group: Names
- Text: The StructureWriter shall write a name in single quotes if it is a SysML keyword, starts with a digit or contains a character other than an ASCII letter, digit or underscore.
- Rationale: Found by the slice 2 verification (F-5) and the pilot: `part`, `1model` and `größe` are rejected unquoted, `'part'`, `'1model'` and `'größe'` are accepted. A single quote inside a name is escaped with a backslash. Example: member `in` gives `attribute 'in' : Integer;`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-013
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27; Provisional VAL-004 settled (confirmed for 0.1.0, A-65 2026-12-22): further keywords found in real models come as feedback items, first from G-CONCEPT.OWN

### REQ-SWR-014 – Camel case rule (withdrawn)
- Level: low   Subject: StructureWriter
- Group: Names
- Text: The StructureWriter shall write every name exactly as it is in the model, as REQ-SWR-007 states; this requirement is withdrawn.
- Rationale: Superseded by REQ-SWR-007 (A-57). It was the camel case rule (F-5, A-22); the rule lives on in the comparison with the originals (REQ-CHK-017).
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-014
- Status: Superseded
- History: Approved in batch in Emacs on 2026-11-27; A-22 proposed 2026-12-05 (digits); A-57 and A-58 proposed 2026-12-21 (maldun signed A-57); withdrawn, superseded by REQ-SWR-007, 2026-12-21 (maldun)

### REQ-SWR-015 – Name collisions
- Level: low   Subject: StructureWriter
- Group: Names
- Text: If two definitions of the package, two members of a part or two features of a port definition get the same SysML name, then the StructureWriter shall report an error naming both.
- Rationale: Found by the slice 2 verification (F-6); since A-57 names are not converted, so only a name that is used twice collides. Example: error naming `max_safe` for two members `max_safe`.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-015
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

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
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-019 – Nested part usages
- Level: low   Subject: StructureWriter
- Group: Structure elements
- Text: The StructureWriter shall write a nested part as `part name { ... }` with its members inside, one indentation step deeper, and its name as written.
- Rationale: Example: `ReflectingSource` gives `part ReflectingSource {` (A-58: the translator derives no name; the comparison lowers the first letter).
- Parent: REQ-WRT-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-020, TC-SWR-023
- Status: Approved
- History: slice 4 draft, 2026-11-19; A-11 approved 2026-11-25 (maldun), wording follows the implemented behavior; Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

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
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-022 – Action definitions
- Level: low   Subject: StructureWriter
- Group: Action elements
- Text: The StructureWriter shall write an action definition as `action def Name { ... }` and a nested action as `action name { ... }`, with the members one indentation step deeper.
- Rationale: The nested name is written as it is (REQ-SWR-019, A-58). Example: `action SendOnOffCmd {`.
- Parent: REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-024
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-023 – Parameters
- Level: low   Subject: StructureWriter
- Group: Action elements
- Text: The StructureWriter shall write a parameter as `in name : Type;` or `out name : Type;`, and without ` : Type` if it has no type.
- Rationale: Example: `out light : Light;` and `in onOffCmd;`.
- Parent: REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-025
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-024 – Succession flows
- Level: low   Subject: StructureWriter
- Group: Action elements
- Text: The StructureWriter shall write a flow as `succession flow name from a.p to b.q;` in the action that holds it, with the name the StructureReader gives the flow.
- Rationale: Example: `succession flow lightFlow from produceDirectedLight.light to reflectLight.light;`.
- Parent: REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-026
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-025 – Action usages
- Level: low   Subject: StructureWriter
- Group: Action elements
- Text: The StructureWriter shall write an action usage as `action name : Type;` with its name as written.
- Rationale: Example: `illuminate_region` gives `action illuminate_region : IlluminateRegion;`.
- Parent: REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-027
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-026 – Performs
- Level: low   Subject: StructureWriter
- Group: Action elements
- Text: The StructureWriter shall write a perform as `perform usage.action;`, or as a block with one `in` or `out` binding `name = port.feature;` per binding.
- Rationale: The direction is the one of the parameter. Example: `perform illuminateRegion.sendOnOffCmd { out onOffCmd = onOffCmdPort.onOffCmd; }`.
- Parent: REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-028
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-027 – Performs in interfaces
- Level: low   Subject: StructureWriter
- Group: Action elements
- Text: The StructureWriter shall write an interface with a perform as the interface line without the semicolon, followed by a block with the perform.
- Rationale: Example: `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort {` then `perform illuminateRegion.onOffCmdFlow;` then `}`.
- Parent: REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-029
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-028 – Order of action definitions
- Level: low   Subject: StructureWriter
- Group: Action layout and problems
- Text: The StructureWriter shall write the action definitions, each followed by its usages, after the port definitions and before the part definitions, in source order.
- Rationale: Keeps the output the same for the same model (REQ-WRT-002). Extends REQ-SWR-021.
- Parent: REQ-WRT-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-030
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SWR-029 – Name collisions in actions
- Level: low   Subject: StructureWriter
- Group: Action layout and problems
- Text: If two members of one action (parameters, nested actions or flows), two action usages, or an action usage and a definition of the package, get the same name, then the StructureWriter shall report an error naming both.
- Rationale: Applies the collision rule of REQ-SWR-015 to the members of an action and to action usages; the members of one action share one namespace, and the action usages share the package namespace with the definitions (A-13). Example: the usage `glow` and the attribute definition `glow`.
- Parent: REQ-SWR-015, REQ-WRT-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-031, TC-SWR-032
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-13 approved 2026-11-28 (maldun), wording follows the implemented behavior; A-23 proposed 2026-12-05: parent REQ-WRT-007 added (one level up); A-23 Approved by maldun 2026-12-05, executed by agent at their request; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-037 – Attribute definition members
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write each member of an attribute definition as an attribute usage with its name as written and its type inside the attribute definition.
- Rationale: Example: `attribute def VehicleStatus { attribute gear_setting : Integer; }`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-041
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-038 – Reference part usages
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write a part usage marked as reference with the keywords ref part.
- Rationale: Example: `ref part driver : Person;`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-042
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-039 – Abstract part definitions
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write the keyword abstract before part def for an abstract part definition.
- Rationale: Example: `abstract part def Vehicle {`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-043
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-040 – General types
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write the general types of a part definition after its name as :> and the type names separated by commas.
- Rationale: Example: `part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-044
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-041 – Multiplicity
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write the multiplicity of a part usage as [*], [n] or [lo..hi] directly after the type name.
- Rationale: Example: `part cyl : Cylinder[4..6];`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-045
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-042 – Subsets
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write the subsetted member of a part usage as the keyword subsets and its name as written after the type.
- Rationale: Example: `part eng : Engine subsets parts;`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-046
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-043 – Redefines
- Level: low   Subject: StructureWriter
- Group: Structure form elements
- Text: The StructureWriter shall write the redefined member of a part usage as the keyword redefines and its name as written after the type.
- Rationale: Example: `part small_eng : SmallEngine redefines eng;`.
- Parent: REQ-WRT-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-047
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-044 – Imports
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the imports of the model after the standard import, in source order, as `private import <Package>::<Name>;`.
- Rationale: Example: `private import ISQ::TorqueValue;`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-048
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-045 – Public import
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the keyword public before an import that was made public.
- Rationale: Example: `public import ISQ::TorqueValue;`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-049
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-046 – Visibility keyword
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the keyword private or public before part def, attribute def or port def of a marked definition, and none for an unmarked one.
- Rationale: Example: `private part def Automobile { }`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-050
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-047 – Alias
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write an alias as `alias <Name> for <Target>;` with the qualified name of a library target and every other name in the form of REQ-SWR-013.
- Rationale: Example: `alias Torque for ISQ::TorqueValue;`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-051, TC-SWR-058
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-20 (proposed 2026-11-30, findings of the slice 8 verification): quoting stated; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-048 – Alias body
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write an alias with documentation or comments with a body that holds them, and an alias without them with a semicolon.
- Rationale: Example: `alias Car for Automobile { doc /* ... */ }`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-052
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-049 – Documentation block
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the documentation of a package or element as a doc block in the form of REQ-RQW-012, REQ-RQW-014 and REQ-RQW-015, as its first element, giving the element a body if it has none.
- Rationale: One line is `doc /* text */`; several lines get one asterisk each. A-21: the elements are definitions, unit types, nested parts, actions, nested actions, state machines and states; `attribute def Celsius :> Real;` becomes a body with the doc block, a state without documentation stays `state on;`. The real pilot accepted these forms on 2026-11-30.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-053, TC-SWR-060
- Status: Approved
- History: slice 8 draft, 2026-11-29; widened by A-21 (proposed 2026-11-30), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-050 – Comments
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write a named comment as `comment <Name> /* text */` and a comment about an element as `comment about <Name> /* text */`, with the names in the form of REQ-SWR-013.
- Rationale: Example: `comment about Automobile /* ... */`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-054, TC-SWR-058
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-20 (proposed 2026-11-30, findings of the slice 8 verification): quoting stated; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-051 – Qualified library type
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the type of an attribute that is a library member with its qualified name.
- Rationale: Example: `attribute torque : ISQ::TorqueValue;`.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-055
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-052 – Alias name collision
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: If two aliases, or an alias and a definition, get the same name in SysML, then the StructureWriter shall report an error with both names.
- Rationale: Same rule as REQ-SWR-036 for state machines.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-056
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-053 – Order of a package
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the documentation and the imports of a package first, then all other elements in the order of the model file.
- Rationale: A fixed order keeps the output stable.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-057
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-054 – Comment text
- Level: low   Subject: StructureWriter
- Group: Package form elements
- Text: The StructureWriter shall write the text of a comment in the form of REQ-RQW-014 and REQ-RQW-015, without spaces at the end of a line.
- Rationale: Same form as documentation (REQ-SWR-049). Example: `a */ b` is written `a * / b`. F-6 of the slice 8 verification: nothing pinned it.
- Parent: REQ-WRT-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-059
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-055 – Requirement definition
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write a requirement definition without constraint as `requirement def <name>;`, or with a body holding its documentation.
- Rationale: Example: `requirement def Req1;`.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-061
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-056 – Derivation definition
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write a derivation definition as `#derivation connection def <name>` with one `end #original` or `end #derive` line per end, in source order.
- Rationale: Example: `end #original r1 : Req1;`.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-062
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-057 – Part usage
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write a module-level part usage as `part <name> : <Type>` with a body of its nested usages, or `;` if it has none.
- Rationale: Example: `part system : System { part sub1 : Subsystem1; }`.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-063
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-058 – Usage context and reference
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write a usage context as `part <name> { ... }` and a reference as `ref :>> <usage>;` as its first line after the documentation.
- Rationale: Example: `ref :>> system;`.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-064
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-059 – Satisfy declaration
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write a satisfy declaration as `satisfy requirement <name> : <Requirement> by <path>;`.
- Rationale: Example: `satisfy requirement req1_1 : Req1_1 by system.sub1;`.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-065
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-060 – Derivation usage
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write a derivation usage as `#derivation connection [<name>] : <Definition>` with one `end <end> ::> <declaration>;` line per end in the order of the bindings.
- Rationale: Example: `end r1_2 ::> req1_1;`.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-066
- Status: Approved
- History: slice 9 draft, 2026-12-01; A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-061 – Derivation import
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write `private import RequirementDerivation::*;` once, after the ScalarValues import, if the model has a derivation definition or usage, and otherwise not.
- Rationale: Models without derivations keep their output byte for byte.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-067
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-062 – Order and collisions of derivation elements
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall report an error for two requirement definitions, derivation definitions, part usages or contexts with the same SysML name.
- Rationale: The writer groups blocks by kind (REQ-SWR-011). Example: the usages `Sys1` and `sys1` both give the SysML name `sys1`, as for the collisions of slices 5 and 6.
- Parent: REQ-WRT-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-068
- Status: Approved
- History: slice 9 draft, 2026-12-01; A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-063 – Part members of a usage context
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall write the part class members of a usage context with the text they have in a part definition, in source order together with its other members.
- Rationale: Example: `part context { part user { ... } interface userToFlashlight connect ... }`.
- Parent: REQ-WRT-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-069, TC-SWR-070
- Status: Approved
- History: A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-064 – Name checks in a usage context
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: The StructureWriter shall check the names of the members of a usage context for collisions and reserved words as it checks the members of a part definition.
- Rationale: Example: the members `max_safe` and `maxSafe` of one context are one error.
- Parent: REQ-WRT-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-071
- Status: Approved
- History: A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-065 – Order of blocks
- Level: low   Subject: StructureWriter
- Group: Layout and problems
- Text: The StructureWriter shall place its blocks and those of the requirement and behavior writers by the line of their element, states and transitions of a machine included.
- Rationale: Example: a requirement class between two part classes is written between them. A generated port definition stays before its owner.
- Parent: REQ-WRT-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-072, TC-SWR-073
- Status: Approved
- History: A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-066 – Members that hide names
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: If the name of a member in the SysML text equals that of an element referred to in its body or below it, then the StructureWriter shall report an error naming the member.
- Rationale: Bodies are part definitions, usage contexts, attribute and port definitions, actions, part usages, state machines, derivation definitions and the package, with the members they inherit and the parameters of a perform. Referred to are the types of members as written (Integer, Real, ISQ), generated port definitions, the requirement, derivation definition and path start of a derivation form, the action usage of a perform, the port of a perform binding and the subject type of a state machine. Satisfy and named derivation members hide too. The package holds the definitions, the aliases, and the names the writer imports or uses: ScalarValues with a scalar type, the root of an import or an alias target (ISQ), RequirementDerivation, derivation, original and derive with a derivation form. A member that is a `ref` is that element. A member named like its own type keeps its earlier error.
- Parent: REQ-WRT-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085, TC-SWR-086, TC-SWR-089
- Status: Approved
- History: A-32 proposed 2026-12-15; A-34 proposed 2026-12-16; A-35 proposed 2026-12-19; A-36 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-067 – Names of library features
- Level: low   Subject: StructureWriter
- Group: Derivation form elements
- Text: If a name in the model means a feature of the library in the place where the writer uses it, then the StructureWriter shall report an error naming it.
- Rationale: A part, action, port definition or requirement inherits features such as `start` or `done`; the pilot reads such a name as the feature, not as the usage or definition of the model, and accepts or rejects the output (verification of A-34, H-1, and of A-35, H-1, H-2, M-3). Places: the path of a satisfy, a `ref`, the usage of a perform or of an interface, the port of a perform binding, the type of a member of a part, a port definition, an action and an attribute definition, the subject and its type in a requirement. Each place has its own set in `writer/library_features.py`, written by `tools/probe_library_features.py` for the pinned pilot release from the library files; a large check repeats the probe. `parts` and `items` stay free in a satisfy path.
- Parent: REQ-WRT-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-087, TC-SWR-088, TC-SWR-090
- Status: Approved
- History: A-35 proposed 2026-12-19; A-36 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-SWR-068 – Write a binding
- Level: low   Subject: StructureWriter
- Group: Connection writing
- Text: The StructureWriter shall write each binding as `bind a = b;` with quoted names where SysML needs them.
- Rationale: Same quoting as for interfaces.
- Parent: REQ-STR-044
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-011
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-SWR-069 – Write a bound attribute
- Level: low   Subject: StructureWriter
- Group: Connection writing
- Text: The StructureWriter shall write a bound attribute as `attribute name : Type = member.name;`.
- Rationale: Example: `attribute shown_speed : Real = motor.speed;`.
- Parent: REQ-STR-045
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-012
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-SWR-070 – Write a relation
- Level: low   Subject: StructureWriter
- Group: Relation writing
- Text: The StructureWriter shall write an asserted relation as `assert constraint name { formula }`, without the name if it has none.
- Rationale: The form of SysML v2.
- Parent: REQ-SYN-076
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SWR-071 – Write a formula
- Level: low   Subject: StructureWriter
- Group: Relation writing
- Text: The StructureWriter shall write the formula of an attribute as its value: `attribute name : Type = formula;`.
- Rationale: The form of SysML v2.
- Parent: REQ-SYN-078
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SWR-073 – Write a directed attribute
- Level: low   Subject: StructureWriter
- Group: Writing flows and links
- Text: The StructureWriter shall write a directed attribute as `in attribute name : Type;` or `out attribute name : Type;`.
- Rationale: With a value as for an attribute.
- Parent: REQ-STR-051
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-041
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SWR-074 – Write a flow
- Level: low   Subject: StructureWriter
- Group: Writing flows and links
- Text: The StructureWriter shall write a flow as `flow name from a to b;` with quoted names where SysML needs them.
- Rationale: Not `succession flow`, which is the form of actions.
- Parent: REQ-STR-052
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-043
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SWR-075 – Write a connection
- Level: low   Subject: StructureWriter
- Group: Writing flows and links
- Text: The StructureWriter shall write a connection as `connection name connect a to b;`.
- Parent: REQ-STR-053
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-045
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SWR-076 – Write a connection definition
- Level: low   Subject: StructureWriter
- Group: Writing flows and links
- Text: The StructureWriter shall write a connection definition as `connection def Name { end attribute a : T; end attribute b : T; }`.
- Rationale: One end per line.
- Parent: REQ-STR-054
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-046
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SWR-077 – Write a usage of a definition
- Level: low   Subject: StructureWriter
- Group: Writing flows and links
- Text: The StructureWriter shall write a usage of a definition as `connection` or `interface`, `name : Def connect e1 ::> a to e2 ::> b;`, ends in the order of the definition.
- Parent: REQ-STR-055, REQ-STR-058
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-046, TC-CON-048
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SWR-078 – Write an interface definition
- Level: low   Subject: StructureWriter
- Group: Writing flows and links
- Text: The StructureWriter shall write an interface definition as `interface def Name { end port a : P; end port b : ~P; }`, with `~` only for a conjugated end.
- Parent: REQ-STR-057
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-048
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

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
| REQ-SWR-012 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-012, TC-SWR-033 | Draft |
| REQ-SWR-013 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-013 | Draft |
| REQ-SWR-014 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-014 | Approved |
| REQ-SWR-015 | low | REQ-WRT-001 | StructureWriter | – | – | TC-SWR-015 | Draft |
| REQ-SWR-016 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-017 | Draft |
| REQ-SWR-017 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-018 | Draft |
| REQ-SWR-018 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-019 | Draft |
| REQ-SWR-019 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-020, TC-SWR-023 | Draft |
| REQ-SWR-020 | low | REQ-WRT-006 | StructureWriter | – | – | TC-SWR-021 | Draft |
| REQ-SWR-021 | low | REQ-WRT-002 | StructureWriter | – | – | TC-SWR-022 | Draft |
| REQ-SWR-022 | low | REQ-WRT-007 | StructureWriter | – | – | TC-SWR-024 | Draft |
| REQ-SWR-023 | low | REQ-WRT-007 | StructureWriter | – | – | TC-SWR-025 | Draft |
| REQ-SWR-024 | low | REQ-WRT-007 | StructureWriter | – | – | TC-SWR-026 | Draft |
| REQ-SWR-025 | low | REQ-WRT-007 | StructureWriter | – | – | TC-SWR-027 | Draft |
| REQ-SWR-026 | low | REQ-WRT-007 | StructureWriter | – | – | TC-SWR-028 | Draft |
| REQ-SWR-027 | low | REQ-WRT-007 | StructureWriter | – | – | TC-SWR-029 | Draft |
| REQ-SWR-028 | low | REQ-WRT-002 | StructureWriter | – | – | TC-SWR-030 | Draft |
| REQ-SWR-029 | low | REQ-SWR-015 | StructureWriter | – | – | TC-SWR-031, TC-SWR-032 | Draft |
| REQ-SWR-030 | low | REQ-WRT-008 | StructureWriter | – | – | TC-SWR-034 | Draft |
| REQ-SWR-031 | low | REQ-WRT-008 | StructureWriter | – | – | TC-SWR-035 | Draft |
| REQ-SWR-032 | low | REQ-WRT-008 | StructureWriter | – | – | TC-SWR-036 | Draft |
| REQ-SWR-033 | low | REQ-WRT-008 | StructureWriter | – | – | TC-SWR-037 | Draft |
| REQ-SWR-034 | low | REQ-WRT-002 | StructureWriter | – | – | TC-SWR-038 | Draft |
| REQ-SWR-035 | low | REQ-SWR-015 | StructureWriter | – | – | TC-SWR-039 | Draft |
| REQ-SWR-036 | low | REQ-SWR-015 | StructureWriter | – | – | TC-SWR-040 | Draft |
| REQ-SWR-037 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-041 | Draft |
| REQ-SWR-038 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-042 | Draft |
| REQ-SWR-039 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-043 | Draft |
| REQ-SWR-040 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-044 | Draft |
| REQ-SWR-041 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-045 | Draft |
| REQ-SWR-042 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-046 | Draft |
| REQ-SWR-043 | low | REQ-WRT-009 | StructureWriter | – | – | TC-SWR-047 | Draft |
| REQ-SWR-044 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-048 | Draft |
| REQ-SWR-045 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-049 | Draft |
| REQ-SWR-046 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-050 | Draft |
| REQ-SWR-047 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-051, TC-SWR-058 | Draft |
| REQ-SWR-048 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-052 | Draft |
| REQ-SWR-049 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-053, TC-SWR-060 | Draft |
| REQ-SWR-050 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-054, TC-SWR-058 | Draft |
| REQ-SWR-054 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-059 | Draft |
| REQ-SWR-051 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-055 | Draft |
| REQ-SWR-052 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-056 | Draft |
| REQ-SWR-053 | low | REQ-WRT-010 | StructureWriter | – | – | TC-SWR-057 | Draft |
| REQ-SWR-055 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-061 | Draft |
| REQ-SWR-056 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-062 | Draft |
| REQ-SWR-057 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-063 | Draft |
| REQ-SWR-058 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-064 | Draft |
| REQ-SWR-059 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-065 | Draft |
| REQ-SWR-060 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-066 | Draft |
| REQ-SWR-061 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-067 | Draft |
| REQ-SWR-062 | low | REQ-WRT-011 | StructureWriter | – | – | TC-SWR-068 | Draft |
| REQ-SWR-063 | low | REQ-STR-041 | StructureWriter | – | – | TC-SWR-069, TC-SWR-070 | Draft |
| REQ-SWR-064 | low | REQ-STR-041 | StructureWriter | – | – | TC-SWR-071 | Draft |
| REQ-SWR-065 | low | REQ-STR-042 | StructureWriter | – | – | TC-SWR-072, TC-SWR-073 | Draft |
| REQ-SWR-066 | low | REQ-STR-043 | StructureWriter | – | – | TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085, TC-SWR-086, TC-SWR-089 | Draft |
| REQ-SWR-067 | low | REQ-STR-043 | StructureWriter | – | – | TC-SWR-087, TC-SWR-088, TC-SWR-090 | Draft |

### IF-008 – Fragment interface
- Level: low   Subject: StructureWriter
- Group: Interface contracts
- Text: The StructureWriter shall place each block of text lines it receives from the requirement writer and the behavior writer into the package, unchanged and as one contiguous piece.
- Rationale: Contract between the three writers (IF-008). A fragment writer returns a list of lines indented for the package body; there is no sink object. Behavior blocks come before requirement blocks. The stand-in collects blocks in order and assembles no package.
- Parent: REQ-WRT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-008
- Status: Approved
- History: A-23 proposed 2026-12-05; A-23 Approved by maldun 2026-12-05, executed by agent at their request
