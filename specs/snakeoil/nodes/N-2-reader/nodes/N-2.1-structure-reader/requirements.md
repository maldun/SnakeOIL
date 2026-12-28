# Requirements: Structure reader N-2.1 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Reading | Structure elements read from the syntax tree | REQ-SRD-001, REQ-SRD-002, REQ-SRD-003, REQ-SRD-004, REQ-SRD-005, REQ-SRD-006, REQ-SRD-007, REQ-SRD-008, REQ-SRD-014, REQ-SRD-015, REQ-SRD-016, REQ-SRD-017, REQ-SRD-018, REQ-SRD-019 |
| 2 | Problems | Problems found while reading | REQ-SRD-009, REQ-SRD-010, REQ-SRD-011, REQ-SRD-012, REQ-SRD-013, REQ-SRD-020, REQ-SRD-021, REQ-SRD-022, REQ-SRD-023, REQ-SRD-024, REQ-SRD-025, REQ-SRD-026, REQ-SRD-027, REQ-SRD-028, REQ-SRD-108, REQ-SRD-127 |
| 3 | Action reading | Action elements read from the syntax tree | REQ-SRD-029, REQ-SRD-030, REQ-SRD-031, REQ-SRD-032, REQ-SRD-033, REQ-SRD-034, REQ-SRD-035 |
| 4 | Action problems | Problems found while reading actions | REQ-SRD-036, REQ-SRD-037, REQ-SRD-038, REQ-SRD-039, REQ-SRD-040, REQ-SRD-041 |
| 5 | Structure form reading | Structure forms read from the syntax tree (slice 7) | REQ-SRD-059, REQ-SRD-060, REQ-SRD-061, REQ-SRD-062, REQ-SRD-063, REQ-SRD-065, REQ-SRD-067, REQ-SRD-069 |
| 6 | Structure form problems | Problems found while reading structure forms (slice 7) | REQ-SRD-064, REQ-SRD-066, REQ-SRD-068, REQ-SRD-070 |
| 7 | Package form reading | Package forms read from the syntax tree (slice 8) | REQ-SRD-071, REQ-SRD-073, REQ-SRD-075, REQ-SRD-076, REQ-SRD-078, REQ-SRD-080, REQ-SRD-081, REQ-SRD-082, REQ-SRD-083, REQ-SRD-084, REQ-SRD-086 |
| 8 | Package form problems | Problems found while reading package forms (slice 8) | REQ-SRD-072, REQ-SRD-074, REQ-SRD-077, REQ-SRD-079, REQ-SRD-085, REQ-SRD-087, REQ-SRD-088, REQ-SRD-089, REQ-SRD-090, REQ-SRD-091, REQ-SRD-092, REQ-SRD-093, REQ-SRD-094 |
| 9 | Derivation form reading | Derivation forms read from the syntax tree (slice 9) | REQ-SRD-095, REQ-SRD-097, REQ-SRD-099, REQ-SRD-101, REQ-SRD-102, REQ-SRD-104 |
| 10 | Derivation form problems | Problems found while reading derivation forms (slice 9) | REQ-SRD-096, REQ-SRD-098, REQ-SRD-100, REQ-SRD-103, REQ-SRD-105, REQ-SRD-106, REQ-SRD-107, REQ-SRD-126 |
| 11 | Lost construct problems | Constructs of structure classes that would be lost | REQ-SRD-109, REQ-SRD-110, REQ-SRD-111, REQ-SRD-119, REQ-SRD-120, REQ-SRD-121 |
| 12 | Demand structure | Helper functions and version classes. Suggestion: discuss – a new warning on existing models | REQ-SRD-128, REQ-SRD-129, REQ-SRD-130 |
| 13 | Connection reading | Reading bind, bound values and member ends | REQ-SRD-131, REQ-SRD-132, REQ-SRD-133, REQ-SRD-134 |
| 14 | Relation reading | Reading asserted relations and formulas | REQ-SRD-135, REQ-SRD-136, REQ-SRD-137 |
| 15 | Reading flows and links | directed attributes, flows, connections, definitions with ends, the arrow; G-CONNECT.LINK | REQ-SRD-139, REQ-SRD-140, REQ-SRD-141, REQ-SRD-142, REQ-SRD-143, REQ-SRD-144, REQ-SRD-145 |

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

### REQ-SRD-004 – Part usages
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each member annotated with a part class of the model as a part usage, and shall report an error naming the member if a member is annotated with another type of the model (a scalar, a unit type or an attribute definition).
- Rationale: Example: `sensor: Sensor` in Thermostat. `q: float` is an error: SysML types a part by a part definition, the attribute form is `attribute[float]` (A-15; the pilot rejected `part q : Real`).
- Parent: REQ-RDR-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-004, TC-SRD-046
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27; A-15 approved 2026-11-28 (maldun), wording follows the implemented behavior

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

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
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-27

### REQ-SRD-014 – Attribute definitions
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each class derived from Attribute as an attribute definition with its name and line.
- Rationale: Example: `class Light(Attribute)` at line 8.
- Parent: REQ-RDR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-014
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-015 – Port definitions
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each class derived from PortDef as a port definition with its Port[direction, T] members as features, in source order.
- Rationale: Example: `light: Port[Out, Light]` gives the feature light, out, type Light.
- Parent: REQ-RDR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-015
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-016 – Typed port usages
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read a member annotated with a port definition of the model as a port usage typed by it.
- Rationale: Example: `on_off_cmd_port: OnOffCmdPort` in User.
- Parent: REQ-RDR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-016
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-017 – Conjugated port usages
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read a member annotated Conjugate[P] for a port definition P of the model as a conjugated port usage typed by P.
- Rationale: Example: `light_port: Conjugate[LightPort]`.
- Parent: REQ-RDR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-017
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-018 – Nested part usages
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read each class nested in a part class, whose only base is Part and which has no keyword in its class header, as a part usage with its own members in source order.
- Rationale: Nesting may be several levels deep. Example: `User` inside `Context`. A nested class with another or a second base, or with a header keyword such as `metaclass=`, is no part usage and is an error (REQ-SRD-023). A nested requirement class is reported only by the requirement reader (REQ-RQR-022).
- Parent: REQ-RDR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-018, TC-SRD-024
- Status: Approved
- History: slice 4 draft, 2026-11-19; A-11 approved 2026-11-25 (maldun), wording follows the implemented behavior; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-019 – Interfaces
- Level: low   Subject: StructureReader
- Group: Reading
- Text: The StructureReader shall read the assignment of connect(A.p, B.q) in a part class as an interface with its name, its two ends and its line.
- Rationale: An end is the name of a nested part and one of its ports. Example: ends User/on_off_cmd_port and Flashlight/on_off_cmd_port.
- Parent: REQ-RDR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-019
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-020 – Unknown interface end
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If an end of connect is neither a port nor a value of a nested part or of a single part member that is declared in the same part class before the connect assignment, then the StructureReader shall report an error naming the end and its line.
- Rationale: Example: `connect(User.nothing, Flashlight.on_off_cmd_port)`. A connect that stands before the nested classes it names is an error (the ends are not defined yet, as in Python itself). A path through a second nested part, `Outer.Inner.port`, is no valid end; deeper paths are a documented limit of this slice (`docs/deviations.md`, D-6). A value as an end is A-99 (G-CONNECT.LINK); a connect of a value and a port is REQ-DGN-067.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-020, TC-SRD-023
- Status: Approved
- History: slice 4 draft, 2026-11-19; A-11 approved 2026-11-25 (maldun), wording follows the implemented behavior; Approved in batch in Emacs on 2026-11-27; A-79 (approved by maldun in chat 2026-12-25): a port of a part member is an end; A-99 (signed by maldun 2026-12-28, G-CONNECT.LINK): a value of a part member is an end

### REQ-SRD-021 – Conjugate of a non-port
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If Conjugate is applied to a type that is not a port definition of the model, then the StructureReader shall report an error naming the type and its line.
- Rationale: Example: `Conjugate[float]`.
- Parent: REQ-RDR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-021
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-022 – Unsupported member of a definition
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If an attribute definition or a port definition has a member that is not a Port[direction, T] feature of a port definition, then the StructureReader shall report an error naming the member and its line.
- Rationale: Example: `x: float` in a PortDef class.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-022
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-023 – Nested class that is no part usage
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a class nested in a part class has a base other than Part alone, or a keyword in its class header, then the StructureReader shall report an error naming the class and its line.
- Rationale: Example: `class E(Part, metaclass=type)`. No such class is read as a part usage.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-024
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun); Approved in batch in Emacs on 2026-11-27

### REQ-SRD-024 – Malformed interface statement
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a connect assignment in a part class has no single name as its target, is not written as `connect(...)` with the imported name, or does not have exactly two ports as positional arguments, then the StructureReader shall report an error naming the statement and its line.
- Rationale: Examples: `a, b = connect(A.p, B.q)`, `snakeoil.connect(A.p, B.q)`, `connect(A.p)`. No such statement is dropped silently.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-025
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun); Approved in batch in Emacs on 2026-11-27

### REQ-SRD-025 – Interface from a port to itself
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If both ends of a connect are the same port, then the StructureReader shall read the interface and report a warning naming the interface and its line.
- Rationale: Owner decision 2026-11-24. The SysML pilot (2026-09.1) accepts such an interface and no rule against it was found in the standard, so the translation goes on. Repeated interfaces over the same two ports are accepted without a message; two interfaces of the same name are an error (REQ-SWR-015). Example: `echo = connect(A.p, A.p)`.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-026
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun); Approved in batch in Emacs on 2026-11-27

### REQ-SRD-026 – Connect outside a part class
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a connect assignment stands at the top level of a file, then the StructureReader shall report an error naming the assigned name and its line.
- Rationale: Owner decision 2026-11-24. An interface belongs inside the part class that holds the ports. Example: `x = connect(Room.A.p, Room.A.p)` at the top level.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-027
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun); Approved in batch in Emacs on 2026-11-27

### REQ-SRD-027 – Ignored top-level statements
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a statement at the top level of a file is no import, no docstring, no class and no function definition, then the StructureReader shall report a warning that the statement is not part of the model and is ignored, naming it and its line.
- Rationale: Owner decision 2026-11-24. A function that takes nothing of the model is warned about unless it is marked (REQ-DGN-020); the others are REQ-SRD-127. Example: `y = 5` and `print("hi")`. Nothing is executed (REQ-SRD-001).
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-028
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun); Approved in batch in Emacs on 2026-11-27; A-66 rationale changed 2026-12-22; 2026-12-23 changed by amendment A-67 (signed by maldun)

### REQ-SRD-028 – Default on a port definition feature
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a feature of a port definition has a default value, then the StructureReader shall report an error naming the feature and its line.
- Rationale: A port feature has no default in this slice. Example: `a: Port[Out, float] = 1.0`.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-029
- Status: Approved
- History: A-11 approved 2026-11-25 (maldun); Approved in batch in Emacs on 2026-11-27

### REQ-SRD-029 – Action definitions
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read each module-level class whose only base is Action, and which has no keyword in its class header, as an action definition with its members in source order.
- Rationale: Example: `IlluminateRegion`. A class with another or a second base is no action definition (REQ-SRD-039).
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-030
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-030 – Nested actions
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read each class nested in an action class, whose only base is Action, as an action usage with its own parameters in source order.
- Rationale: Example: `SendOnOffCmd` inside `IlluminateRegion`; the usage name is the class name as written (A-58).
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-030
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SRD-031 – Action parameters
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read a member annotated Param[D, T] as a parameter with direction D and type T, and a member annotated In or Out alone as a parameter of that direction without a type, and shall report an error naming the parameter if a parameter has a default value.
- Rationale: Example: `light: Param[Out, Light]` has type Light; `on_off_cmd: In` has no type. T is an attribute definition, a unit type or a scalar type of the model; a part as T is an error naming it (A-13). A default value on a parameter is an error, as on the feature of a port definition (REQ-SRD-028; A-14).
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-031, TC-SRD-042, TC-SRD-043
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-13 approved 2026-11-28 (maldun), wording follows the implemented behavior; A-14 approved 2026-11-28 (maldun)

### REQ-SRD-032 – Succession flows
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read the assignment of flow(A.p, B.q) in an action class as a succession flow with its name, its two ends and its line, and shall report an error with the line of the flow if an end does not name a parameter of a nested action that is defined before the flow in the class body.
- Rationale: An end is a nested action and one of its parameters. SysML allows a forward reference (the OMG Flashlight example writes the flows before the nested actions); the rule is the Python rule that a name is defined before it is used, so that the model passes mypy and ruff (OC-2), as for the ends of `connect` (REQ-SRD-020; A-14, decision of maldun 2026-11-28). Example: ends SendOnOffCmd/on_off_cmd and ProduceDirectedLight/on_off_cmd.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-032, TC-SRD-045
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-14 approved 2026-11-28 (maldun), wording follows the implemented behavior

### REQ-SRD-033 – Action usage statements
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read the module-level assignment name = Class() with Class an action class of the model as an action usage with its name, its type and its line.
- Rationale: Example: `illuminate_region = IlluminateRegion()`.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-033
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-034 – Performs in parts
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read the statement perform(u.A, p=v) in a part class as a perform with the usage u, the nested action A, its bindings and its line.
- Rationale: A binding is a parameter name of A and a port of the part with one of its features. The direction is the one of the parameter. Example: `perform(illuminate_region.SendOnOffCmd, on_off_cmd=on_off_cmd_port.on_off_cmd)`.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-034
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-035 – Performs in interfaces
- Level: low   Subject: StructureReader
- Group: Action reading
- Text: The StructureReader shall read the keyword perform=u.f of a connect call as a perform of the flow f of the action usage u inside that interface.
- Rationale: Example: `connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port, perform=illuminate_region.on_off_cmd_flow)`.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-035
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-036 – Unknown action or parameter
- Level: low   Subject: StructureReader
- Group: Action problems
- Text: If a perform, flow or binding names an action usage, nested action, flow or parameter that does not exist, then the StructureReader shall report an error with that name and line.
- Rationale: Example: `perform(illuminate_region.Nothing)` gives an error naming `Nothing`.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-036
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-037 – Binding value that is no port feature
- Level: low   Subject: StructureReader
- Group: Action problems
- Text: If the value of a binding is not a port of the same part with one of its features, then the StructureReader shall report an error with the line of the perform.
- Rationale: Only that form is allowed in slice 5 (owner decision 2026-11-25). Example: `on_off_cmd=5` is an error.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-037
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-038 – Malformed action statement
- Level: low   Subject: StructureReader
- Group: Action problems
- Text: If a flow, perform or action usage statement has a wrong number or kind of arguments, then the StructureReader shall report one error with its line and read nothing from it.
- Rationale: Example: `flow(SendOnOffCmd.on_off_cmd)` with one end, a perform without an action, `x = IlluminateRegion(1)`.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-038, TC-SRD-044
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27; A-14 approved 2026-11-28 (maldun): one error per statement

### REQ-SRD-039 – Nested class that is no action
- Level: low   Subject: StructureReader
- Group: Action problems
- Text: If a class nested in an action class has another base than Action, a second base or a header keyword, then the StructureReader shall report an error with its name and line.
- Rationale: Same rule as REQ-SRD-023 for parts. A module-level class with such a base is covered by REQ-SRD-041.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-039
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-040 – Flow end through nested levels
- Level: low   Subject: StructureReader
- Group: Action problems
- Text: If an end of a flow is not a parameter of a direct nested action, then the StructureReader shall report an error with the line of the flow.
- Rationale: Limit of slice 5, like D-6 for interface ends. Example: `flow(A.B.p, C.q)` is an error.
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-040
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-041 – Module-level class with Action and another base
- Level: low   Subject: StructureReader
- Group: Action problems
- Text: If a module-level class has Action and another base, or a header keyword, then the StructureReader shall report an error with its name and line.
- Rationale: Same rule as REQ-SRD-039 for nested classes. Without it the class would be dropped silently, because REQ-SRD-029 reads only a class with the single base Action. Example: `class X(Action, Part)`. Added 2026-11-26 after the review of batch 4b (maldun).
- Parent: REQ-RDR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-041
- Status: Approved
- History: slice 5 draft, 2026-11-26; Approved in batch in Emacs on 2026-11-27

### REQ-SRD-059 – Attribute definition members
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read each annotated member attribute[T] of a class derived from Attribute as a member of the attribute definition with its name, its type and its line.
- Rationale: Example: `gear_setting: attribute[int]` gives the member `gearSetting : Integer`.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-059
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-060 – Attribute typed by an attribute class
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall accept an attribute class of the model as the type T of an annotation attribute[T].
- Rationale: Example: `status: attribute[VehicleStatus]`. Today only scalars and unit types are types.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-060
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-061 – Reference parts
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read an annotated member Ref[P] of a part class as a part usage marked as reference with its name, its type and its line.
- Rationale: Example: `driver: Ref[Person]`.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-061
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-062 – Abstract part classes
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read a part class decorated with abstract as an abstract part definition.
- Rationale: Example: `@abstract class Vehicle(Part)`. The decorator is read by name, as on_entry is.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-062
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-063 – General types
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read the bases of a module-level class that are part classes of the model as the general types of the part definition, in source order.
- Rationale: Example: `class HumanDrivenPoweredVehicle(HumanDrivenVehicle, PoweredVehicle)`. A class with the single base Part has none.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-063
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-064 – Wrong base of a part class
- Level: low   Subject: StructureReader
- Group: Structure form problems
- Text: If a module-level class has a base that is no part class of the model next to a part base, then the StructureReader shall report an error with the class name and line.
- Rationale: Example: `class X(Vehicle, int)`. Replaces the error of slice 4 for a single part base (REQ-SRD-002 is unchanged).
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-064
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-065 – Multiplicity
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read the annotation Many[P], Many[P, Literal[n]] or Many[P, Literal[lo], Literal[hi]] as a part usage with the lower and upper bound, the unbounded upper bound for Many[P].
- Rationale: Example: `Many[Cylinder, Literal[4], Literal[6]]` is [4..6]; `Many[Wheel, Literal[4]]` is [4]; `Many[VehiclePart]` is [*].
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-065
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-066 – Wrong multiplicity
- Level: low   Subject: StructureReader
- Group: Structure form problems
- Text: If a Many annotation has a bound that is no Literal of a non-negative integer, or a lower bound above the upper bound, then the StructureReader shall report an error with the member name.
- Rationale: Example: `Many[Wheel, Literal[6], Literal[4]]` and `Many[Wheel, 4]`.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-066
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-067 – Subsets
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read the value subsets("name") of a part member as the subsetted member name.
- Rationale: Example: `eng: Engine = subsets("parts")`. The value is never evaluated (REQ-SRD-001).
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-067
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-068 – Subsets of an unknown member
- Level: low   Subject: StructureReader
- Group: Structure form problems
- Text: If the name of a subsets value is no part member of the same class, then the StructureReader shall report an error with the member name and its line.
- Rationale: Example: `subsets("parts")` in a class without the member `parts`.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-068
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-069 – Redefines
- Level: low   Subject: StructureReader
- Group: Structure form reading
- Text: The StructureReader shall read the value redefines(Class.member) of a part member as the redefined member of that general type.
- Rationale: Example: `small_eng: SmallEngine = redefines(Vehicle.eng)` redefines `eng`. The OMG anonymous form `part redefines cyl[4]` needs a name (deviation of OC-1).
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-069
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-070 – Redefines of an unknown member
- Level: low   Subject: StructureReader
- Group: Structure form problems
- Text: If the class of a redefines value is no general type of the owner class, or has no such part member, then the StructureReader shall report an error with the member name and its line.
- Rationale: Example: `redefines(Engine.cyl)` in a class that does not derive from Engine.
- Parent: REQ-RDR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-070
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-071 – Library import reading
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read `from snakeoil.lib.<module> import <name>` as an import of the library member with the SysML name of the module.
- Rationale: Table: isq is ISQ, scalar_values is ScalarValues. The import is private.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-071
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-072 – Unknown library module
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If a model imports a module of snakeoil.lib that has no entry in the table, then the StructureReader shall report an error with the module and the line.
- Rationale: Example: `from snakeoil.lib.mass import Kilogram`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-072
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-073 – Module alias and qualified name
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read the module name from `import snakeoil.lib.<module> as <alias>` or `from snakeoil.lib import <module> [as <alias>]` and `<alias>.<name>` as a qualified SysML library name.
- Rationale: Example: `isq.TorqueValue` is `ISQ::TorqueValue`. One module may have several aliases (A-20).
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-073, TC-SRD-093
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-20 (proposed 2026-11-30, findings of the slice 8 verification): `as` on the from form, several aliases; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-074 – Unknown module alias
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If `<alias>.<name>` names a module alias that was not imported from snakeoil.lib, then the StructureReader shall report an error with the name and the line.
- Rationale: Example: `x: attribute[unknown.Mass]`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-074
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-075 – Public import reading
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read `public_import(<name>)` as the public form of the import of that name.
- Rationale: Example: `from snakeoil.lib.isq import TorqueValue` followed by `public_import(TorqueValue)`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-075
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-076 – Visibility reading
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read the decorators private and public on a part, attribute or port definition class as its visibility.
- Rationale: A class without the decorator has none.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-076
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-077 – Misused visibility mark
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If private or public has arguments or marks no definition class, if both mark one class, or if `public_import` names no import, then the StructureReader shall report an error with the line.
- Rationale: Same rule as REQ-SRD-061 for abstract. A definition class is a part, attribute or port definition class; a nested part class is a part usage, no definition; one class has one visibility (A-20, F-3). `private` and `public` on a requirement function are reported by the RequirementReader (REQ-RQR-031), not a second time here.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-077, TC-SRD-089
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-20 (proposed 2026-11-30, findings of the slice 8 verification): nested part class, both marks; Approved in batch in Emacs on 2026-12-20; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-SRD-078 – Alias reading
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read a module-level assignment `<new> = <name>` of a definition name or a library name as an alias of that name.
- Rationale: Example: `Car = Automobile`, `Torque = isq.TorqueValue`. The target may be another alias (`C = B`, A-20).
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-078, TC-SRD-094
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-20 (proposed 2026-11-30, findings of the slice 8 verification): alias of an alias stated; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-079 – Bad alias
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If the target of an alias is no definition, alias or library member, or its name is already used in the package, then the StructureReader shall report an error with the line.
- Rationale: Example: `Car = Unknown`. Used names are those of definitions, imports, aliases and named comments (A-20). A target with more than one dot (`isq.TorqueValue.x`) is no library member (A-20, F-3).
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-079, TC-SRD-088, TC-SRD-098
- Status: Approved
- History: slice 8 draft, 2026-11-29; A-20 (proposed 2026-11-30, findings of the slice 8 verification): names of comments and imports taken, dotted target; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-080 – Docstring reading
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read the docstring of the module and of each element class (definition, unit type, nested part, action, nested action, state machine, state) and of each relation as its documentation, with the source indentation removed.
- Rationale: A docstring of only blank lines is no documentation, as for requirements (A-07). A-21 (F-3 of the slice 8 verification): the docstrings of unit types, nested parts, actions, state machines and states vanished silently; maldun decided on 2026-11-30 that they are documentation. Example: `class Celsius(float)` with the docstring `Degrees.` gives `attribute def Celsius :> Real { doc /* Degrees. */ }`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-080, TC-SRD-099, TC-CON-040
- Status: Approved
- History: slice 8 draft, 2026-11-29; widened by A-21 (proposed 2026-11-30), draft; Approved in batch in Emacs on 2026-12-20; text changed by A-89

### REQ-SRD-081 – Order of documentation lines
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall keep the lines of a documentation text in their order.
- Rationale: Example: a docstring of two lines gives two lines.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-081
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-082 – Comment reading
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read `comment("text")` and `<name> = comment("text")` at module level as a comment, named by the variable if there is one.
- Rationale: Example: `Comment1 = comment("A named comment.")`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-082
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-083 – Comment about an element
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read `comment("text", about=<name>)` as a comment about the definition or alias of that name.
- Rationale: Example: `comment("About.", about=Automobile)`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-083
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-084 – Documentation of an alias
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall read `doc("text", about=<alias>)` as the documentation of that alias.
- Rationale: Example: `doc("Documentation of the alias.", about=Car)`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-084
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-085 – Bad comment or doc
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If the text of comment or doc is no string literal, or `about` names nothing in the model, or doc is not about an alias, then the StructureReader shall report an error with the line.
- Rationale: Example: `comment(5)`, `doc("t", about=Automobile)`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-085
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-086 – Imported name as attribute type
- Level: low   Subject: StructureReader
- Group: Package form reading
- Text: The StructureReader shall accept the name of a library import as the type of an attribute member.
- Rationale: Example: after `from snakeoil.lib.isq import TorqueValue`, the member `torque: attribute[TorqueValue]` has the type TorqueValue; the import makes the name known to SysML.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-086
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-087 – Unknown library member
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If an import or a qualified name `<alias>.<name>` names a member that the stub of its snakeoil.lib module does not define, then the StructureReader shall report an error with the name and the line.
- Rationale: F-1 of the slice 8 verification: `from snakeoil.lib.isq import Nope` translated with exit code 0 and the pilot rejected `ISQ::Nope`; strict mypy rejects it too. The members of a stub are its classes and type aliases. Example: `x: attribute[isq.Nope]`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-087
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-088 – Taken comment name
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If the name of a named comment is already the name of a definition, an import, an alias or a named comment, then the StructureReader shall report an error with the name and the line.
- Rationale: F-2: a package has one set of member names; the pilot only warns "Duplicate of other owned member name". The first holder keeps the name. Example: `Comment1 = comment("a")` twice.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-088
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-089 – Ignored string statement
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If a string statement is not the first statement of the module or of a class body, then the StructureReader shall report a warning with its line that the string is ignored.
- Rationale: F-3: a string after a member (a "late docstring") vanished without a message; only the first string is documentation (REQ-SRD-080). Example: `"""Late text."""` after `x: attribute[int]`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-095
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-090 – Repeated documentation of an alias
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If a doc statement is about an alias that already has documentation, then the StructureReader shall keep the later text and report a warning with the alias and the line.
- Rationale: F-3: the second `doc(..., about=Car)` replaced the first without a message.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-096
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-091 – Name used before its definition
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If an alias target or an `about` names something defined further down in the file, then the StructureReader shall report an error with the name and the line, saying it is defined later.
- Rationale: F-4 and decision of maldun 2026-11-30: strict mypy rejects a module-level name used before its definition, and the reader agrees (as REQ-SRD-020 for connect). Example: `B = A` before `class A(Part)`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-091
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-092 – Alias as a type
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If an alias is used as a base class or as a member type, then the StructureReader shall report an error with the alias and the line, saying an alias is no type name.
- Rationale: F-4: strict mypy accepts it, but types come from definitions and library imports only; the old message ("undefined type") did not name the cause. Example: `B = A` then `class C(B)`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-090
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-093 – Foreign import
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If a model imports a module of Python itself without a dot in its name, other than typing and `__future__`, then the StructureReader shall report a warning with the module and the line.
- Rationale: Decision E8: `import os` and `from . import x` were ignored without a message; nothing is executed (REQ-SRD-001), so another module cannot add to the model. Relative imports and modules that are no part of Python: REQ-IMP-014 and REQ-IMP-008 (A-90). Dotted modules: REQ-IMP-026 (A-91). Example: `import os`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-097
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-094 – Unsupported library import form
- Level: low   Subject: StructureReader
- Group: Package form problems
- Text: If an import of snakeoil.lib has none of the forms of REQ-SRD-071 and REQ-SRD-073, then the StructureReader shall report an error with the import and the line.
- Rationale: Decision E8, F-6: the code refused these forms, no requirement said so. The forms are `from snakeoil.lib.<module> import <name>`, `from snakeoil.lib import <module> [as <alias>]` and `import snakeoil.lib.<module> as <alias>`. Examples: `import snakeoil.lib.isq` without `as`, `from snakeoil.lib.isq import *`, `from snakeoil.lib.isq import TorqueValue as T`.
- Parent: REQ-RDR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-092
- Status: Approved
- History: A-20 (proposed 2026-11-30, findings of the slice 8 verification), draft; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-095 – Requirement definition reading
- Level: low   Subject: StructureReader
- Group: Derivation form reading
- Text: The StructureReader shall read a class derived from Requirement with no member except a docstring as a requirement definition with its documentation.
- Rationale: Example: `class Req1(Requirement): ...` is the definition Req1 without documentation.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-100
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-096 – Requirement definition with members
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a class derived from Requirement has a member besides a docstring, then the StructureReader shall report an error naming the class and stating that constraints need the requirement mark.
- Rationale: Limit of slice 9: a requirement with a constraint is written with `@requirement(id=...)`. Reported with the line. An f-string as the docstring has its own message (F-4).
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-101
- Status: Approved
- History: slice 9 draft, 2026-12-01; slice 9 verification (F-4), fixed 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-097 – Derivation definition reading
- Level: low   Subject: StructureReader
- Group: Derivation form reading
- Text: The StructureReader shall read the members of a class derived from Derivation as ends in source order, each with its name, its kind (original or derived) and its requirement definition.
- Rationale: Example: `r1: Original[Req1]` is the original end r1 of type Req1. The end names of one derivation are unique and an end takes no value (F-2, F-3).
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-102
- Status: Approved
- History: slice 9 draft, 2026-12-01; slice 9 verification (F-2, F-3), fixed 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-098 – Bad derivation definition
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a derivation definition has not exactly one original end, no derived end or an end of another type, then the StructureReader shall report an error naming the definition.
- Rationale: The library requires one original and one or more derived requirements.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-103
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-099 – Part usage reading
- Level: low   Subject: StructureReader
- Group: Derivation form reading
- Text: The StructureReader shall read a module-level assignment of a call of a part class as a part usage with the nested usages of its keyword arguments, recursively.
- Rationale: Example: `system = System(sub1=Subsystem1(), sub2=Subsystem2())` is the usage system of System with the usages sub1 and sub2. The nested usage names of one usage are unique, also by case of the first letter (F-2).
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-104
- Status: Approved
- History: slice 9 draft, 2026-12-01; slice 9 verification (F-2), fixed 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-100 – Bad part usage
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a part usage call names no part class or has an argument that is no keyword call of a part class, then the StructureReader shall report an error naming the usage.
- Rationale: Example: `x = Nope()`, `y = System(Subsystem1())` and `z = System(sub1=3)`; each error has the line of its statement. Only a call of a part class, of an alias or of a class-like (upper case) name that is no other class of the module is read as a usage; the call of a plain function stays a warning (not part of the model), as before slice 9 (F-1).
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-105
- Status: Approved
- History: slice 9 draft, 2026-12-01; slice 9 verification (F-1), fixed 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-101 – Usage context reading
- Level: low   Subject: StructureReader
- Group: Derivation form reading
- Text: The StructureReader shall read a class marked usage and derived from Part as a part usage without a type, with its documentation and with its members in source order, reading each part class member as it reads that member of a part class.
- Rationale: Example: `@usage class Context(Part)` is the context `context` with its nested parts, ports, performs and connections. `@usage` needs a class derived from Part alone and takes no arguments, else an error (F-3).
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-106, TC-SRD-131, TC-SRD-132
- Status: Approved
- History: slice 9 draft, 2026-12-01; slice 9 verification (F-3), fixed 2026-12-01; A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-102 – Reference and satisfy reading
- Level: low   Subject: StructureReader
- Group: Derivation form reading
- Text: The StructureReader shall read `<name> = ref(<usage>)` as a reference to a module-level usage and `<name> = satisfy(<Requirement>, by="<path>")` as a satisfy declaration with its requirement definition and its path.
- Rationale: Example: `req1_1 = satisfy(Req1_1, by="system.sub1")` is the declaration req1_1 of Req1_1 by the path system.sub1.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-107
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-103 – Bad reference or satisfy
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a reference or satisfy declaration names no usage, path or requirement definition, or its name is taken, then the StructureReader shall report an error naming the member.
- Rationale: Example: `by="system.sub9"` when system has no sub9.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-108
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-104 – Derivation usage reading
- Level: low   Subject: StructureReader
- Group: Derivation form reading
- Text: The StructureReader shall read a call of a derivation class in a usage context as a derivation connection with its optional name, its definition and the satisfy declaration bound to each end, in the order of the keywords.
- Rationale: Example: `Req1_Derivation(r1=req1, r1_1=req1_1, r1_2=req1_1)`; the same declaration may serve two ends.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-109
- Status: Approved
- History: slice 9 draft, 2026-12-01; A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-105 – Bad derivation usage
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a derivation usage names an unknown class, an unknown end, leaves an end unbound or binds an end to no declaration, then the StructureReader shall report an error naming the usage.
- Rationale: Example: `Req1_Derivation(r1=req1)` leaves r1_1 and r1_2 unbound. Accepted limits (F-5): the type of a declaration is not compared with the type of the end (TC-SRD-109 binds `response` to a declaration of another requirement), a derivation use binds each end once (a repeated keyword is an error), and a reference to a usage defined later in the file is read.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-110
- Status: Approved
- History: slice 9 draft, 2026-12-01; slice 9 verification (F-2, F-5), fixed 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-106 – Unsupported context content
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a usage context holds a statement that is neither a derivation form nor read in a part class, then the StructureReader shall report an error naming the statement's line.
- Rationale: Example: `x = 3`. It was a warning, and the model was written without the dropped content and with exit code 0; a part class reports the same statement as an error (A-29).
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-111
- Status: Approved
- History: slice 9 draft, 2026-12-01; A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-107 – Taken names of derivation elements
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If the name of a derivation form element is already taken, then the StructureReader shall report an error naming the name.
- Rationale: One set of taken names (definitions, imports, aliases, comments), as for the package forms (REQ-SRD-088); the error names the first line.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-112
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-108 – Class without a base class
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a class at the top level of a model file has no base class and no requirement decorator, then the StructureReader shall report an error at the line of the class, naming the class and saying that it needs a base class.
- Rationale: Verification of G-MVP, F-1: such a class was dropped without a message (a forgotten `(Part)`, a mistyped requirement decorator, `@usage` without Part). Owner decision 2026-12-05: error, also for an empty class. A class inside a function stays a helper (REQ-SRD-027); a nested class is REQ-SRD-015's concern. Example: `class Wheel:` on line 4 gives an error at line 4 naming Wheel.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-113, TC-TRN-010
- Status: Approved
- History: A-22 proposed 2026-12-05; Approved confirmed in Emacs on 2026-12-05

### REQ-SRD-109 – Decorator a class kind does not have
- Level: low   Subject: StructureReader
- Group: Lost construct problems
- Text: If a class read by the StructureReader has a decorator that is not defined for its kind, then the StructureReader shall report an error naming class and decorator at the decorator's line. Defined are: for a part class `abstract`, `private`, `public`; for an attribute and a port definition `private`, `public`; for a usage context `usage`; for any other class none. The forms `snakeoil.<mark>` of these marks count as the marks (REQ-SRD-119); any other dotted name is not defined.
- Rationale: Verification of G-MVP (second), G-1: it was ignored without a message. Owner decision 2026-12-05: error, also for harmless ones such as `@final`. Defined: part class `abstract`, `private`, `public`; attribute and port definition `private`, `public`; usage context `usage`; nested part, unit type, action, nested action, requirement definition and derivation definition none. The attribute forms of the class marks count as the marks (REQ-SRD-119, A-25); any other dotted name is not defined. Classes with a requirement decorator belong to the RequirementReader. Where REQ-SRD-061 or REQ-SRD-077 already report the decorator, that stays the one error, and a class without a base keeps the one error of REQ-SRD-108.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-114
- Status: Approved
- History: A-24 proposed 2026-12-05; A-25 proposed 2026-12-05: rationale (attribute forms of the class marks); Approved in batch in Emacs on 2026-12-11

### REQ-SRD-110 – Class keyword
- Level: low   Subject: StructureReader
- Group: Lost construct problems
- Text: If a class read by the StructureReader has a class keyword, then the StructureReader shall report one error naming the class and the keyword at the line of the class; the message names the class keyword for every class kind.
- Rationale: Verification of G-MVP (second), G-1: `class Lamp(Part, metaclass=type)` lost the keyword. Nested parts, actions, machines and states already report it (REQ-SRD-023, REQ-SRD-039, REQ-SRD-056); that stays the one error, as does REQ-SRD-108 for a class without a base.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-115
- Status: Approved
- History: A-24 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11

### REQ-SRD-111 – Extra decorator on a port method
- Level: low   Subject: StructureReader
- Group: Lost construct problems
- Text: If a port method has a decorator besides `port`, then the StructureReader shall report an error naming the method and the decorator at the decorator's line.
- Rationale: Verification of G-MVP (second), G-1: `@final` above `@port` was ignored without a message.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-116
- Status: Approved
- History: A-24 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11

### REQ-SRD-119 – Attribute form of a class mark
- Level: low   Subject: StructureReader
- Group: Lost construct problems
- Text: The StructureReader shall read the class decorators `snakeoil.abstract`, `snakeoil.private`, `snakeoil.public` and `snakeoil.usage` as the marks of the same plain name. Only the module name `snakeoil` counts; the method marks `port`, `transition`, `on_entry` and `on_exit` have no attribute form, and the message for them says to write the mark without the module.
- Rationale: These forms were read before A-24, which made them errors; the draft of A-24 did not say so. Owner decision 2026-12-05: accept them, as `snakeoil.requirement` is accepted (REQ-RQR-029). A misplaced one is reported like the plain form, once. Only the module name `snakeoil` counts. Method marks (`port`, `transition`, `on_entry`, `on_exit`) have no attribute form.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-124
- Status: Approved
- History: A-25 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11

### REQ-SRD-120 – Type parameters, repeated base, port default
- Level: low   Subject: StructureReader
- Group: Lost construct problems
- Text: If a class or a method of a class has type parameters, or a class names the same base class twice, or a part member `Port[...]` has a value, then the StructureReader shall report an error naming the class or member and the construct.
- Rationale: Verification of A-24/A-25, F-3: these were dropped without a message. Split from the proposal's REQ-SRD-120 by node: the behavior part is REQ-SRD-122 to 125. Functions outside a class and classes inside functions are not read and give no error (REQ-SRD-027); F-A4 of the A-26 verification.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-125
- Status: Approved
- History: A-26 proposed 2026-12-06, wording approved by maldun 2026-12-11; A-27 proposed 2026-12-11: text (or a method of a class), rationale; Approved in batch in Emacs on 2026-12-11

### REQ-SRD-121 – Assignment target that is not a name
- Level: low   Subject: StructureReader
- Group: Lost construct problems
- Text: If an assignment in a part class has a target that is not a plain name, then the StructureReader shall report an error naming the target.
- Rationale: Verification of A-24/A-25, F-2b: `x, y = 1, 2`, `self.x = 3` and `d['x'] = 3` were dropped.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-126
- Status: Approved
- History: A-26 proposed 2026-12-06, wording approved by maldun 2026-12-11; Approved in batch in Emacs on 2026-12-11

### REQ-SRD-126 – Names in a usage context
- Level: low   Subject: StructureReader
- Group: Derivation form problems
- Text: If a part class member and a reference or satisfy declaration of a usage context have the same name, then the StructureReader shall report an error naming it.
- Rationale: Example: the member `vehicle: Vehicle` beside `vehicle = ref(vehicle)`.
- Parent: REQ-RDR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-133
- Status: Approved
- History: A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SRD-127 – Example run
- Level: low   Subject: StructureReader
- Group: Problems
- Text: If a function at the top level of a file without the `requirement` decorator has a parameter whose type names a part class or a state machine of that file, then the StructureReader shall report an error at the line of the function, naming the function and saying that example runs are not supported yet.
- Rationale: NFR-3, found with the alarm clock of G-BEHAVIOR.SELF: such a function was dropped with exit code 0 and no message. One error for each function, also for `async def`. A function without such a type cannot be told from a helper and gets the warning of REQ-DGN-020 unless marked. A function with the `requirement` decorator is a requirement (REQ-SYN-043). Temporary: G-BEHAVIOR.RUNS replaces it when runs get a meaning. Example: `def one_use(use: Usage) -> None:` with `class Usage(StateMachine)`.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-134
- Status: Approved
- History: A-66 proposed 2026-12-22; Approved confirmed in Emacs on 2026-12-22; 2026-12-23 changed by amendment A-67 (signed by maldun)

### REQ-SRD-131 – Read bind
- Level: low   Subject: StructureReader
- Group: Connection reading
- Text: The StructureReader shall read a bind statement as a binding with its two resolved ends and its line.
- Rationale: An end is a member name with a feature name, or an own port.
- Parent: REQ-SYN-065
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-011
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-SRD-132 – Read a bound value
- Level: low   Subject: StructureReader
- Group: Connection reading
- Text: The StructureReader shall read an attribute value that names a value of a part member as the bound end of that attribute.
- Rationale: Literal defaults stay as they are.
- Parent: REQ-SYN-066
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-012
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-SRD-133 – Resolve ends
- Level: low   Subject: StructureReader
- Group: Connection reading
- Text: The StructureReader shall resolve an end against the members declared before it in the same part class and give the member name; the feature named after the dot may be inherited or imported; of several inherited members with that name it is the one Python finds.
- Rationale: One rule for bind, declared values and connect. An inherited part member is no end, because Python's class body cannot see its name. Inherited features follow the rules of the general types.
- Parent: REQ-SYN-067
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-003, TC-CON-030
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25; text changed by A-83; text changed by A-87

### REQ-SRD-134 – Bind of an end with itself
- Level: low   Subject: StructureReader
- Group: Connection reading
- Text: If both ends of a bind are the same, then the StructureReader shall read the binding and report a warning naming it and its line.
- Rationale: As for connect (REQ-SRD-025).
- Parent: REQ-SYN-065
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-024
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-SRD-128 – Unsafe function
- Level: low   Subject: StructureReader
- Group: Demand structure
- Text: The StructureReader shall leave out a function decorated with `unsafe` that takes no part and no state machine, with a warning naming the function and its line as unsafe.
- Rationale: SYN-062 as amended by A-72. Also `snakeoil.unsafe`. The message says that unsafe code is still in the model.
- Parent: REQ-RDR-018
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-SRD-129 – Function without a mark
- Level: low   Subject: StructureReader
- Group: Demand structure
- Text: If a top-level function that takes no part and no state machine has neither a `requirement` nor an `unsafe` decorator, then the StructureReader shall report a warning naming the function and its line.
- Rationale: DGN-020. The message says that the function is left out. Also `async def`, and other decorators do not count as a mark.
- Parent: REQ-RDR-018
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-SRD-130 – Version class left to the requirement reader
- Level: low   Subject: StructureReader
- Group: Demand structure
- Text: The StructureReader shall leave a class derived from a requirement class to the RequirementReader without reporting a problem.
- Rationale: Today `class Short(Long)` is an unsupported base class. Also without a decorator: the requirement reader reports that (REQ-RQR-051).
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-SRD-135 – Read a relation
- Level: low   Subject: StructureReader
- Group: Relation reading
- Text: The StructureReader shall read an asserted relation as a member of the part with its optional name, its formula and its line, in the order of the source.
- Rationale: IF-002 v12.
- Parent: REQ-SYN-076
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SRD-136 – Read a formula
- Level: low   Subject: StructureReader
- Group: Relation reading
- Text: The StructureReader shall read the value `Expression(...)` of an attribute as the formula of that attribute.
- Rationale: IF-002 v12.
- Parent: REQ-SYN-078
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SRD-137 – Members in a formula
- Level: low   Subject: StructureReader
- Group: Relation reading
- Text: The StructureReader shall resolve each path in a formula from the part itself through the members that a part has or inherits, the member being the one that Python finds.
- Rationale: The rule of A-87.
- Parent: REQ-SYN-076
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-032
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SRD-139 – Read a directed attribute
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall read a part member annotated Param[In, T] or Param[Out, T] as an attribute of type T with the direction in or out.
- Rationale: The type is read as for `attribute[T]`.
- Parent: REQ-SYN-080
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-041
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SRD-140 – Read a flow between values
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall read a flow assignment in a part class as a flow with its name, its two resolved ends in the given order and its line.
- Rationale: Ends resolve as in REQ-SRD-133.
- Parent: REQ-SYN-082
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-043
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SRD-141 – Read a connection between values
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall read a connect assignment whose ends are values as a connection with its name, its two resolved ends and its line.
- Rationale: A connect of two ports stays an interface (REQ-SRD-020).
- Parent: REQ-SYN-083
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-045
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SRD-142 – Read a definition with ends
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall read a class derived from Connection or Interface as a definition of that kind with its two ends in source order.
- Rationale: An end has a name, a type and, for a port, whether it is conjugated.
- Parent: REQ-SYN-084, REQ-SYN-087
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-046, TC-CON-048
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SRD-143 – Read a use of a definition
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall read the assignment of a call of a definition as a usage of that definition with each resolved end matched to its end by keyword.
- Rationale: The order of the keywords does not matter.
- Parent: REQ-SYN-085, REQ-SYN-088
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-046, TC-CON-048
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SRD-144 – Read an arrow
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall read an arrow assignment between ports as the interface that a connect assignment with the same ends gives.
- Rationale: One model element for both forms, so the writer cannot tell them apart.
- Parent: REQ-SYN-086
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-047
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-SRD-145 – Direction of a port
- Level: low   Subject: StructureReader
- Group: Reading flows and links
- Text: The StructureReader shall take a port as sending if all directed features of its definition are out and it is not conjugated, or all are in and it is conjugated.
- Rationale: It receives in the two opposite cases; otherwise it both sends and receives, or neither (no directed feature). Inherited features count.
- Parent: REQ-SYN-086
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-047, TC-CON-056, TC-CON-057
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-SRD-001 | low | REQ-RDR-001 | StructureReader | – | – | TC-SRD-001 | Draft |
| REQ-SRD-002 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-002 | Draft |
| REQ-SRD-003 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-003 | Draft |
| REQ-SRD-004 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-004, TC-SRD-046 | Draft |
| REQ-SRD-005 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-005 | Draft |
| REQ-SRD-006 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-006 | Draft |
| REQ-SRD-007 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-007 | Draft |
| REQ-SRD-008 | low | REQ-RDR-002 | StructureReader | – | – | TC-SRD-008 | Draft |
| REQ-SRD-009 | low | REQ-RDR-003 | StructureReader | – | – | TC-SRD-009 | Draft |
| REQ-SRD-010 | low | REQ-RDR-004 | StructureReader | – | – | TC-SRD-010 | Draft |
| REQ-SRD-011 | low | REQ-RDR-005 | StructureReader | – | – | TC-SRD-011 | Draft |
| REQ-SRD-012 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-012 | Draft |
| REQ-SRD-013 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-013 | Draft |
| REQ-SRD-014 | low | REQ-RDR-011 | StructureReader | – | – | TC-SRD-014 | Draft |
| REQ-SRD-015 | low | REQ-RDR-011 | StructureReader | – | – | TC-SRD-015 | Draft |
| REQ-SRD-016 | low | REQ-RDR-011 | StructureReader | – | – | TC-SRD-016 | Draft |
| REQ-SRD-017 | low | REQ-RDR-011 | StructureReader | – | – | TC-SRD-017 | Draft |
| REQ-SRD-018 | low | REQ-RDR-011 | StructureReader | – | – | TC-SRD-018, TC-SRD-024 | Draft |
| REQ-SRD-019 | low | REQ-RDR-011 | StructureReader | – | – | TC-SRD-019 | Draft |
| REQ-SRD-020 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-020, TC-SRD-023 | Draft |
| REQ-SRD-021 | low | REQ-RDR-005 | StructureReader | – | – | TC-SRD-021 | Draft |
| REQ-SRD-022 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-022 | Draft |
| REQ-SRD-023 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-024 | Draft |
| REQ-SRD-024 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-025 | Draft |
| REQ-SRD-025 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-026 | Draft |
| REQ-SRD-026 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-027 | Draft |
| REQ-SRD-027 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-028 | Draft |
| REQ-SRD-028 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-029 | Draft |
| REQ-SRD-029 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-030 | Draft |
| REQ-SRD-030 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-030 | Draft |
| REQ-SRD-031 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-031, TC-SRD-042, TC-SRD-043 | Draft |
| REQ-SRD-032 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-032, TC-SRD-045 | Draft |
| REQ-SRD-033 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-033 | Draft |
| REQ-SRD-034 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-034 | Draft |
| REQ-SRD-035 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-035 | Draft |
| REQ-SRD-036 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-036 | Draft |
| REQ-SRD-037 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-037 | Draft |
| REQ-SRD-038 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-038, TC-SRD-044 | Draft |
| REQ-SRD-039 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-039 | Draft |
| REQ-SRD-040 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-040 | Draft |
| REQ-SRD-041 | low | REQ-RDR-012 | StructureReader | – | – | TC-SRD-041 | Draft |
| REQ-SRD-047 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-047 | Draft |
| REQ-SRD-048 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-048, TC-SRD-058 | Draft |
| REQ-SRD-049 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-049 | Draft |
| REQ-SRD-050 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-050 | Draft |
| REQ-SRD-051 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-051 | Draft |
| REQ-SRD-052 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-052 | Draft |
| REQ-SRD-053 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-053 | Draft |
| REQ-SRD-054 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-054 | Draft |
| REQ-SRD-055 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-055 | Draft |
| REQ-SRD-056 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-056 | Draft |
| REQ-SRD-057 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-057 | Draft |
| REQ-SRD-058 | low | REQ-RDR-013 | StructureReader | – | – | TC-SRD-058 | Draft |
| REQ-SRD-059 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-059 | Draft |
| REQ-SRD-060 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-060 | Draft |
| REQ-SRD-061 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-061 | Draft |
| REQ-SRD-062 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-062 | Draft |
| REQ-SRD-063 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-063 | Draft |
| REQ-SRD-064 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-064 | Draft |
| REQ-SRD-065 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-065 | Draft |
| REQ-SRD-066 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-066 | Draft |
| REQ-SRD-067 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-067 | Draft |
| REQ-SRD-068 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-068 | Draft |
| REQ-SRD-069 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-069 | Draft |
| REQ-SRD-070 | low | REQ-RDR-014 | StructureReader | – | – | TC-SRD-070 | Draft |
| REQ-SRD-071 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-071 | Draft |
| REQ-SRD-072 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-072 | Draft |
| REQ-SRD-073 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-073, TC-SRD-093 | Draft |
| REQ-SRD-074 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-074 | Draft |
| REQ-SRD-075 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-075 | Draft |
| REQ-SRD-076 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-076 | Draft |
| REQ-SRD-077 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-077, TC-SRD-089 | Draft |
| REQ-SRD-078 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-078, TC-SRD-094 | Draft |
| REQ-SRD-079 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-079, TC-SRD-088, TC-SRD-098 | Draft |
| REQ-SRD-080 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-080, TC-SRD-099 | Draft |
| REQ-SRD-081 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-081 | Draft |
| REQ-SRD-082 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-082 | Draft |
| REQ-SRD-083 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-083 | Draft |
| REQ-SRD-084 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-084 | Draft |
| REQ-SRD-085 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-085 | Draft |
| REQ-SRD-086 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-086 | Draft |
| REQ-SRD-087 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-087 | Draft |
| REQ-SRD-088 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-088 | Draft |
| REQ-SRD-089 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-095 | Draft |
| REQ-SRD-090 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-096 | Draft |
| REQ-SRD-091 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-091 | Draft |
| REQ-SRD-092 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-090 | Draft |
| REQ-SRD-093 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-097 | Draft |
| REQ-SRD-094 | low | REQ-RDR-015 | StructureReader | – | – | TC-SRD-092 | Draft |
| REQ-SRD-095 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-100 | Draft |
| REQ-SRD-096 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-101 | Draft |
| REQ-SRD-097 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-102 | Draft |
| REQ-SRD-098 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-103 | Draft |
| REQ-SRD-099 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-104 | Draft |
| REQ-SRD-100 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-105 | Draft |
| REQ-SRD-101 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-106 | Draft |
| REQ-SRD-102 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-107 | Draft |
| REQ-SRD-103 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-108 | Draft |
| REQ-SRD-104 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-109 | Draft |
| REQ-SRD-105 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-110 | Draft |
| REQ-SRD-106 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-111 | Draft |
| REQ-SRD-107 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-112 | Draft |
| REQ-SRD-108 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-113, TC-TRN-010 | Approved |
| REQ-SRD-109 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-114 | Draft |
| REQ-SRD-110 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-115 | Draft |
| REQ-SRD-111 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-116 | Draft |
| REQ-SRD-126 | low | REQ-RDR-016 | StructureReader | – | – | TC-SRD-133 | Draft |
| REQ-SRD-127 | low | REQ-RDR-006 | StructureReader | – | – | TC-SRD-134 | Draft |
| REQ-SRD-128 | low | REQ-RDR-018 | StructureReader | – | – | – | Approved |
| REQ-SRD-129 | low | REQ-RDR-018 | StructureReader | – | – | – | Approved |
| REQ-SRD-130 | low | REQ-RDR-017 | StructureReader | – | – | – | Approved |
