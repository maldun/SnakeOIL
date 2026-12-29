# Requirements: SnakeOIL (system level, N-0)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- System-level requirements of the G-MVP scope. Children refine them (decomposition.yaml). Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Language syntax | Source rules every model follows; frozen between the subgoals | REQ-SYN-001, REQ-SYN-002, REQ-SYN-003, REQ-SYN-004, REQ-SYN-005 |
| 2 | Language forms | Constraint, state machine, port and unit forms; frozen | REQ-SYN-006, REQ-SYN-007, REQ-SYN-010, REQ-SYN-008, REQ-SYN-011, REQ-SYN-009, REQ-SYN-012, REQ-SYN-013, REQ-SYN-014, REQ-SYN-015, REQ-SYN-016 |
| 3 | Structure translation | Parts and attributes become SysML (first MVP slice) | REQ-STR-001, REQ-STR-002, REQ-STR-003, REQ-STR-004, REQ-STR-005, REQ-STR-006, REQ-STR-007, REQ-STR-042 |
| 4 | Port and unit translation | Ports and unit types become SysML (first MVP slice) | REQ-STR-008, REQ-STR-009, REQ-STR-010 |
| 5 | Requirement translation | Formal constraints and prose become SysML requirements | REQ-RQT-001, REQ-RQT-002, REQ-RQT-003, REQ-RQT-004, REQ-RQT-005 |
| 6 | Behavior translation | State machines with guards become SysML states | REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006 |
| 7 | Problems and diagnostics | What the author sees when a model is wrong | REQ-DGN-001, REQ-DGN-002, REQ-DGN-003, REQ-DGN-004, REQ-DGN-005, REQ-DGN-006, REQ-DGN-007, REQ-DGN-041, REQ-DGN-045 |
| 8 | Reproducibility and environment | Same result everywhere, offline, in the container | REQ-REP-001, REQ-REP-002, REQ-REP-003, REQ-REP-004, REQ-REP-005, REQ-REP-006, REQ-REP-007 |
| 9 | Reference check | Acceptance by the OMG pilot implementation and the example corpus | REQ-REF-001, REQ-REF-002, REQ-REF-003, REQ-REF-004, REQ-REF-005, REQ-REF-006, REQ-REF-007, REQ-REF-008, REQ-REF-009, REQ-REF-010, REQ-REF-011, REQ-REF-012, REQ-REF-013, REQ-REF-014, REQ-REF-015, REQ-REF-016 |
| 10 | Translation command | The translate command and its exit codes | REQ-TRN-001, REQ-TRN-002, REQ-TRN-003, REQ-TRN-004, REQ-TRN-005, REQ-TRN-006, REQ-TRN-007, REQ-TRN-008 |
| 11 | Structure definitions and nesting | Attribute and port definitions, conjugated ports, nested parts and interfaces (Flashlight structure, slice 4) | REQ-STR-011, REQ-STR-012, REQ-STR-013, REQ-STR-014, REQ-STR-015 |
| 12 | Action translation | Actions, succession flows and performs become SysML (Flashlight actions, slice 5) | REQ-STR-016, REQ-STR-017, REQ-STR-018, REQ-STR-019, REQ-STR-020 |
| 13 | Action forms | Action, parameter, flow and perform forms (Flashlight actions, slice 5) | REQ-SYN-017, REQ-SYN-018, REQ-SYN-019, REQ-SYN-020, REQ-SYN-021, REQ-SYN-022 |
| 14 | Structure forms (corpus) | Attribute members, reference parts, abstract, specialization, multiplicity, subsetting and redefinition forms (corpus, slice 7) | REQ-SYN-023, REQ-SYN-024, REQ-SYN-025, REQ-SYN-026, REQ-SYN-027, REQ-SYN-028, REQ-SYN-029 |
| 15 | Structure translation (corpus) | Those forms become SysML (corpus, slice 7) | REQ-STR-021, REQ-STR-022, REQ-STR-023, REQ-STR-024, REQ-STR-025, REQ-STR-026, REQ-STR-027 |
| 16 | Package forms (corpus) | Import, visibility, alias, documentation and comment forms (corpus, slice 8) | REQ-SYN-030, REQ-SYN-031, REQ-SYN-032, REQ-SYN-033, REQ-SYN-034, REQ-SYN-035, REQ-SYN-036, REQ-SYN-037 |
| 17 | Package translation (corpus) | Those forms become SysML (corpus, slice 8) | REQ-STR-028, REQ-STR-029, REQ-STR-030, REQ-STR-031, REQ-STR-032, REQ-STR-033, REQ-STR-034 |
| 18 | Derivation forms (corpus) | Requirement definitions, derivations, part usages and contexts (corpus, slice 9) | REQ-SYN-038, REQ-SYN-039, REQ-SYN-040, REQ-SYN-041, REQ-SYN-042 |
| 19 | Derivation translation (corpus) | Those forms become SysML (corpus, slice 9) | REQ-STR-035, REQ-STR-036, REQ-STR-037, REQ-STR-038, REQ-STR-039, REQ-STR-040, REQ-STR-041, REQ-STR-043 |
| 20 | Demand forms | How a requirement is written: function, method with self, values, versions. Suggestion: discuss – this is what a programmer types | REQ-SYN-043, REQ-SYN-044, REQ-SYN-045, REQ-SYN-046, REQ-SYN-061, REQ-SYN-063 |
| 21 | Demand statements | What may stand inside a constraint and what it means. Suggestion: discuss – it decides what a written demand means | REQ-SYN-047, REQ-SYN-048, REQ-SYN-049, REQ-SYN-050, REQ-SYN-075 |
| 22 | Demand translation | What these forms become in SysML. Suggestion: discuss – other tools read this output | REQ-RQT-006, REQ-RQT-007, REQ-RQT-008 |
| 23 | Demand mistakes | Errors and warnings for wrong demands. Suggestion: discuss – these are the messages the author sees | REQ-DGN-008, REQ-DGN-009, REQ-DGN-010, REQ-DGN-011, REQ-DGN-012, REQ-DGN-017, REQ-DGN-018, REQ-DGN-019, REQ-DGN-021, REQ-DGN-022, REQ-DGN-028 |
| 24 | Unmarked functions | Helper functions in a model: the unsafe mark and the warning without it. Suggestion: discuss – new message and new name of the language | REQ-SYN-062, REQ-DGN-020 |
| 25 | Value mistakes | Errors for values that would be written ambiguously. Suggestion: discuss – these are messages the author sees | REQ-DGN-023, REQ-DGN-024, REQ-DGN-025, REQ-DGN-026 |
| 26 | Version mistakes | Errors for versions the core cannot read clearly. Suggestion: discuss – these are messages the author sees | REQ-DGN-027 |
| 27 | Limits of the translator | What is too large or too deep, the message, and the option and the call that change the limit. Suggestion: discuss – the author sees and writes them | REQ-DGN-029, REQ-TRN-009, REQ-TRN-010, REQ-TRN-011, REQ-TRN-012, REQ-TRN-013, REQ-SYN-064, REQ-DGN-030 |
| 28 | Connecting forms | The new ways to write equal values and ends | REQ-SYN-065, REQ-SYN-066, REQ-SYN-067, REQ-SYN-068, REQ-SYN-069, REQ-SYN-070, REQ-SYN-071, REQ-SYN-072, REQ-SYN-073, REQ-SYN-074 |
| 29 | Connecting translation | The SysML written for them | REQ-STR-044, REQ-STR-045, REQ-STR-046 |
| 30 | Connection problems | The faults that stop the translation | REQ-DGN-031, REQ-DGN-032, REQ-DGN-033, REQ-DGN-034, REQ-DGN-035, REQ-DGN-036, REQ-DGN-037, REQ-DGN-038, REQ-DGN-039, REQ-DGN-040, REQ-DGN-042, REQ-DGN-043, REQ-DGN-044 |
| 31 | Relations | Related values: the forms and their translation | REQ-SYN-076, REQ-SYN-077, REQ-SYN-078, REQ-STR-047 |
| 32 | Relation faults | The faults of formulas that stop the run | REQ-DGN-046, REQ-DGN-047, REQ-DGN-048, REQ-DGN-049, REQ-DGN-050, REQ-DGN-051 |
| 33 | Imports between files | How a model uses definitions of another file, and which results are written. Suggestion: discuss – this is what a programmer types and gets | REQ-IMP-001, REQ-IMP-002, REQ-IMP-003, REQ-IMP-004, REQ-IMP-005, REQ-IMP-006 |
| 34 | Import faults | What stops the run when an import is wrong, and what the author is told. Suggestion: discuss – these are messages the author sees | REQ-IMP-007, REQ-IMP-008, REQ-IMP-009, REQ-IMP-010, REQ-IMP-011, REQ-IMP-012, REQ-IMP-013, REQ-IMP-014, REQ-IMP-015, REQ-IMP-016, REQ-IMP-026 |
| 35 | Names and checks of a set | Which definition a name means when files share names, and how the results are checked together. Suggestion: discuss 017 to 020 and 025 – they decide which models are refused; accept the rest | REQ-IMP-017, REQ-IMP-018, REQ-IMP-019, REQ-IMP-020, REQ-IMP-021, REQ-IMP-022, REQ-IMP-023, REQ-IMP-024, REQ-IMP-025 |
| 36 | Members declared again | What is written for them, and plain values as defaults | REQ-STR-048, REQ-STR-049, REQ-STR-050 |
| 37 | Replacement faults | What cannot replace an inherited member | REQ-DGN-052, REQ-DGN-053, REQ-DGN-054, REQ-DGN-055 |
| 38 | Steps and start values | How a step is written in SysML, which changes it makes in which order, and how start values are written. Suggestion: discuss – this is what the result of a model holds | REQ-EFF-001, REQ-EFF-002, REQ-EFF-003, REQ-EFF-004, REQ-EFF-005, REQ-EFF-006, REQ-EFF-007, REQ-EFF-008 |
| 39 | Preconditions | What a step requires of whoever calls it, how it is written, and what stops the run. Suggestion: discuss 009, 010 and 013 – 010 is not yet tried with the pilot; accept the rest | REQ-EFF-009, REQ-EFF-010, REQ-EFF-011, REQ-EFF-012, REQ-EFF-013, REQ-EFF-014, REQ-EFF-015 |
| 40 | Calls between steps | How a step calls another, in which place and order, and what stops the run. Suggestion: discuss 016, 017 and 018 – 018 is not yet tried with the pilot; accept the rest | REQ-EFF-016, REQ-EFF-017, REQ-EFF-018, REQ-EFF-019, REQ-EFF-020, REQ-EFF-021, REQ-EFF-022 |
| 41 | Fixed choice | How an `Enum` is written with its values, which kinds are accepted, and what stops the run. Suggestion: discuss 023, 024 and 029 – users see the values and the refusals; accept the rest | REQ-EFF-023, REQ-EFF-024, REQ-EFF-025, REQ-EFF-026, REQ-EFF-027, REQ-EFF-028, REQ-EFF-029, REQ-EFF-030, REQ-EFF-031, REQ-EFF-032 |
| 42 | Calculated values | How a getter is written, what it may contain, and what stops the run. Suggestion: discuss 033 and 037 – users see the formula, and an assignment to it is refused; accept the rest | REQ-EFF-033, REQ-EFF-034, REQ-EFF-035, REQ-EFF-036, REQ-EFF-037, REQ-EFF-038 |
| 43 | Allowed forms and errors | Which functions are read, what a step may contain, and what stops the run. Suggestion: discuss 040, 043 and 045 – they are the messages the author sees; accept the rest | REQ-EFF-039, REQ-EFF-040, REQ-EFF-041, REQ-EFF-042, REQ-EFF-043, REQ-EFF-044, REQ-EFF-045, REQ-EFF-046 |

## Requirements

### REQ-SYN-001 – Valid Python source
- Level: top   Subject: SnakeOILSystem
- Group: Language syntax
- Text: The SnakeOILSystem shall accept a model file only if the file is valid Python 3.12 source.
- Rationale: Editors and style checkers must work unchanged (FR-1). Exceptions are allowed only once a preparser is in use (DR-6); none in G-MVP.
- Parent: FR-1, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-002 – No execution of model code
- Level: top   Subject: SnakeOILSystem
- Group: Language syntax
- Text: The SnakeOILSystem shall read a model file without executing any code in it.
- Rationale: Safe for untrusted models and identical results everywhere (DR-5, NFR-2, NFR-7). Example: a model containing `open('/etc/passwd')` at top level is read, not run.
- Parent: HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-002
- Quality: security measure: statements of a model that run during a translation; target: none; context: model files from anybody, for instance a call to `open` at top level
- Status: Approved
- History: Approved confirmed in Emacs on 2026-11-24; A-61 Quality line added 2026-12-21

### REQ-SYN-003 – Type annotation on every feature
- Level: top   Subject: SnakeOILSystem
- Group: Language syntax
- Text: If an attribute, port or constraint parameter in a model has no type annotation, then the SnakeOILSystem shall report a problem naming it.
- Rationale: Owner decision: type hints everywhere (round 02). Lets type checkers verify models (ASM-7). The problem is an error, so no output is written (REQ-DGN-005).
- Parent: FR-1, FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-004 – Constraints as functions
- Level: top   Subject: SnakeOILSystem
- Group: Language syntax
- Text: The SnakeOILSystem shall read the formal part of a requirement from a function that returns a boolean value.
- Rationale: Owner decision OQ-3: functions, lambda for one-liners; strings are not used.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-005 – Lambda as one-liner constraint
- Level: top   Subject: SnakeOILSystem
- Group: Language syntax
- Text: The SnakeOILSystem shall accept a lambda expression wherever a constraint function with a single return expression is accepted.
- Rationale: Owner decision OQ-3; Example: `lambda t: t.speed < 50` equals `def c(t): return t.speed < 50`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-005
- Whole-node: needs the vocabulary and the reader together; decided at integration step 5 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-006 – State machine as class
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall read a state machine from a class derived from StateMachine whose nested classes derived from State are its states.
- Rationale: Owner decision: inheritance and decorators in the style of contextlib (ASM-4).
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-007 – Declarative port form
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall read a port from a declaration of the form `Port[direction, type]`.
- Rationale: ASM-6: the declarative form is for one direction and one type. Example: `power_on: Port[In, bool]`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-008 – Implication
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall read `implies(a, b)` as logical implication of b by a.
- Rationale: ASM-8: `and`, `or`, `not` stay plain Python. The method form `expr(a).implies(b)` is read the same way (round 03).
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-009 – Unit types
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall read a named type derived from int, float, bool or str as a unit type of that base type.
- Rationale: ASM-7: a unit type keeps the unit in the SysML result instead of a bare Real. Base types map as in REQ-STR-003.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-009
- Whole-node: needs the vocabulary and the reader together; decided at integration step 5 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-010 – Signature port form
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall read a port from a decorated function whose parameters are its inputs and whose return type is its output.
- Rationale: ASM-6: the signature form is for several items or both directions. Example: `@port def status(self, setpoint: Celsius) -> Celsius`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-010
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-011 – Always
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall read `always(p)` as the property that p holds in every state.
- Rationale: ASM-8: `always` has no plain SysML expression; its SysML form is REQ-RQT-005.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-SYN-011
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-SYN-012 – Attribute definition class
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall accept a class derived from Attribute as the definition of an attribute type.
- Rationale: Flashlight has `attribute def OnOffCmd;`. Example: `class OnOffCmd(Attribute): ...`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-014, TC-LIB-013
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-SYN-013 – Port definition class
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall accept a class derived from PortDef, with Port[direction, T] members, as the definition of a port.
- Rationale: Flashlight has `port def OnOffCmdPort { out onOffCmd : OnOffCmd; }`. Example: `on_off_cmd: Port[Out, OnOffCmd]` in a PortDef class.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-015, TC-LIB-014
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-SYN-014 – Typed and conjugated ports
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall accept a member annotated with a port definition, or with Conjugate[P] for a port definition P, as a port.
- Rationale: SysML writes the opposite side of a port as `~P`; a type checker rejects `~P` in an annotation, so the marker is `Conjugate[P]` (owner decision 2026-11-19). Example: `light_port: Conjugate[LightPort]`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-016, TC-SRD-017, TC-LIB-015
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-SYN-015 – Nested part usage
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall accept a class derived from Part and nested in a part class as a part usage with its own members.
- Rationale: Flashlight has `part user { ... }` without a part definition (owner decision 2026-11-19). Example: `class User(Part)` inside `class Context(Part)`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-018
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-SYN-016 – Interface between ports
- Level: top   Subject: SnakeOILSystem
- Group: Language forms
- Text: The SnakeOILSystem shall accept an assignment of connect(first, second) in a part class as an interface between two ports of its nested parts.
- Rationale: Flashlight has `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort`. Example: `user_to_flashlight = connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-019, TC-LIB-016
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-STR-001 – SysML package
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: When a model is translated, the SnakeOILSystem shall write one SysML package named after the model module.
- Rationale: Gives the result a namespace the pilot can load.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-002 – Scalar library import
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall write the import of the SysML scalar value library as the first import of every package.
- Rationale: Found in round 03: Integer, Real, Boolean and String fail to resolve without `private import ScalarValues::*;`.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-002
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-23 2026-12-05 (maldun): reworded to 'first import', because the module documentation of A-18 comes before it (was Approved); A-23 Approved by maldun 2026-12-05, executed by agent at their request

### REQ-STR-003 – Scalar type mapping
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall map the types int, float, bool and str to the SysML types Integer, Real, Boolean and String.
- Rationale: Round 03: these four names are accepted by the pilot.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-003
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-004 – Part definitions
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall write each class derived from Part as a SysML part definition of the same name.
- Rationale: Example: `class Heater(Part)` gives `part def Heater`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-005 – Part-typed members
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall write a member typed by a Part class as a SysML part usage.
- Rationale: Round 03: a part-typed member declared as attribute is rejected.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-005
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-006 – Attributes
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall write each member typed by a scalar or unit type as a SysML attribute usage.
- Rationale: Example: `max_safe: attribute[Celsius]` gives `attribute maxSafe : Celsius`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-007 – Names as written
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall write member names and type names exactly as they are in the model.
- Rationale: A-57: no conversion of names; `max_safe` stays `max_safe`, so a SysML text can be turned back into the same model. The comparison with the OMG originals converts the names (REQ-CHK-017).
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-007
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-STR-008 – Declarative ports
- Level: top   Subject: SnakeOILSystem
- Group: Port and unit translation
- Text: The SnakeOILSystem shall write a declarative port as a SysML port definition with one directed feature, plus a port usage typed by it.
- Rationale: Round 03: a port must be typed by a port definition.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-008
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-009 – Signature ports
- Level: top   Subject: SnakeOILSystem
- Group: Port and unit translation
- Text: The SnakeOILSystem shall write a signature port as a SysML port definition with an in feature per parameter and an out feature for the return value.
- Rationale: ASM-6 confirmed by the pilot in round 03.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-009
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-010 – Unit type definitions
- Level: top   Subject: SnakeOILSystem
- Group: Port and unit translation
- Text: The SnakeOILSystem shall write each unit type as a SysML attribute definition that specializes its base type.
- Rationale: Example: `attribute def Celsius :> Real;`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-STR-010
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-STR-011 – Attribute definitions
- Level: top   Subject: SnakeOILSystem
- Group: Structure definitions and nesting
- Text: The SnakeOILSystem shall write each class derived from Attribute as a SysML attribute definition of the same name.
- Rationale: Example: `class Light(Attribute)` gives `attribute def Light;`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-017, TC-TRN-004
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-STR-012 – Port definitions
- Level: top   Subject: SnakeOILSystem
- Group: Structure definitions and nesting
- Text: The SnakeOILSystem shall write each class derived from PortDef as a SysML port definition with one directed feature per member.
- Rationale: Example: `class LightPort(PortDef)` with `light: Port[Out, Light]` gives `port def LightPort { out light : Light; }`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-018, TC-TRN-004
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-STR-013 – Typed and conjugated ports
- Level: top   Subject: SnakeOILSystem
- Group: Structure definitions and nesting
- Text: The SnakeOILSystem shall write a port typed by a port definition as a port usage, with a tilde before the type if it is conjugated.
- Rationale: Example: `port lightPort : LightPort;` and `port lightPort : ~LightPort;`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-019, TC-TRN-004
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-STR-014 – Nested part usages
- Level: top   Subject: SnakeOILSystem
- Group: Structure definitions and nesting
- Text: The SnakeOILSystem shall write each nested part class as a SysML part usage with its members inside it.
- Rationale: Example: `class User(Part)` in `Context` gives `part user { port onOffCmdPort : OnOffCmdPort; }` in `part def Context`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-020, TC-TRN-004
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-STR-015 – Interfaces
- Level: top   Subject: SnakeOILSystem
- Group: Structure definitions and nesting
- Text: The SnakeOILSystem shall write each connect assignment as a SysML interface between its two ports.
- Rationale: Example: `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort;`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-021, TC-TRN-004
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-11-24

### REQ-RQT-001 – Requirement definitions
- Level: top   Subject: SnakeOILSystem
- Group: Requirement translation
- Text: The SnakeOILSystem shall write each class decorated as Requirement as a SysML requirement definition with the given subject.
- Rationale: Example: `@Requirement(id=...) class NeverOverheat` with `subject = Thermostat`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-RQT-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-RQT-002 – Constraint translation
- Level: top   Subject: SnakeOILSystem
- Group: Requirement translation
- Text: The SnakeOILSystem shall write the constraint function of a requirement as a SysML require constraint with the same logical meaning.
- Rationale: Comparisons, `and`, `or`, `not`, `implies` are translated; calls outside the whitelist are reported (REQ-DGN-003).
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-RQT-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-RQT-003 – Prose as documentation
- Level: top   Subject: SnakeOILSystem
- Group: Requirement translation
- Text: The SnakeOILSystem shall write the docstring of a requirement as documentation of the SysML requirement.
- Rationale: Prose is allowed but not verifiable (FR-4).
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-RQT-003
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-RQT-004 – Unverified prose warning
- Level: top   Subject: SnakeOILSystem
- Group: Requirement translation
- Text: When a requirement has prose documentation, the SnakeOILSystem shall warn that the prose is not verified.
- Rationale: Owner decision: prose carries a warning (Concept, 4).
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-RQT-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-RQT-005 – Temporal wrapper
- Level: top   Subject: SnakeOILSystem
- Group: Requirement translation
- Text: Where a constraint uses always, the SnakeOILSystem shall write the wrapped expression and mark the always property in a comment.
- Rationale: SysML has no plain expression for always; checkers read the comment (carried form open until G-CHECK).
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-RQT-005
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-RQT-006 – One constraint for each assert
- Level: top   Subject: SnakeOILSystem
- Group: Demand translation
- Text: The SnakeOILSystem shall write each assert statement of a constraint function as a require constraint of its own.
- Rationale: A checker can then name the demand that fails. Pilot: accepted.
- Parent: FR-4, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQT-007 – Conditional expression in SysML
- Level: top   Subject: SnakeOILSystem
- Group: Demand translation
- Text: The SnakeOILSystem shall write `b if a else c` as the SysML conditional expression `if a ? b else c`.
- Rationale: Pilot: accepted.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQT-008 – Values and versions in SysML
- Level: top   Subject: SnakeOILSystem
- Group: Demand translation
- Text: The SnakeOILSystem shall write a value of a requirement as an attribute with a default value, and a version of a requirement as a specialization that redefines the values given anew.
- Rationale: `attribute longest : Real default = 60.0;`, then `attribute :>> longest = 5.0;`. Pilot: with `=` instead of `default =` the version is refused ("Cannot override a binding feature value").
- Parent: FR-2, NFR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-BEH-001 – State definitions
- Level: top   Subject: SnakeOILSystem
- Group: Behavior translation
- Text: The SnakeOILSystem shall write each StateMachine class as a SysML state definition and each nested State class as a state of it.
- Rationale: Example: `class GameFlow(StateMachine)` gives `state def GameFlow`.
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-BEH-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-BEH-002 – Initial state
- Level: top   Subject: SnakeOILSystem
- Group: Behavior translation
- Text: The SnakeOILSystem shall write the state marked initial as the target of the entry transition of the state definition.
- Rationale: Round 03: `entry; then idle;` accepted.
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-BEH-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-BEH-003 – Entry and exit actions
- Level: top   Subject: SnakeOILSystem
- Group: Behavior translation
- Text: The SnakeOILSystem shall write a method of a state decorated with on_entry or on_exit as the entry action or the exit action of that state.
- Rationale: Owner decisions 2026-11-16: decorators `@on_entry` and `@on_exit` replace `__enter__`/`__exit__`; the SysML result holds the action name only and the Python body as a comment, real action bodies come in a later goal.
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-BEH-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-BEH-004 – Transitions
- Level: top   Subject: SnakeOILSystem
- Group: Behavior translation
- Text: The SnakeOILSystem shall write each function decorated as transition as a SysML transition from its source state to its target state.
- Rationale: Round 03: `transition t first a if cond then b;` accepted.
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-BEH-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-BEH-005 – Guard translation
- Level: top   Subject: SnakeOILSystem
- Group: Behavior translation
- Text: The SnakeOILSystem shall write the trigger and the guard of a transition as one SysML condition, joined with and when both exist.
- Rationale: Owner decision: one condition for now; separating accept-trigger and guard is a later amendment. Guards are functions or lambdas (REQ-SYN-004).
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-BEH-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-BEH-006 – Subject of the state machine
- Level: top   Subject: SnakeOILSystem
- Group: Behavior translation
- Text: The SnakeOILSystem shall declare the subject of a StateMachine class as a reference of the SysML state definition and write every feature path of a guard starting at that reference.
- Rationale: Round 03: undeclared guard variables are rejected. Amendment A-16 (maldun, 2026-11-28): guards read the typed features of the subject (`snakeGame.keyIn == "space"`) instead of invented Boolean attributes; the pilot accepts a `ref` to a part and rejects a state definition nested in the part (spike 2026-11-28, PRT-12).
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-BEH-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; wording changed by A-16, approved by maldun 2026-11-28 (Status not touched)

### REQ-DGN-001 – Message with place and name
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a model is wrong, then the SnakeOILSystem shall report the file, the line and the name of the offending element.
- Rationale: FR-13 outcome: file, line and name of the undefined type.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-001
- Quality: interaction capability measure: errors of the diagnostic test set that name file, line and element; target: every error; context: an author reading the message in the terminal or the editor
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-DGN-002 – Undefined types
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a model uses a type that no import or definition provides, then the SnakeOILSystem shall report the undefined type.
- Rationale: AC-2 of the top-level spec.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-DGN-003 – Unsupported constructs
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a model uses a construct outside the supported subset, then the SnakeOILSystem shall report it as unsupported.
- Rationale: NFR-3: never present a partial result as complete.
- Parent: NFR-3, FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-DGN-004 – Reserved names
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a name in a model equals a name inherited from the SysML libraries, then the SnakeOILSystem shall report a reserved-name problem.
- Rationale: Round 03: `start` clashed with an inherited state member and the pilot only warned. Owner decision: the problem is a warning, output is still written.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-DGN-005 – No output on error
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a model has a problem of kind error, then the SnakeOILSystem shall write no SysML output.
- Rationale: NFR-3 and AC-2: no output that looks valid.
- Parent: NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-005
- Quality: reliability measure: SysML files written for a model that has an error; target: none; context: every model of the diagnostic test set
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-DGN-006 – Integer range
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If an integer in an attribute default, a constraint, a guard or a trigger is outside -2147483647 to 2147483647, then the SnakeOILSystem shall report an error that names the place and the range, and shall read the limits themselves.
- Rationale: M-2 of report 3, M-6 of report 4: the pilot implementation cannot read a larger integer, so a translation with exit 0 would be a file the pilot rejects (NFR-3).
- Parent: NFR-3, FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-DGN-006
- Quality: functional suitability measure: integers outside the range of the pilot that give exit 0; target: none; context: attribute defaults, constraints, guards and triggers
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-61 Quality line added 2026-12-21

### REQ-DGN-007 – Long names in messages
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a message names source text longer than 40 characters, then the SnakeOILSystem shall cut it to 37 characters and end it with `...`, and shall name an integer too long to print "a very long number".
- Rationale: L-7 of report 4: a message that quotes a whole statement is unreadable; a literal of 5000 digits was once reported as `Constant`.
- Parent: NFR-3, FR-13
- Priority: Should
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-DGN-007
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21

### REQ-DGN-041 – Requirement that the overlay cannot write
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If the overlay cannot write a requirement of a model into the plain model, then the SnakeOILSystem shall report an error naming the requirement and its line, and write no file.
- Rationale: NFR-3: a plain model that lacks a requirement looks complete and is not. Today this holds for a requirement function, a method `constraint` and a version of it; the translator writes all three without the overlay. The name is that of the class or function. A requirement of an imported file is not part of the plain model: that file is imported as before. Example: `def positive(c: Clock) -> bool` below `@requirement(id="R1")`.
- Parent: FR-13, FR-24, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-041
- Whole-node: the overlay is no node of its own; decided by its check on the whole system
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-82 (signed by maldun)

### REQ-DGN-045 – One name from two general types
- Level: top   Subject: SnakeOILSystem
- Group: Problems and diagnostics
- Text: If a part class inherits members with the same name from two general types of which neither derives from the other, and does not declare that name itself, then the SnakeOILSystem shall report a warning naming the class, the member and both general types.
- Rationale: Python takes the first one, SysML has no order and keeps both. Example: `class A(K, L)` with `x` in `K` and in `L`.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-045
- Binding: fixed
- Status: Approved
- History: new by A-87, 2026-12-26; Approved confirmed in Emacs on 2026-12-27; feedback FB-05 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify)

### REQ-DGN-008 – Missing return True
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a constraint function with assert statements does not end with `return True` outside every if statement, then the SnakeOILSystem shall report an error naming the requirement and the line of the function.
- Rationale: Decided by maldun: the author writes it, nothing supplies it. The decorator changes nothing about the function.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-23 changed by amendment A-74 (signed by maldun)

### REQ-DGN-009 – Other statement in a constraint function
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a constraint function holds a statement outside the forms of SYN-047 to SYN-049 and a final return, then the SnakeOILSystem shall report an error naming the statement and its line.
- Rationale: Among them: a forgotten `assert`, a loop, a name assigned twice, a `return` inside an `if`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-010 – Constraint that demands nothing
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a constraint function demands nothing, or an assert statement tests a tuple, then the SnakeOILSystem shall report an error naming the line.
- Rationale: `assert (a, b)` is always true in Python. `return True` alone demands nothing.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-011 – Two different subjects
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a requirement class names a subject and the parameter of its constraint, its own or that of its base, has another type, then the SnakeOILSystem shall report an error naming both.
- Rationale: With SYN-044 the line `subject = ...` is no longer needed; if it is there, it has to agree.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-DGN-012 – Unknown value of a requirement
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a constraint uses `self.<name>` and neither the requirement nor a requirement it derives from has that value, then the SnakeOILSystem shall report an error naming the name and the line.
- Rationale: Example: `self.limt`.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-017 – Requirement that can be False by its text
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a constraint of an error-free requirement has the constant False as a possible result, then the SnakeOILSystem shall warn that the requirement fails in this case, naming the requirement and the line.
- Rationale: Wish of maldun after the signature of this draft (decision 3, made general): a hint to check whether it is meant. Examples: `b if a else False`, which means `a and b`; `return False`; `assert False` under an `if`. An ordinary comparison such as `c.limit > 0.0` gives no warning, although it can be false. A warning waits until the error is repaired. Error-free: no error is reported between the first decorator and the last line of the requirement while the file is read. A name clash of two definitions is found later and keeps the warning.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent at maldun's wish, after the draft was signed; maldun confirmed in chat that only a written `False` counts; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-25 changed by amendment A-80 (signed by maldun)

### REQ-DGN-018 – Version without an id
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a class derived from a requirement class has no `requirement` decorator, then the SnakeOILSystem shall report an error naming the class.
- Rationale: Every version has an id of its own; two requirements do not share one. Example: `class Short(Long):` without a decorator.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND, after maldun's decision in chat; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-019 – Version with a constraint of its own
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a class derived from a requirement class defines `constraint`, then the SnakeOILSystem shall report an error naming the class and the line.
- Rationale: Not supported yet: the SysML form of a version only redefines values (RQT-008).
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND, after maldun's decision in chat; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-020 – Function without a mark
- Level: top   Subject: SnakeOILSystem
- Group: Unmarked functions
- Text: If a top-level function that takes no part and no state machine has no `requirement` or `unsafe` decorator, then the SnakeOILSystem shall warn that it is left out, naming the function and its line.
- Rationale: Today such a function is left out in silence (REQ-SRD-027, to be amended). A function that takes a part or a machine stays an error (REQ-SRD-127).
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND, after maldun's decision in chat; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-021 – Assert with a message
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If an assert statement in a constraint function has a message, then the SnakeOILSystem shall report an error naming the line.
- Rationale: Not supported yet (maldun, 2026-12-23): dropping the message would lose text the author wrote, and allowing it later breaks no model. Example: `assert c.limit > 0.0, "limit"`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND, after maldun's decision in chat; Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-022 – Value that is not constant
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a requirement value is neither a literal nor a constant expression that has a result, then the SnakeOILSystem shall report an error naming the value and its line.
- Rationale: The core does not run model code. Examples: `longest * 0.8`, `math.sqrt(2.0)`, `1 / 0`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 added by amendment A-71 (signed by maldun); Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-023 – Value named like the parameter
- Level: top   Subject: SnakeOILSystem
- Group: Value mistakes
- Text: If a requirement value has the name of the constraint parameter of its requirement or of its base, then the SnakeOILSystem shall report an error naming the value and its line.
- Rationale: The condition would be ambiguous. Example: `c = 3.0` in a requirement whose constraint takes `c: Clock`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 added by amendment A-74 (signed by maldun); Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-024 – Value of another type in a version
- Level: top   Subject: SnakeOILSystem
- Group: Value mistakes
- Text: If a version gives a value a type other than the type it has in the base, then the SnakeOILSystem shall report an error naming the value and its line.
- Rationale: Other tools warn about such a model. A whole number over a float is read as a float (RQR-057). Example: `count = 4.5` over `count = 3`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 added by amendment A-74 (signed by maldun); Approved confirmed in Emacs on 2026-12-23

### REQ-DGN-025 – Value given twice
- Level: top   Subject: SnakeOILSystem
- Group: Value mistakes
- Text: If a requirement class gives a value twice, then the SnakeOILSystem shall report an error naming the value and the line of the second one.
- Rationale: Python keeps only the second; two attributes of one name are ambiguous, and other tools only warn. Example: `x = 1.0` and then `x = 2.0`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-24 added by amendment A-75 (signed by maldun)

### REQ-DGN-026 – New value in a version
- Level: top   Subject: SnakeOILSystem
- Group: Value mistakes
- Text: If an error-free version gives a value that no requirement it derives from has, then the SnakeOILSystem shall warn that no constraint uses the value, naming the value and its line.
- Rationale: A version has no constraint of its own (REQ-DGN-019), so such a value is never used; often it is a misspelt name. Example: `longets = 5.0` over `longest`. A warning waits until the error is repaired, as for REQ-DGN-017. Error-free: no error is reported between the first decorator and the last line of the version while the file is read.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-24 added by amendment A-75 (signed by maldun); 2026-12-25 changed by amendment A-81 (signed by maldun)

### REQ-DGN-027 – Version with a further base
- Level: top   Subject: SnakeOILSystem
- Group: Version mistakes
- Text: If a class derived from a requirement class has a further base class, then the SnakeOILSystem shall report an error naming the class and the further base.
- Rationale: The core stays clear: one base, one constraint. Python would use only the constraint of the first base, SysML demands those of all bases. Decided by maldun (2026-12-24): the overlay resolves several bases into a plain model (G-OVERLAY.INHERIT). Example: `class Short(Long, Second)`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-24 added by amendment A-75 (signed by maldun)

### REQ-DGN-028 – Local name that is not used
- Level: top   Subject: SnakeOILSystem
- Group: Demand mistakes
- Text: If a constraint function assigns a local name that nothing reads, then the SnakeOILSystem shall warn that the name is not used and ask whether an assert is missing, naming the name and its line.
- Rationale: The expression is not in the result; often an `assert` was forgotten. Decided by maldun (2026-12-24). Example: `late = c.time > 9.0` and then `assert c.ringing`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-24 added by amendment A-77 (signed by maldun)

### REQ-DGN-029 – Constraint that is too large
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: If a written-out constraint has more parts than the part limit, then the SnakeOILSystem shall report an error naming the requirement, the limit, how to change it and the line of the constraint.
- Rationale: Every use of a local name is written out again (SYN-049), so a few lines can double the result each time and the translator seems to hang. A part is a value, an attribute path or an operator; a chain of `and` or of `or` is one operator, and the condition of an `if` counts for each assert in it. Example: `a1 = a0 + a0`, `a2 = a1 + a1` and so on, up to `a13`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-029
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun)

### REQ-TRN-009 – Part limit
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: The SnakeOILSystem shall take the part limit of a file from the option `--max-parts N` (N from 1 to 2147483647), else from `limits(max_parts=N)` in that file, else 10000.
- Rationale: What is too large depends on the machine and on the checker that reads the result. Near 10000 parts the pilot takes about half a minute for one requirement (measured 2026-12-25). The option decides only what is refused, never what is written.
- Parent: FR-2, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-TRN-019
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun); 2026-12-25 changed by amendment A-80 (signed by maldun)

### REQ-TRN-010 – Recursion limit
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: The SnakeOILSystem shall translate with the recursion limit of the option `--recursion-limit N` (N from 1000 to 2147483647), else of `limits(recursion=N)` in the named file, else of Python.
- Rationale: How deeply Python may nest depends on the machine; its default is 1000. The option decides only what is refused, never what is written. Python takes no larger one than 2147483647.
- Parent: FR-2, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-TRN-020
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun); 2026-12-25 changed by amendment A-80 (signed by maldun)

### REQ-TRN-011 – Recursion limit reached
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: If a translation reaches the recursion limit of Python, then the SnakeOILSystem shall name the file it is reading or writing, the limit and how to change it, and end with exit code 2.
- Rationale: The author learns the cause and the way out. Example: 400 local names that each add 1 to the one before. For an imported file the message also says that `limits(recursion=N)` belongs in the translated file, the only one where it counts.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-TRN-020
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun); 2026-12-25 changed by amendment A-80 (signed by maldun)

### REQ-TRN-012 – Limit of the parser
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: If the parser of Python refuses a model as nested too deeply without a syntax error, then the SnakeOILSystem shall name the file and the parser, and end with exit code 2.
- Rationale: The parser has a limit of its own that no option raises, so the message must not name one. Example: a sum of 200000 terms. More than 200 nested parentheses or 99 levels of indentation are syntax errors with a line in Python 3.12, reported as such with exit code 1.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-TRN-021
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun); 2026-12-25 changed by amendment A-80 (signed by maldun)

### REQ-TRN-013 – Bad limit
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: If an option for a limit is given twice or without an allowed whole number, then the SnakeOILSystem shall print the usage and end with exit code 2.
- Rationale: As for every bad call. A recursion limit below the default of Python only breaks models.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-TRN-022
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun)

### REQ-SYN-064 – Limits in the file
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: The SnakeOILSystem shall accept one top-level call of `snakeoil.limits` with `max_parts`, `recursion` or both in a file, above its first definition, and write nothing for it.
- Rationale: A model that is known to be large carries its limits, so nobody has to remember an option. The call is read, never run. Python can run only one recursion limit, so the one of an imported file does not count. Example: `so.limits(max_parts=20000, recursion=5000)`. A top-level call is a statement at the top level of the file that is nothing but the call. Only it is a setting. A call anywhere else sets nothing and gets no error of `limits`; the message of its place says what happens to it.
- Parent: FR-1, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-SYN-064
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun); 2026-12-25 changed by amendment A-81 (signed by maldun)

### REQ-DGN-030 – Wrong call of limits
- Level: top   Subject: SnakeOILSystem
- Group: Limits of the translator
- Text: If a top-level call of `snakeoil.limits` is a second one, follows a definition, repeats a setting or has anything but allowed whole numbers, then the SnakeOILSystem shall report an error naming `limits` and the line.
- Rationale: A setting that is ignored in silence misleads. Allowed are plain whole numbers, for `max_parts` at least 1 and for `recursion` at least 1000, as for the options. Allowed are also no more than 2147483647. Python refuses a setting twice only when it runs the file, and the call is never run. Calls elsewhere are not searched for: the search through every expression was itself stopped by the recursion limit that the file raises (V-27).
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-DGN-030
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun); 2026-12-25 changed by amendment A-80 (signed by maldun); 2026-12-25 changed by amendment A-81 (signed by maldun)

### REQ-REP-001 – Identical output
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: When the same model is translated twice, the SnakeOILSystem shall write byte-identical output.
- Rationale: NFR-2, also across machines and Python patch versions: no timestamps, paths, host names or hash-order dependence in the output; line endings are always LF.
- Parent: NFR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REP-001
- Quality: reliability measure: pairs of translations of one model whose output differs by one byte; target: none; context: two runs, two machines, different Python patch versions
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-REP-002 – Offline operation
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall translate a model without network access.
- Rationale: NFR-7; installation may need the network, translation never.
- Parent: NFR-7
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REP-002
- Quality: security measure: network accesses during a translation; target: none; the translation works with the network off; context: the translator on a developer machine (NFR-7)
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-REP-003 – One command per check
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall provide one command each for the tests, the style check and the type check.
- Rationale: HR-004; one command per check, in the container and in a venv.
- Parent: HR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REP-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-REP-004 – Container recipe
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall provide a container recipe that installs Python 3.12, a Java 21 JDK and the pinned tools.
- Rationale: HR-004, DR-4.
- Parent: HR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REP-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-REP-005 – Licence of the files
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall carry the licence MPL-2.0: the file `LICENSE` holds its text, `pyproject.toml` and the README name it, and every Python, example, tool and Java file of `src/`, `examples/` and `tools/` names it in its first lines with the identifier `SPDX-License-Identifier: MPL-2.0`.
- Rationale: HR-003, DEP-9; the licence was changed from LGPL-3.0-or-later to MPL-2.0 on 2026-12-15 (`relicense-mpl2.md`), and nothing checked that every file followed.
- Parent: HR-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REP-005
- Whole-node: the licence belongs to the repository and its files in `src/`, `examples/` and `tools/`, which no one node owns; checked on the whole tree (decomp_check, 2026-12-20)
- Status: Approved
- History: A-45 proposed 2026-12-20; Approved confirmed in Emacs on 2026-12-20

### REQ-REP-006 – Bill of materials
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall carry the file `sbom.cdx.json`, a CycloneDX bill of materials written by `tools/make_sbom.py`, that lists each package of the lock file with its version and hashes, the two downloads of the OMG release with their hashes and the base image of the container recipe.
- Rationale: HR-004; release_check S5 (report 4, M-7). A bill that is written by hand is stale after the next change of the lock file.
- Parent: HR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: the bill covers files of the repository (lock file, pin file, container recipe) that no one node owns; checked on the whole tree (A-52)
- Verified by: TC-REP-006
- Quality: security measure: packages, downloads and images missing from sbom.cdx.json; target: none; context: every commit (`make_sbom.py --check`)
- Status: Approved
- History: A-52 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-56 Quality line added 2026-12-21

### REQ-REP-007 – Code standard gates
- Level: top   Subject: SnakeOILSystem
- Group: Reproducibility and environment
- Text: The SnakeOILSystem shall check its code in the stage ladder with a formatter check, ruff with the complexity limit 8 and the security rules, mypy, pyright, ty, the constants check and `complexipy` with the limit 8, over `src` and `tools`, and shall leave no `type: ignore` in them.
- Rationale: NFR-6 and A-54: the code follows the standard of its language and the tools enforce it; a failed check is fixed in the code, not by loosening the configuration.
- Parent: NFR-6
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: the ladder and the configuration are files of the repository root that no one node owns; checked on the whole tree (A-56)
- Verified by: TC-REP-007
- Quality: maintainability measure: gates of the code standard in the stage ladder that fail it on a finding; target: all seven gates (format, lint, types, pyright, ty, constants, complexity), limit 8, no `type: ignore`; context: src and tools, every run of the ladder
- Status: Approved
- History: A-56 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21

### REQ-REF-001 – Run the pilot
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: When a SysML file is checked, the SnakeOILSystem shall run the OMG pilot implementation on the file and report accepted or rejected with the pilot's messages.
- Rationale: HR-002; round 03 shows the pilot runs headless in a container.
- Parent: HR-002, FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-REF-001
- Quality: compatibility measure: translated models that the pilot implementation accepts; target: all models of the nine OMG ports; context: the pilot release pinned in tools/pins.toml, run in the container
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-REF-002 – Fetch the examples
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall provide a script that downloads the OMG example models into an untracked folder.
- Rationale: Owner decision: EPL-2.0 examples are never committed (OQ-1).
- Parent: FR-10, HR-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-REF-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-REF-003 – Example corpus run
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: When the example corpus is checked, the SnakeOILSystem shall report accepted or rejected per example file.
- Rationale: FR-10 outcome: the accepted share per example is reported.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-REF-003
- Quality: functional suitability measure: example files of the corpus that get a verdict, accepted or rejected; target: every file of the corpus; context: the OMG examples archive pinned in tools/pins.toml
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-REF-004 – Flashlight acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the Flashlight example written in the language, SysML accepted by the pilot implementation.
- Rationale: OC-1 of G-MVP: Flashlight plus six further OMG examples (training lessons 01 to 05, RequirementDerivationExample); the corpus run is REQ-REF-003. The language versions of OMG examples are ports of EPL-2.0 models and stay in the untracked example folder, never in the repository (owner decision 2026-11-16).
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Frozen: G-MVP
- Verified by: TC-REF-004
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-REF-005 – Thermostat output acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the thermostat example model, SysML accepted by the pilot implementation.
- Rationale: OC-1: the shipped original example (route B).
- Parent: FR-2, NFR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: SMOKE-TRN-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-23 proposed 2026-12-05: Verified by points at the existing check SMOKE-TRN-001 (TC-REF-005 never existed)

### REQ-REF-006 – Snake output acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the Snake example model, SysML accepted by the pilot implementation.
- Rationale: OC-4: the Snake model.
- Parent: FR-5, FR-11
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Verified by: TC-REF-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-TRN-001 – Output location
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: When a model file is translated, the SnakeOILSystem shall write the SysML text to the output path given, or to standard output if none is given.
- Rationale: FR-2.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-TRN-001
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-TRN-002 – Exit codes
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: The SnakeOILSystem shall end a translation with exit code 0 if the model has no error, 1 if it has an error and 2 if the translator itself failed to run.
- Rationale: Same codes as the reference check (REQ-CHK-004); scripts tell a bad model from a broken setup.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-TRN-002
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Quality: interaction capability measure: runs whose exit code (0, 1, 2) matches the outcome; target: every run of the test set; context: scripts and coding agents that read the exit code
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24; A-56 Quality line added 2026-12-21

### REQ-TRN-003 – Missing model file
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: If the model file does not exist, then the SnakeOILSystem shall report its path and end with exit code 2.
- Rationale: Unhappy path.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-TRN-003
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: Approved in batch in Emacs on 2026-11-24

### REQ-TRN-004 – Output encoding
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: The SnakeOILSystem shall write the SysML text as UTF-8, to a file and to standard output, whatever the locale, and shall name the package after the file name in the same way in every locale.
- Rationale: M-6 of report 4 (H-1 of report 3): the output was written in the encoding of the locale, and `grün.pyoil` gave another package name in a Latin-1 locale. A model must give the same text on every machine (NFR-2).
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-TRN-014
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21

### REQ-TRN-005 – Output written into
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: When the output path names an existing file or a device, the SnakeOILSystem shall write into it and shall not replace it, so that its owner, mode and links stay.
- Rationale: M-6 of report 4: a new file in place of the old one loses the owner, the mode and the access lists, turns a link into a file and breaks `-o /dev/stdout` in a log.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-TRN-015
- Quality: security measure: output files that lose owner, mode or link when they are written; target: none; context: an existing output file, a link, a device
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-61 Quality line added 2026-12-21

### REQ-TRN-006 – Failed write
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: If writing the output fails, then the SnakeOILSystem shall put the old content back, shall leave no new file, shall say so if the old content cannot be put back, and shall end with exit code 2.
- Rationale: M-6 of report 4: a full disk or a text that cannot be encoded must not destroy the last good output; exit code 2 as in REQ-TRN-002.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-TRN-016
- Quality: reliability measure: failed writes that leave the old output lost or damaged without a message; target: none; context: a full disk, a read-only file, a text that cannot be encoded
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-61 Quality line added 2026-12-21

### REQ-TRN-007 – Output is not the model
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: If the output path is the model file, then the SnakeOILSystem shall write nothing, name the file in a message and end with exit code 2.
- Rationale: M-6 of report 4: `translate m.pyoil -o m.pyoil` would replace the model by its translation. A link to the model is the model.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-TRN-017
- Quality: security measure: translations that overwrite their own model; target: none; context: the output path is the model or a link to it
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21; A-61 Quality line added 2026-12-21

### REQ-TRN-008 – Model file encoding
- Level: top   Subject: SnakeOILSystem
- Group: Translation command
- Text: The SnakeOILSystem shall read the model file as UTF-8 with or without a byte order mark and, if it is not valid UTF-8, shall say so and end with exit code 2.
- Rationale: M-6 of report 4: editors on some systems write the mark; a model with a byte that is no UTF-8 is a failure of the call, not an error of the model, and not a stack trace.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Verified by: TC-TRN-018
- Status: Approved
- History: A-59 proposed 2026-12-21; Approved confirmed in Emacs on 2026-12-21

### REQ-SYN-017 – Action definition class
- Level: top   Subject: SnakeOILSystem
- Group: Action forms
- Text: The SnakeOILSystem shall accept a class derived from Action as an action definition whose members are parameters, nested action classes and flows.
- Rationale: Flashlight has `action illuminateRegion { ... }`. Example: `class IlluminateRegion(Action)`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-030, TC-LIB-018
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-018 – Action usage statement
- Level: top   Subject: SnakeOILSystem
- Group: Action forms
- Text: The SnakeOILSystem shall accept an assignment of the form name = Class() at module level, with Class an action class of the model, as an action usage typed by that class.
- Rationale: A perform path needs an action usage; the pilot rejects it through a definition (spike of 2026-11-25, owner decision: class plus instance, D-7). Example: `illuminate_region = IlluminateRegion()`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-033
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-019 – Action parameters
- Level: top   Subject: SnakeOILSystem
- Group: Action forms
- Text: The SnakeOILSystem shall accept a member of an action class annotated Param[In, T] or Param[Out, T], or annotated In or Out alone, as an in or out parameter.
- Rationale: Flashlight has typed (`out light: Light;`) and untyped (`in onOffCmd;`) parameters; the owner asked to write no type for the untyped one (2026-11-25). Example: `light: Param[Out, Light]` and `on_off_cmd: In`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-031, TC-LIB-019
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-020 – Succession flow
- Level: top   Subject: SnakeOILSystem
- Group: Action forms
- Text: The SnakeOILSystem shall accept an assignment of flow(first, second) in an action class as a succession flow between two parameters of its nested actions.
- Rationale: Flashlight has `succession flow onOffCmdFlow from sendOnOffCmd.onOffCmd to produceDirectedLight.onOffCmd;`. Example: `on_off_cmd_flow = flow(SendOnOffCmd.on_off_cmd, ProduceDirectedLight.on_off_cmd)`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-032, TC-LIB-020
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-021 – Perform statement
- Level: top   Subject: SnakeOILSystem
- Group: Action forms
- Text: The SnakeOILSystem shall accept a statement perform(action, name=value, ...) in a part class as a perform of a nested action of an action usage, with optional bindings of its parameters.
- Rationale: Flashlight has `perform illuminateRegion.sendOnOffCmd { out onOffCmd = onOffCmdPort.onOffCmd; }`. Example: `perform(illuminate_region.SendOnOffCmd, on_off_cmd=on_off_cmd_port.on_off_cmd)` as a statement. Only a port feature of the part is allowed as a value (owner decision 2026-11-25).
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-034, TC-LIB-020
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-022 – Perform in an interface
- Level: top   Subject: SnakeOILSystem
- Group: Action forms
- Text: The SnakeOILSystem shall accept the keyword perform= in connect(first, second, perform=flow) as a perform of a succession flow of an action usage inside the interface.
- Rationale: Flashlight has `interface userToFlashlight connect ... { perform illuminateRegion.onOffCmdFlow; }`. Example: `connect(User.p, Flashlight.q, perform=illuminate_region.on_off_cmd_flow)`.
- Parent: FR-3, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-035, TC-LIB-020
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-STR-016 – Action definitions
- Level: top   Subject: SnakeOILSystem
- Group: Action translation
- Text: The SnakeOILSystem shall write each action class as a SysML action definition with its nested actions, parameters and succession flows inside.
- Rationale: Example: `action def IlluminateRegion { action sendOnOffCmd { out onOffCmd : OnOffCmd; } ... }`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-024, TC-TRN-005
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-STR-017 – Action usages
- Level: top   Subject: SnakeOILSystem
- Group: Action translation
- Text: The SnakeOILSystem shall write each action usage statement as a SysML action usage typed by its action definition.
- Rationale: Example: `action illuminateRegion : IlluminateRegion;`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-027, TC-TRN-005
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-STR-018 – Succession flows
- Level: top   Subject: SnakeOILSystem
- Group: Action translation
- Text: The SnakeOILSystem shall write each flow assignment as a SysML succession flow between its two parameters.
- Rationale: Example: `succession flow lightFlow from produceDirectedLight.light to reflectLight.light;`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-026, TC-TRN-005
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-STR-019 – Performs with bindings
- Level: top   Subject: SnakeOILSystem
- Group: Action translation
- Text: The SnakeOILSystem shall write each perform statement as a SysML perform of the action path, with one binding per keyword argument.
- Rationale: Example: `perform illuminateRegion.sendOnOffCmd { out onOffCmd = onOffCmdPort.onOffCmd; }`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-028, TC-TRN-005
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-STR-020 – Performs in interfaces
- Level: top   Subject: SnakeOILSystem
- Group: Action translation
- Text: The SnakeOILSystem shall write the perform keyword of a connect assignment as a perform inside the body of the SysML interface.
- Rationale: Example: `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort { perform illuminateRegion.onOffCmdFlow; }`.
- Parent: FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-029, TC-TRN-005
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-023 – Attribute definition members
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept annotated members of the form name: attribute[T] in a class derived from Attribute as the attributes of an attribute definition.
- Rationale: OMG training 02 has `attribute def VehicleStatus { attribute gearSetting : Integer; }`. Example: `class VehicleStatus(Attribute): gear_setting: attribute[int]`; a part member `status: attribute[VehicleStatus]` is typed by it.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-059, TC-SRD-060
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-024 – Reference part form
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept an annotated member of the form name: Ref[P], with P a part class of the model, as a reference part.
- Rationale: Training 02: `ref part driver : Person;`. Example: `driver: Ref[Person]`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-061
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-025 – Abstract part form
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept the decorator abstract on a part class as an abstract part definition.
- Rationale: Training 03: `abstract part def Vehicle {`. Example: `@abstract class Vehicle(Part): ...`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-062
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-026 – Specialization form
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept a part class whose bases are part classes of the model as a part definition that specializes them.
- Rationale: Training 03: `part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {`. Until slice 6 such a class was an error. Example: `class PoweredVehicle(Vehicle)`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-063, TC-SRD-064
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-027 – Multiplicity form
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept the annotation Many[P], Many[P, Literal[n]] or Many[P, Literal[lo], Literal[hi]] as a part usage with the multiplicity [*], [n] or [lo..hi].
- Rationale: Training 04 and 05: `[*]`, `[4]`, `[4..6]`. `Many[P, 4]` fails strict mypy, so the bounds are `Literal` types (spike 2026-11-28, decision of maldun).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-065, TC-SRD-066
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-028 – Subsetting form
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept the value subsets("name") of a part member as a subsetting of the member of the same part class with that name.
- Rationale: Training 04: `part eng : Engine subsets parts;`. The name is a string, because the member is no name in the class body (ruff F821, spike 2026-11-28). Example: `eng: Engine = subsets("parts")`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-067, TC-SRD-068
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-029 – Redefinition form
- Level: top   Subject: SnakeOILSystem
- Group: Structure forms (corpus)
- Text: The SnakeOILSystem shall accept the value redefines(Class.member) of a part member as a redefinition of that member of a general type.
- Rationale: Training 05: `part smallEng : SmallEngine redefines eng;`. Example: `small_eng: SmallEngine = redefines(Vehicle.eng)`. The anonymous `part redefines cyl[4]` of the OMG file is written with a name (deviation of OC-1, decision of maldun 2026-11-28).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-069, TC-SRD-070
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-021 – Attribute definition members translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write the attribute members of an attribute class as attribute usages inside the SysML attribute definition.
- Rationale: Example: `attribute def VehicleStatus { attribute gearSetting : Integer; }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-041
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-022 – Reference part translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write a Ref member as a SysML reference part usage.
- Rationale: Example: `ref part driver : Person;`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-042
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-023 – Abstract part translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write an abstract part class as an abstract part definition.
- Rationale: Example: `abstract part def Vehicle {`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-043
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-024 – Specialization translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write the part bases of a part class as the general types of the SysML part definition.
- Rationale: Example: `part def PoweredVehicle :> Vehicle { ... }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-044
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-025 – Multiplicity translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write the multiplicity of a part member in square brackets after its type.
- Rationale: Example: `part wheels : Wheel[4] subsets parts;`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-045
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-026 – Subsetting translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write a subsets value as the keyword subsets with the name of the subsetted member.
- Rationale: Example: `part eng : Engine subsets parts;`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-046
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-027 – Redefinition translation
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation (corpus)
- Text: The SnakeOILSystem shall write a redefines value as the keyword redefines with the name of the redefined member.
- Rationale: Example: `part smallEng : SmallEngine redefines eng;`; a member with the same name as the redefined one is written `part cyl : Cylinder[4] redefines cyl;` (PRT-17).
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-047
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-REF-007 – Structure examples acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the language versions of OMG training lessons 02 to 05, SysML accepted by the pilot implementation.
- Rationale: OC-1 of G-MVP.CORPUS for slice 7. The prototype tests PRT-13 to PRT-17 show the target forms.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-REF-007
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-030 – Library import
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept `from snakeoil.lib.<module> import <name>` as the import of that library member.
- Rationale: Training 01: `public import ISQ::TorqueValue;`. Example: `from snakeoil.lib.isq import TorqueValue` is `private import ISQ::TorqueValue;`. The modules isq and scalar_values stand for ISQ and ScalarValues (decision of maldun 2026-11-28).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-071, TC-SRD-072
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-031 – Library module alias and qualified name
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept the module name from `import snakeoil.lib.<module> as <alias>` or `from snakeoil.lib import <module>` and the qualified name `<alias>.<name>` as the SysML qualified name of a library member.
- Rationale: Example: `from snakeoil.lib import isq` and `isq.TorqueValue` give `ISQ::TorqueValue` as the type of an attribute or the target of an alias. The from form is the one ruff asks for when the alias has the module's own name (T-39).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-073, TC-SRD-074
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-032 – Public import
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept the statement `public_import(<name>)` after a library import as the public form of that import.
- Rationale: Imports are private by default; training 01 has `public import ISQ::TorqueValue;`. Example: `public_import(TorqueValue)`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-075, TC-SRD-077
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-033 – Visibility of a definition
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept the decorators `@private` and `@public` on a part, attribute or port definition class as its visibility.
- Rationale: Training 01: `private part def Automobile;`. Example: `@private class Automobile(Part)`. A class without a mark has no visibility keyword.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-076, TC-SRD-077
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-034 – Alias form
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept a module-level assignment of a definition name or library name to a new name as an alias.
- Rationale: Training 01: `alias Car for Automobile;` and `alias Torque for ISQ::TorqueValue;`. Example: `Car = Automobile`, `Torque = isq.TorqueValue`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-078, TC-SRD-079
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-035 – Documentation by docstring
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall read the docstring of the module and of a part, attribute or port definition class as the documentation of the package or definition.
- Rationale: Training 01: `doc /* ... */` of a package and of a part def. Decision of maldun 2026-11-29: docstrings are documentation; the expected texts of earlier slices change (amendment, see the log).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-080, TC-SRD-081
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-036 – Comment forms
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept the statements `comment("text")`, `<name> = comment("text")` and `comment("text", about=<name>)` as comments of the package.
- Rationale: Training 01: `comment Comment1 /* ... */` and `comment about Automobile /* ... */`. A `#` note is not part of the model.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-082, TC-SRD-083, TC-SRD-085
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-037 – Documentation and comment of an alias
- Level: top   Subject: SnakeOILSystem
- Group: Package forms (corpus)
- Text: The SnakeOILSystem shall accept the statement `doc("text", about=<alias>)` as the documentation of that alias.
- Rationale: Training 01 (Documentation Example, Comment Example): an alias with a body holding `doc` or a comment. Example: `doc("Documentation of the alias.", about=Car)`.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-084, TC-SRD-085
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-028 – Imports translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write a library import of the model as an import of the SysML package with its visibility.
- Rationale: Example: `private import ISQ::TorqueValue;`, and `public import ISQ::TorqueValue;` after `public_import`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-048, TC-SWR-049, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-029 – Visibility translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write the visibility of a marked definition as a keyword before the definition.
- Rationale: Example: `private part def Automobile { }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-050, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-030 – Alias translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write an alias of the model as a SysML alias.
- Rationale: Example: `alias Car for Automobile;`, `alias Torque for ISQ::TorqueValue;`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-051, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-031 – Documentation translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write the documentation of a package or definition as a doc block inside it.
- Rationale: The block has the form of the prose of a requirement (REQ-RQT-003). Example: `doc /* Documentation of the package. */`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-053, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-032 – Comment translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write a comment of the model as a SysML comment, named or about an element.
- Rationale: Example: `comment Comment1 /* A named comment. */`, `comment about Automobile /* ... */`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-054, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-033 – Alias body translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write the documentation and comments of an alias as the body of that alias.
- Rationale: Example: `alias Car for Automobile { doc /* ... */ }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-052, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-STR-034 – Qualified library type translation
- Level: top   Subject: SnakeOILSystem
- Group: Package translation (corpus)
- Text: The SnakeOILSystem shall write the type of an attribute that is a library member as the qualified SysML name.
- Rationale: Example: `attribute torque : ISQ::TorqueValue;`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-055, TC-TRN-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-REF-008 – Package examples acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the language versions of OMG training lesson 01, SysML accepted by the pilot implementation.
- Rationale: OC-1 of G-MVP.CORPUS for slice 8. The spike of 2026-11-29 shows the target forms accepted.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-REF-008
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-038 – Requirement definition without constraint
- Level: top   Subject: SnakeOILSystem
- Group: Derivation forms (corpus)
- Text: The SnakeOILSystem shall accept a class derived from Requirement, without a requirement mark and a constraint, as a requirement definition.
- Rationale: Training example: `requirement def Req1;`. Example: `class Req1(Requirement): ...`. Constraints stay with the `@requirement` classes (limit of slice 9).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-100, TC-SRD-101
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-039 – Derivation definition
- Level: top   Subject: SnakeOILSystem
- Group: Derivation forms (corpus)
- Text: The SnakeOILSystem shall accept a class derived from Derivation, whose members are annotated Original or Derived with a requirement definition, as a derivation definition.
- Rationale: Example: `class Req1_Derivation(Derivation)` with `r1: Original[Req1]` and `r1_1: Derived[Req1_1]` is `#derivation connection def` with its ends.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-102, TC-SRD-103
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-040 – Part usage with nested usages
- Level: top   Subject: SnakeOILSystem
- Group: Derivation forms (corpus)
- Text: The SnakeOILSystem shall accept a module-level assignment of a call of a part class, whose keyword arguments are calls of part classes, as a part usage with nested part usages.
- Rationale: Example: `system = System(sub1=Subsystem1(), sub2=Subsystem2())`. The call is never run (DR-5).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-104, TC-SRD-105
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-041 – Usage context with part members, reference and satisfy
- Level: top   Subject: SnakeOILSystem
- Group: Derivation forms (corpus)
- Text: The SnakeOILSystem shall accept a class marked usage and derived from Part as a part usage without a type, whose members are those of a part class, references, satisfy declarations and derivation calls.
- Rationale: Example: `@usage class Context(Part)` with nested parts and connections is the OMG `part context { ... }`; `system = ref(system)` and `req1_1 = satisfy(Req1_1, by="system.sub1")` are members of `part satisfactionContext`. Slice 9 allowed the derivation forms only, so other members were dropped (deviation D-1, A-29).
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-111, TC-SRD-131, TC-SRD-132
- Status: Approved
- History: slice 9 draft, 2026-12-01; A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-042 – Derivation usage
- Level: top   Subject: SnakeOILSystem
- Group: Derivation forms (corpus)
- Text: The SnakeOILSystem shall accept a call of a derivation class in a usage context as a derivation connection whose keywords name the ends and whose values name satisfy declarations.
- Rationale: Example: `Req1_Derivation(r1=req1, r1_1=req1_1, r1_2=req1_1)` bare is the anonymous connection, `d = Req1_Derivation(...)` names it.
- Parent: FR-10, HR-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SRD-109, TC-SRD-110
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-SYN-043 – Requirement as a function
- Level: top   Subject: SnakeOILSystem
- Group: Demand forms
- Text: The SnakeOILSystem shall read a top-level function decorated with `requirement(id=...)` as a requirement whose subject is the type of its only parameter.
- Rationale: Short form for simple requirements (gap 14). Example: `@requirement(id="R1") def positive(c: Clock) -> bool: return c.limit > 0.0`. The name of the function is the name of the requirement, its docstring is the prose.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-044 – Constraint method with self
- Level: top   Subject: SnakeOILSystem
- Group: Demand forms
- Text: The SnakeOILSystem shall read `def constraint(self, u: T) -> bool` of a requirement class as its constraint, where u is the subject of type T and self is the requirement.
- Rationale: Form for larger requirements (gap 15). The base class stays free for SYN-046, and it is always visible whose value is meant.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-045 – Values of a requirement
- Level: top   Subject: SnakeOILSystem
- Group: Demand forms
- Text: The SnakeOILSystem shall read an assignment in a requirement class, other than subject and constraint, as a value of the requirement that its constraint reaches as `self.<name>`.
- Rationale: Example: `longest = 60.0`, used as `u.elapsed <= self.longest`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-046 – Version of a requirement
- Level: top   Subject: SnakeOILSystem
- Group: Demand forms
- Text: The SnakeOILSystem shall read a requirement class derived from another requirement class as a specialization that keeps the constraint and every value not given anew.
- Rationale: Example: `class Short(Long): longest = 5.0`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-047 – Assert as a demand
- Level: top   Subject: SnakeOILSystem
- Group: Demand statements
- Text: The SnakeOILSystem shall read each assert statement in a constraint function as a condition that holds whenever the conditions of the if statements around it hold.
- Rationale: `if a: assert b` means `implies(a, b)`; under `else` the condition of the `if` counts as false (gap 18). Decided by maldun as the readable form.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-048 – Conditional expression
- Level: top   Subject: SnakeOILSystem
- Group: Demand statements
- Text: The SnakeOILSystem shall read `b if a else c` in a constraint as: b where a holds, and c otherwise within requirements.
- Rationale: `b if a else True` is the one-line form of `implies(a, b)`.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-049 – Named values in a constraint function
- Level: top   Subject: SnakeOILSystem
- Group: Demand statements
- Text: The SnakeOILSystem shall accept assignments to new local names before the first other statement of a constraint function and read each name as the assigned expression.
- Rationale: Example: `is_closed: Status = Status.CLOSED`, as maldun wrote in REQ-AC-002. Assigning a name twice is refused (DGN-009).
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-050 – Always is understood
- Level: top   Subject: SnakeOILSystem
- Group: Demand statements
- Text: The SnakeOILSystem shall read a constraint without `always` as a condition that holds at every moment.
- Rationale: Decided by maldun. `always(p)` stays allowed and means the same (REQ-SYN-011, REQ-LIB-011). The result does not change: the comment of REQ-RQT-005 is still written only where the model says `always`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`; 2026-12-23 moved here from `draft-rule-forms.md` in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-075 – Inherited members in constraints and guards
- Level: top   Subject: SnakeOILSystem
- Group: Demand statements
- Text: The SnakeOILSystem shall accept in a constraint or a guard a member that a part inherits from a general type.
- Rationale: A common base class with values is ordinary Python. Example: `assert a.mass < 1.0` with `mass` declared in the general class of `A`.
- Parent: FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SYN-075
- Binding: fixed
- Status: Approved
- History: new by A-87, 2026-12-26; Approved confirmed in Emacs on 2026-12-27; feedback FB-06 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify)

### REQ-SYN-061 – Name and prose of a requirement function
- Level: top   Subject: SnakeOILSystem
- Group: Demand forms
- Text: The SnakeOILSystem shall read the name of a requirement function as the name of the requirement and its docstring as the prose.
- Rationale: Same as for a requirement class (RQR-001, RQR-003). Example: `def positive(c: Clock)` with id R1 gives id R1, name positive.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND, after maldun's decision in chat; Approved confirmed in Emacs on 2026-12-23

### REQ-SYN-062 – Unsafe mark
- Level: top   Subject: SnakeOILSystem
- Group: Unmarked functions
- Text: The SnakeOILSystem shall leave a top-level function decorated with `unsafe` out of the result and warn that unsafe code remains, naming the function and its line.
- Rationale: The mark says that the author knows the function is not checked; it does not hide it. It differs from the warning for a function without a mark (DGN-020). The warning ends with a promise (G-BEHAVIOR.UNSAFE) or a proof (G-CHECK). Example: `@unsafe def half(x: float) -> float:`.
- Parent: FR-21, FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND, after maldun's decision in chat; Approved confirmed in Emacs on 2026-12-23; 2026-12-23 changed by amendment A-72 (signed by maldun)

### REQ-SYN-063 – Constant expression as a value
- Level: top   Subject: SnakeOILSystem
- Group: Demand forms
- Text: The SnakeOILSystem shall read a requirement value written as a constant expression as the result of that expression.
- Rationale: A constant expression: literals combined with arithmetic, comparisons and logic, no names, no calls. Arithmetic and the leading minus take numbers, not `True` or `False`; `and`, `or` and `not` take only `True` and `False`; otherwise the expression has no result (REQ-DGN-022). Example: `24 * 60 * 60`; `-True`, `1 or 2` and `not 5` have no result. The operators are `+ - * /`, a leading minus, comparisons, `and`, `or` and `not`. Others, such as `2 ** 10`, `7 // 2` and `+5`, are no constant expression (REQ-DGN-022).
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Binding: fixed
- Status: Approved
- History: 2026-12-23 added by amendment A-71 (signed by maldun); Approved confirmed in Emacs on 2026-12-23; 2026-12-23 changed by amendment A-74 (signed by maldun); 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-STR-035 – Requirement definition translation
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write a requirement definition without constraint as a SysML requirement definition.
- Rationale: Example: `requirement def Req1;`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-061, TC-TRN-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-STR-036 – Derivation definition translation
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write a derivation definition as a SysML derivation connection definition with its ends.
- Rationale: Example: `#derivation connection def Req1_Derivation { end #original r1 : Req1; end #derive r1_1 : Req1_1; }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-062, TC-TRN-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-STR-037 – Part usage translation
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write a module-level part usage with its nested part usages as a SysML part usage.
- Rationale: Example: `part system : System { part sub1 : Subsystem1; part sub2 : Subsystem2; }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-063, TC-TRN-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-STR-038 – Usage context translation
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write a usage context with its references and satisfy declarations as a SysML part usage.
- Rationale: Example: `part satisfactionContext { ref :>> system; satisfy requirement req1_1 : Req1_1 by system.sub1; }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-064, TC-SWR-065, TC-TRN-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-STR-039 – Derivation usage translation
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write a derivation usage as a SysML derivation connection usage with its ends bound to the satisfy declarations.
- Rationale: Example: `#derivation connection : Req1_Derivation { end r1 ::> req1; end r1_1 ::> req1_1; }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-066, TC-TRN-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-STR-040 – Derivation library import
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write `private import RequirementDerivation::*;` in a package that has a derivation definition or usage.
- Rationale: The metadata `#derivation`, `#original` and `#derive` come from that library package; the model needs no import statement for it.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-067, TC-TRN-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-REF-009 – Derivation example acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the language version of the OMG RequirementDerivationExample, SysML accepted by the pilot implementation.
- Rationale: OC-1 of G-MVP.CORPUS for slice 9. The spike of 2026-12-01 shows the target accepted.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-REF-009
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-REF-010 – Training example acceptance
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall produce, from the language versions of the OMG training examples of lessons 01 to 05 and of the RequirementDerivationExample, SysML accepted by the pilot implementation that declares the elements of each example under their names.
- Rationale: OC-1 of G-MVP and G-MVP.CORPUS (verification of G-MVP, F-2: not shown for these examples). Differences are only the deviations of docs/deviations.md. Seven files of lessons 01 to 05 and the derivation example; the ports stay in the untracked example folder (EPL-2.0).
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-010
- Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: A-22 proposed 2026-12-05; Approved confirmed in Emacs on 2026-12-05

### REQ-STR-041 – Members of a usage context
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: The SnakeOILSystem shall write each part class member of a class marked usage as it writes that member of a part definition, inside the part usage.
- Rationale: Example: `class User(Part)` inside `@usage class Context(Part)` is `part user { ... }` inside `part context { ... }`.
- Parent: FR-10
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-069, TC-TRN-012
- Status: Approved
- History: A-29 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-STR-042 – Order of the model file
- Level: top   Subject: SnakeOILSystem
- Group: Structure translation
- Text: The SnakeOILSystem shall write the elements of a package in the order of their statements in the model file, after the documentation and the imports.
- Rationale: Original and translation can be compared side by side. Grouping by kind gave no gain in performance (maldun, 2026-12-15).
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-TRN-013
- Status: Approved
- History: A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-STR-043 – No hidden names
- Level: top   Subject: SnakeOILSystem
- Group: Derivation translation (corpus)
- Text: If a name in a body, or a name the library gives that body, would hide an element that a statement there refers to, then the SnakeOILSystem shall report an error naming it.
- Rationale: In SysML a name is looked up in the body first. Example: `lamp: Lamp` beside `satisfy(Stop, by="lamp")` was written without a message and meant the member (verification of A-29, H-1).
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085, TC-SWR-086, TC-SWR-087, TC-SWR-088, TC-SWR-089, TC-SWR-090
- Status: Approved
- History: A-32 proposed 2026-12-15; A-34 proposed 2026-12-16; A-35 proposed 2026-12-19; A-36 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-REF-011 – Translations equal their references
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: For each corpus and lamp example, the SnakeOILSystem shall produce SysML whose model, resolved by the pilot implementation, equals the model of the reference file of the example.
- Rationale: The expected files of the other checks were made from the translator's output. The reference files were written by an author who saw neither the translator nor its output.
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-011
- Whole-node: needs reader, writer and the model comparison together; decided on the whole translator at integration step 6 of N-0 (A-37)
- Status: Approved
- History: A-31 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-REF-012 – The model comparison reports changes
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: When the model comparison is given files that differ in a name, type, multiplicity, specialization, direction, connection end, parameter order, annotation target, string value, text paragraph or element count, the SnakeOILSystem shall report the difference.
- Rationale: A comparison that overlooks something would look like a passing translator. The order of other members and the wrapping of a paragraph are no difference, nor is `[1]` against `[1..1]`, also inside an element without a name. The type, the parameters and the place of such an element among alike ones are a difference, as is the element a succession without ends points to (A-35, A-36).
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-012, TC-REF-013, TC-REF-017, TC-REF-018, TC-REF-019, TC-REF-020, TC-REF-021, TC-REF-022
- Status: Approved
- History: A-31 proposed 2026-12-15; A-34 proposed 2026-12-16; A-35 proposed 2026-12-19; A-36 proposed 2026-12-20; Approved in batch in Emacs on 2026-12-20

### REQ-REF-013 – OMG ports equal their originals
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: Where a port and its OMG original are present, the SnakeOILSystem shall produce from the port SysML whose resolved model equals that of the original after the listed rewrites of documented deviations.
- Rationale: Ports and originals are not committed. Each rewrite names its deviation in docs/deviations.md.
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-014
- Whole-node: needs reader, writer and the model comparison together; decided on the whole translator at integration step 6 of N-0 (A-37)
- Status: Approved
- History: A-31 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-REF-014 – Snake game example
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: The SnakeOILSystem shall translate the Snake game example into SysML that the pilot implementation accepts and that declares the board, the snake, the food, the key input, the requirements of the game and the states idle, running and over.
- Rationale: AC-1 of the top-level specification; an agent can only build what the model states.
- Parent: FR-11, FR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-015, TC-REF-016
- Whole-node: needs reader, writer and the pilot together; decided on the whole translator at integration step 6 of N-0 (A-37)
- Status: Approved
- History: A-33 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-REF-015 – OMG ports have the structure of their originals
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: Where a port and its OMG original are present, the SnakeOILSystem shall find that the graph of the translation of the port and the graph of the original differ in exactly the subtrees that the edits of the listed deviations allow, and shall report any other difference and any edit that matched another number of places than listed.
- Rationale: The text rewrites of REQ-REF-013 already contain the form the translator writes. The graphs have no names, so renamed and unnamed elements need no rewrite, and a person sees the few elements that differ (A-48, B-2).
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-023
- Whole-node: needs reader, writer and the graph comparison together; decided on the whole translator at integration step 6 of N-0 (same as REQ-REF-011 to 013)
- Status: Approved
- History: A-48 proposed 2026-12-20; Approved confirmed in Emacs on 2026-12-20

### REQ-REF-016 – The graph comparison reports changes of structure only
- Level: top   Subject: SnakeOILSystem
- Group: Reference check
- Text: When the graph comparison is given two models that differ in an element kind, an attribute, an owner, a target of a reference, the position of an end, or an element count, the SnakeOILSystem shall report the difference; when they differ only in names or in the order of members, it shall report none.
- Rationale: A comparison that overlooks a change would look like a passing translator, and one that reports names would need a rewrite for each deviation of the names.
- Parent: FR-10, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-REF-024, TC-REF-025
- Whole-node: needs the model of a translation and the graph comparison together; decided on the whole translator at integration step 6 of N-0
- Status: Approved
- History: A-48 proposed 2026-12-20; Approved confirmed in Emacs on 2026-12-20

### REQ-SYN-065 – Bind statement
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept the statement bind(first, second) in a part class as a binding of two values or of two ports.
- Rationale: Variant 1 and the handing on of a port. Example: `bind(motor.speed, gearbox.input_speed)`, `bind(reader, analyse.pipeline)`.
- Parent: HR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-001
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-066 – Value declared from a value
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept an attribute member whose value names a value of a part member as an attribute that equals that value.
- Rationale: Variant 2. Example: `shown_speed: attribute[float] = motor.speed`.
- Parent: HR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-002
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-067 – End named by the member
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept the form member.name as an end, where member is a single part member declared earlier in the same part class.
- Rationale: Example: `motor.speed`. A `Ref` or `Many` member is not an end.
- Parent: HR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-003
- Frozen: G-CONNECT
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-068 – End named by the class
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept the form Class.name as an end if exactly one part member of the part class has the type Class.
- Rationale: Question 1. Example: `Motor.speed` with one `motor: Motor`.
- Parent: HR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-004
- Frozen: G-CONNECT
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-069 – Own port as an end
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept the name of a port member that is typed by a port definition in the same part class as an end of bind.
- Rationale: A closed part hands its port on. `connect` ends stay `part.port`. An own attribute is not an end: variant 2 covers it.
- Parent: HR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-005
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25; text changed by A-84

### REQ-SYN-070 – Value of a part member
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept a part member whose value is a call of its own class without arguments, with the same result as without a value.
- Rationale: Makes the member name exist for editors and for Python. Example: `motor: Motor = Motor()`.
- Parent: HR-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-006
- Frozen: G-CONNECT
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-071 – Value of an own port
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept a port member typed by a port definition whose value is a call of that definition without arguments, with the same result.
- Rationale: Example: `reader: Conjugate[SnakeOILPort] = SnakeOILPort()`.
- Parent: HR-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-007
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-072 – Connect through a part member
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall accept in connect an end member.port where member is a part member typed by a part class of the model.
- Rationale: A reused part defined on its own, used twice. Example: `connect(ExploreSkill.out_code, verifier.reader)`. Changes REQ-SRD-020 (A-79).
- Parent: HR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-008
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-073 – Runs as Python
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall let a model that uses the connecting forms run as an ordinary Python program without an exception.
- Rationale: Today `motor.speed` on a `Motor()` value raises AttributeError (tried 2026-12-25).
- Parent: HR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-009
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-SYN-074 – Passes the ordinary checkers
- Level: top   Subject: SnakeOILSystem
- Group: Connecting forms
- Text: The SnakeOILSystem shall let a model that uses the connecting forms pass ruff, mypy --strict, pyright and ty without findings.
- Rationale: Example: the forms of HR-005 with the values of HR-007 (tried 2026-12-25).
- Parent: HR-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-010
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-STR-044 – Binding in the result
- Level: top   Subject: SnakeOILSystem
- Group: Connecting translation
- Text: The SnakeOILSystem shall write each bind statement as a SysML bind of its two ends in the part definition, in source order.
- Rationale: Example: `bind motor.speed = gearbox.input_speed;` with the names as written in the model.
- Parent: HR-005, HR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-011
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-STR-045 – Bound attribute in the result
- Level: top   Subject: SnakeOILSystem
- Group: Connecting translation
- Text: The SnakeOILSystem shall write an attribute that takes a value from a part member as an attribute usage with that value.
- Rationale: Example: `attribute shown_speed : Real = motor.speed;`.
- Parent: HR-005, HR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-012
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-STR-046 – Ends written by the member
- Level: top   Subject: SnakeOILSystem
- Group: Connecting translation
- Text: The SnakeOILSystem shall write an end that is named by its class with the name of the part member.
- Rationale: SysML names the usage, not the definition: `motor.speed` for `Motor.speed`.
- Parent: HR-006, HR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-013
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved confirmed in Emacs on 2026-12-25

### REQ-DGN-031 – Unknown end
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If an end names a member, value or port that does not exist, then the SnakeOILSystem shall report an error naming the end and its line.
- Rationale: OC-4. Example: `bind(motor.sped, gearbox.input_speed)`.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-014
- Frozen: G-CONNECT
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-032 – Ambiguous class
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If an end names a class that two or more part members have, then the SnakeOILSystem shall report an error that names the members.
- Rationale: Question 1. Example: `Motor.speed` with `left` and `right`.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-015
- Frozen: G-CONNECT
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-033 – Part member without a value
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If an end or a value names a part member by its name and the member has no value, then the SnakeOILSystem shall report an error that shows the value to add.
- Rationale: HR-007. The message shows `motor: Motor = Motor()`.
- Parent: HR-007, HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-016
- Frozen: G-CONNECT
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-034 – Own port without a value
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If an end names an own port that is typed by a port definition and has no value, then the SnakeOILSystem shall report an error that shows the value to add.
- Rationale: HR-007, for `reader`.
- Parent: HR-007, HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-017
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25; text changed by A-84

### REQ-DGN-035 – Value types do not fit
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If the types of two bound values are unrelated, or the type of a declared value does not fit its attribute, then the SnakeOILSystem shall report an error naming both types.
- Rationale: A type fits itself and the types it specializes: `int` fits `float`, a unit type fits its base. Unrelated means neither fits the other. A declared value has a direction: `int` into `float` is fine, `float` into `int` is not (as mypy says; the pilot is silent). Pilot tried 2026-12-25: it warns only for unrelated types.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-018
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; types as in SysML (maldun, 2026-12-25, chat); Approved in batch in Emacs on 2026-12-25

### REQ-DGN-036 – Port definitions are unrelated
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If the two ends of a bind are ports without the same port definition, then the SnakeOILSystem shall report an error naming both ends and each port definition that the model names.
- Rationale: As in SysML, where a definition fits the one it specializes (pilot tried 2026-12-25). The language has no port definition derived from another today, so two different definitions are unrelated. A port written `Port[...]` or `@port` has a definition of its own, which belongs to the class that declares the port.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-019, TC-CON-027
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; types as in SysML (maldun, 2026-12-25, chat); Approved in batch in Emacs on 2026-12-25; text changed by A-84

### REQ-DGN-037 – Opposite directions
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If only one of the two ports of a bind is conjugated, then the SnakeOILSystem shall report an error naming both ports.
- Rationale: Handing on keeps the direction; the pilot accepts the opposite without a warning.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-020
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-038 – Value bound to a port
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If one end of a bind is a value and the other is a port, then the SnakeOILSystem shall report an error naming both ends.
- Rationale: Ends that do not fit.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-021
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-039 – Malformed bind
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If bind is not a statement in a part class with exactly two ends, then the SnakeOILSystem shall report an error naming the statement and its line.
- Rationale: Covers an assigned result and a bind at the top level of a file.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-022
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-040 – Wrong value of a member
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If the value of a part or port member is a call of another class, or has arguments, then the SnakeOILSystem shall report an error naming the member.
- Rationale: Example: `motor: Motor = Gearbox()`. The marks subsets and redefines stay valid.
- Parent: HR-007, HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-023
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-DGN-042 – Own port without a definition
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If an end of bind names an own port that is written with Port or with the port mark, then the SnakeOILSystem shall report an error that says to type the port by a port definition.
- Rationale: Such a port gets a definition of its own in SysML, so no other port fits it, and without a value ruff, pyright and ty report its name in bind as undefined. Example: `own: Port[In, float]` and `bind(own, inner.pipe)`.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-026
- Binding: fixed
- Status: Approved
- History: new by A-84, 2026-12-26; Approved confirmed in Emacs on 2026-12-26

### REQ-DGN-043 – Connected ports of the same direction
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If the two ends of a connect are different ports with the same port definition and both or none of them is conjugated, then the SnakeOILSystem shall report an error naming both ends.
- Rationale: Two outputs or two inputs cannot serve each other; the pilot accepts them without a message. Example: `connect(plan.out_code, prototype.spec)`.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-028
- Binding: fixed
- Status: Approved
- History: new by A-86, 2026-12-26; Approved confirmed in Emacs on 2026-12-26

### REQ-DGN-044 – Connected ports of different definitions
- Level: top   Subject: SnakeOILSystem
- Group: Connection problems
- Text: If the two ends of a connect have different port definitions, then the SnakeOILSystem shall write the interface and report a warning naming both ends and both definitions.
- Rationale: Often a mistake, but valid in SysML and usual in the OMG examples. Example: `connect(engine.drivePwrPort, transmission.clutchPort)`.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-025, TC-CON-029
- Binding: fixed
- Status: Approved
- History: new by A-86, 2026-12-26; Approved confirmed in Emacs on 2026-12-26

### REQ-IMP-001 – Import a definition by its name
- Level: top   Subject: SnakeOILSystem
- Group: Imports between files
- Text: When a model file contains `from <module> import <name>`, the SnakeOILSystem shall take the name as the definition of that name in the model file `<module>.pyoil`.
- Rationale: Python's rule, so an ordinary editor finds the definition too. Example: `from engine import Engine` in `car.pyoil`, then `motor: Engine`.
- Parent: HR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-001
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-002 – What can be imported
- Level: top   Subject: SnakeOILSystem
- Group: Imports between files
- Text: The SnakeOILSystem shall accept part classes, attribute definitions, port definitions and unit types as imported definitions.
- Rationale: These four worked in round 04. Actions, requirements and state machines follow later (R-15); until then their import is an error. Example: `from units import Torque`.
- Parent: HR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-002
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-003 – Origin of an imported definition
- Level: top   Subject: SnakeOILSystem
- Group: Imports between files
- Text: When a model file imports a definition, the SnakeOILSystem shall write a private import of this definition from the package of its file.
- Rationale: A reader of the result sees where the engine comes from. Example: `private import engine::Engine;` in `car.sysml`.
- Parent: HR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-003
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-004 – No copies of definitions
- Level: top   Subject: SnakeOILSystem
- Group: Imports between files
- Text: The SnakeOILSystem shall write each definition only into the result of the file that defines it.
- Rationale: Two copies could differ after a change. Example: `car.sysml` has no `part def Engine`.
- Parent: HR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-004
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-005 – Results of imported files
- Level: top   Subject: SnakeOILSystem
- Group: Imports between files
- Text: Where an output file is given, the SnakeOILSystem shall write the result of every imported file as `<module>.sysml` into the folder of the output file.
- Rationale: The car's result is of no use without that of the engine. Agreed by maldun, 2026-12-22 (ASM-1). Example: `-o out/car.sysml` also gives `out/engine.sysml`.
- Parent: HR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-005
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-006 – Only the named result on the screen
- Level: top   Subject: SnakeOILSystem
- Group: Imports between files
- Text: Where no output file is given, the SnakeOILSystem shall print only the result of the named file and a note that names the imported files.
- Rationale: Several packages in one stream could not be told apart by other tools. The note goes to the error output. Choice ASM-2 of round 04, not yet confirmed by maldun.
- Parent: HR-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-006
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-007 – Only the folder of the model is searched
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: The SnakeOILSystem shall look for an imported model file only in the folder of the translated file.
- Rationale: Nobody gets an engine from an unexpected place, and no other file is read. Search folders come with G-IMPORT.PACKAGES. Example: `engine.pyoil` lies only in the folder `elsewhere`: it is not found and not opened.
- Parent: HR-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-007
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-008 – Imported file is missing
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If the model file of an imported module does not exist, then the SnakeOILSystem shall report an error naming the file it looked for and the line of the import.
- Rationale: The author sees which file to add or rename. Modules of Python itself, such as `os`, are not meant: REQ-SRD-093 keeps its warning for them. Example: `from engine import Engine` without `engine.pyoil`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-008
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-009 – Imported name is missing
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If an imported name is no importable definition of the module, then the SnakeOILSystem shall report an error naming the module, the name and the line.
- Rationale: Three cases with a message of their own: the module has no such name (the message lists what it has), the name stands inside a class, or it is of a kind outside REQ-IMP-002. Example: `from engine import Motor`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-009
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-010 – Files that import each other
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If model files import each other in a cycle, then the SnakeOILSystem shall report an error naming every file of the cycle with the line of its import.
- Rationale: Decided by maldun, 2026-12-21 (OQ-9). A file that imports itself is a cycle too. Example: `car.pyoil` imports `engine`, `engine.pyoil` imports `car`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-010
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-011 – File name that is no module name
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If an import names a module that is no valid Python name, then the SnakeOILSystem shall report an error naming the module and the characters that are allowed.
- Rationale: Python only says "invalid syntax". Example: `from my-engine import Engine`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-011
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-012 – Same name from two modules
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If a model file imports the same name from two modules, then the SnakeOILSystem shall report an error naming the name and both modules.
- Rationale: In Python the second import silently replaces the first. Choice ASM-7 of round 04, not yet confirmed by maldun; an import with `as` is the way out once a later goal has it. Example: `from cars import Engine` and `from boats import Engine`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-012
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-013 – Name of an imported module used again
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If a model file gives a class, a usage, a requirement or the id of a requirement the name of a module that the file imports, then the SnakeOILSystem shall report an error naming that name and its line.
- Rationale: Normal Python, but the pilot rejects the result, because the usage hides the package (round 04). Example: `engine = Engine()` beside `from engine import Engine`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-013
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-014 – Import forms that come later
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If a model file imports with `from <module> import *`, with `from <module> import <name> as <other>`, from a dotted module that is not Python's own or relatively, then the SnakeOILSystem shall report an error saying that this form is not supported yet.
- Rationale: These forms are wanted and move to later goals (maldun, 2026-12-27); until then nothing may be lost silently (NFR-3). Binding is open: each goal that brings a form takes it out of this list. Not meant: `import engine as e`, which works today and belongs to G-OVERLAY.PLAIN (FR-23). Example: `from engine import *`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-IMP-014
- Binding: open
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-015 – Chain of importing files
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: When the SnakeOILSystem reports an error in an imported file, the SnakeOILSystem shall name every file that led to this file with the line of its import.
- Rationale: The author translated the car and has to see why the engine matters. It holds for every error in the imported file, not only for its imports. Example: `(imported by car.pyoil line 1)`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-015
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-016 – Nothing is written after a fault
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If any file of the set has an error, then the SnakeOILSystem shall write no result file.
- Rationale: Half a set looks complete and is not (FR-19). Example: the car is correct and the engine is not: neither `car.sysml` nor `engine.sysml` is written.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-016
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-017 – Own class with an imported name
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: If a model file defines a class or a requirement with a name that it also imports, or gives a requirement such a name as id, then the SnakeOILSystem shall report an error naming the name, the module and the line of the definition.
- Rationale: The result would hold two things of one name. The prototype does this already. Example: `class Engine(Part)` below `from engine import Engine`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-017
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-018 – Redefinition across files
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: If the class in a `redefines` value is another definition than every general type of the owner class, then the SnakeOILSystem shall report an error naming the member and its line.
- Rationale: FB-01: today only the names are compared, so the `Base` of `left.pyoil` passes for the `Base` of `right.pyoil`, and the pilot rejects the result. General types of general types count. Example: the three files of FB-01.
- Parent: HR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-018
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-019 – Valid redefinition across files
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: When a class redefines a member of a general type through a class of another file, the SnakeOILSystem shall accept it also if another file has a class of the same name.
- Rationale: FB-01: such a model is refused today. Example: `X` derives from `B`, `B` from the `Mid` of `right.pyoil`, `Mid` from `Root`; `left.pyoil` has another `Mid`; `redefines(Root.eng)` in `X` is right.
- Parent: HR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-019
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-020 – Paths through parts of other files
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: When a constraint or guard names a member through a part, the SnakeOILSystem shall look it up in the class that the file declaring the part means.
- Rationale: FB-01; right since A-87 as far as tried, but no check protects it. Example: `c.engine.power` with an `Engine` in `cars.pyoil` and another in `boats.pyoil`; `c.engine.mass` is an error.
- Parent: HR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-020
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-021 – File imported twice
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: When several files of a set import the same model file, the SnakeOILSystem shall treat its definitions as one and the same.
- Rationale: Python's rule (OQ-8). Example: `car` imports `gearbox` and `engine`, `gearbox` imports `engine`: one `Engine`, one `engine.sysml`.
- Parent: HR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-021
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-022 – Same results in every folder
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: The SnakeOILSystem shall write byte-identical results for copies of a set of model files in different folders.
- Rationale: NFR-8. Paths may appear in messages, never in results. Example: the engine and car pair in `a/` and in `other place/`.
- Parent: HR-021
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-022
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-023 – Check files together
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: When several SysML files are checked together, the SnakeOILSystem shall run the pilot on them in one session, every file after those it imports.
- Rationale: The pilot rejects the car alone (R-14). The order is found from the import lines, not from the order of the arguments. Example: `check --together car.sysml engine.sysml`.
- Parent: HR-018
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-023
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-024 – Verdict for each file
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: When several SysML files are checked together, the SnakeOILSystem shall report accepted or rejected for each file.
- Rationale: A single verdict would not say which file is wrong. Example: `engine.sysml: ACCEPTED`, `car.sysml: ACCEPTED`.
- Parent: HR-018
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-024
- Binding: fixed
- Status: Approved
- History: 2026-12-27 drafted in Plan of G-IMPORT.PAIR; Approved in batch in Emacs on 2026-12-27

### REQ-IMP-025 – Name that is not imported
- Level: top   Subject: SnakeOILSystem
- Group: Names and checks of a set
- Text: If a model file uses a definition of another file that it does not import, then the SnakeOILSystem shall report an error naming the name and its line.
- Rationale: Python does not know such a name either, and the result would name something it does not import. Found in the reuse review: subjects of requirements and state machines and the parameter of a requirement function are accepted today. Members reached by a path need no import. Example: `def strong(e: Engine)` with only `from cars import Car`, where `cars.pyoil` defines `Engine` too.
- Parent: HR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-027
- Binding: fixed
- Status: Approved
- History: 2026-12-27 added in Plan of G-IMPORT.PAIR, after the reuse review; Approved confirmed in Emacs on 2026-12-27

### REQ-IMP-026 – Dotted module of Python
- Level: top   Subject: SnakeOILSystem
- Group: Import faults
- Text: If a model file imports from a dotted module of Python itself, then the SnakeOILSystem shall report an error saying that this import needs the overlay.
- Rationale: The core runs nothing, so it cannot use such a module (FR-27). Example: `from collections.abc import Sequence`.
- Parent: HR-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-IMPORT
- Verified by: TC-IMP-028
- Binding: fixed
- Status: Approved
- History: 2026-12-27 added by A-91; Approved confirmed in Emacs on 2026-12-27

### REQ-EFF-001 – A step of a part
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When a method of a part class carries the mark `@effect`, the SnakeOILSystem shall write it as an `action` usage with the name of the method inside the `part def` of that class.
- Rationale: E-1. The Python of the method does not change. Example: `@effect def close(self)` in `Pomodoro` gives `action close { ... }` in `part def Pomodoro`.
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-001
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-002 – A step of a machine, written with self
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When a function of a state machine class is marked `@effect` and takes `self` and a part, the SnakeOILSystem shall write an `action` usage inside the `state def` with an `inout ref part` parameter.
- Rationale: E-1, E-2. The action has the name of the function. An `action def` in a `state def` cannot assign a value of the machine (round 09). Example: `@effect def close(self, p: Pomodoro)`.
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-002
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-003 – A step of a machine, written as a static method
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When a function in the body of a state machine class carries the marks `@effect` and `@staticmethod` and takes the part as its parameter, the SnakeOILSystem shall write it exactly as the step of REQ-EFF-002.
- Rationale: E-2: both forms have the same meaning; D-10 stays valid as a choice. Example: `@staticmethod @effect def close(p: Pomodoro)`.
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-003
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-004 – Values of a machine
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When a state machine class has values of its own, the SnakeOILSystem shall let its steps read and change them by the rules of a part's values.
- Rationale: E-3. A step in the machine changes the machine's own values, which only an `action` usage can do (round 09, Q-4).
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-004
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-005 – The order of the changes of a step
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When a step assigns to several values, the SnakeOILSystem shall write the assignments as elements of the action in the order of the step.
- Rationale: OC-1 of G-BEHAVIOR.EFFECT, no assignment stays only a comment; the order matters, as in "close" (the condition of the task first, then "no current task"). Swapped lines give a different result.
- Parent: HR-031, HR-035
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-005
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-006 – What a step does not mention
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: The SnakeOILSystem shall write no element for a value that a step does not assign.
- Rationale: E-4: "not mentioned is unchanged". The action then changes exactly the values it names.
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-006
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-007 – Start value of an attribute
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When an attribute of a part or of a machine has a literal value, the SnakeOILSystem shall write it as `default := <value>`.
- Rationale: E-4, OC-2. Never `default =`. One rule for every literal value, also if a step in another file changes it. A subclass may redefine the value. The approved golden files change (staging, after G-REDEFINE has merged).
- Parent: HR-030
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-007
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-008 – An attribute without a value that a step changes
- Level: top   Subject: SnakeOILSystem
- Group: Steps and start values
- Text: When an attribute has no value and a step assigns to it, the SnakeOILSystem shall write the attribute without a start value.
- Rationale: E-5. The value is given when the part is created.
- Parent: HR-030
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-008
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-009 – A precondition of a step
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: When a step begins with an `assert`, the SnakeOILSystem shall write the condition as an `assert constraint` inside an action `needs`, which is the first action of the step.
- Rationale: E-7, E-9. The prototype of round 09 wrote `then action needs { assert constraint { current != null } }` and the pilot accepted it. Example: `assert self.current is not None` in "close".
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-009
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-010 – Several preconditions
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: When a step begins with several `assert` statements, the SnakeOILSystem shall write one `assert constraint` for each, in the order of the step, in the same action `needs`.
- Rationale: E-8: all of them must hold. Not tried with the pilot (round 09 had one): a prototype test is open, see the plan.
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-010
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-011 – A step without a precondition
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: When a step has no `assert`, the SnakeOILSystem shall write no action `needs` for it.
- Rationale: E-7: nothing is promised, so nothing is written (a first action that is empty would read as a promise).
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-011
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-012 – A precondition is no guard
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: The SnakeOILSystem shall write a precondition of a step only in that step and in no transition.
- Rationale: E-7: the precondition is a promise of whoever calls the step; a guard on the transition is G-BEHAVIOR.EVENT.
- Parent: HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-012
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-013 – What a precondition may contain
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: The SnakeOILSystem shall accept as a precondition the forms of a requirement of DEMAND over the parameters of the step and the values of its part or machine.
- Rationale: E-9. The forms are comparisons, `and`, `or`, `not`, `is None`, `is <Enum>.<MEMBER>` and `if a: assert b`. One set of forms for conditions, so a model learns it once.
- Parent: HR-031, HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-013
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-014 – A precondition of another form
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: If the condition of a precondition uses another form, then the SnakeOILSystem shall stop with a message that names file, line and the form, and write no output.
- Rationale: E-9, OC-3, NFR-3: nothing that looks valid is written for a form that cannot be checked.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-014
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-015 – A precondition after a change
- Level: top   Subject: SnakeOILSystem
- Group: Preconditions
- Text: If an `assert` stands after the first change of a step, then the SnakeOILSystem shall stop with a message that names file and line of the `assert`, and write no output.
- Rationale: E-8: a promise about the result is UNSAFE (`ensures`), not EFFECT. The message names that goal.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-015
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-016 – A call of a step
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: When an `@effect` step of a part or machine calls another `@effect` step of it, the SnakeOILSystem shall write the call as `then perform action <name> references <step>`.
- Rationale: E-10, E-11. Round 09, Q-3: the performed action belongs to the part, so its assignments change that part. Example: `self.set(time)` in "go".
- Parent: HR-032
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-016
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-017 – The arguments of a call
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: When a call has arguments, the SnakeOILSystem shall write each as `in <parameter> = <calling step>::<argument>`.
- Rationale: Round 09, Q-3: a plain name is accepted but is read as the parameter of the called step. The tests check resolved names.
- Parent: HR-032
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-017
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-018 – The place of a call
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: The SnakeOILSystem shall write a call at its place in the step, in the order of the step, also inside an `if`.
- Rationale: E-11. Round 09 tried a call in the order of a step; a call inside an `if` was not tried: a prototype test is open, see the plan.
- Parent: HR-032
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-018
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-019 – The precondition of a called step
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: The SnakeOILSystem shall write no copy of the precondition of a called step at the place of the call.
- Rationale: E-11: the precondition is a promise of the caller at that place; whether the caller keeps it is for a checker (G-CHECK).
- Parent: HR-032
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-019
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-020 – A circle of calls
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: If calls form a circle, directly or through other steps, then the SnakeOILSystem shall stop with a message that names every step of the circle, with file and line, and write no output.
- Rationale: E-10: a circle would never end. NFR-3.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-020
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-021 – A call of something else
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: If a step calls anything that is not an `@effect` step, then the SnakeOILSystem shall stop with a message that names the call, file and line, and the goal that is to take it.
- Rationale: E-12. Examples: `len`, `print`, a helper. The message points to the later goal or to the overlay.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-021
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-022 – Reading a calculated value
- Level: top   Subject: SnakeOILSystem
- Group: Calls between steps
- Text: When a step reads a `@property`, the SnakeOILSystem shall treat it as a read of that value and not as a call.
- Rationale: E-12. Without it every read of a getter would be refused by REQ-EFF-021.
- Parent: HR-033, HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-022
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-023 – A fixed choice with text values
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: When a fixed choice has only texts as values, the SnakeOILSystem shall write `enum def <Name> :> String` with one `enum <NAME> = "<text>";` for each member, in the order of the class.
- Rationale: E-13, E-14. Round 09, Q-2: the pilot accepts it. Example: `OPEN = "active"` gives `enum OPEN = "active";`. The fallback of E-13 (names alone and a warning) was not needed.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-023
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-024 – A fixed choice with whole numbers
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: When a fixed choice has only whole numbers as values, the SnakeOILSystem shall write `enum def <Name> :> Integer` with one `enum <NAME> = <number>;` for each member, in the order of the class.
- Rationale: E-14. Round 09, Q-2: accepted.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-024
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-025 – A fixed choice with auto
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: When all values of a fixed choice are `auto()`, the SnakeOILSystem shall write `enum def <Name>` with one `enum <NAME>;` for each member.
- Rationale: E-14: a number that Python hands out has no meaning in the model, so the names stand alone.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-025
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-026 – Kinds of fixed choice
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: The SnakeOILSystem shall accept the classes `Enum`, `StrEnum` and `IntEnum` as a fixed choice.
- Rationale: E-15. Example: `class Status(StrEnum)`.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-026
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-027 – The docstring of a fixed choice
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: When a fixed choice has a docstring, the SnakeOILSystem shall write it as `doc` of the `enum def`.
- Rationale: E-15.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-027
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-028 – A kind of Enum that is refused
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: If a fixed choice is a `Flag` or an `IntFlag`, or has a method, then the SnakeOILSystem shall stop with a message that names file, line and the form, and write no output.
- Rationale: E-15. Flags combine values and a method is behavior: no counterpart in SysML (E-18).
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-028
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-029 – Values that are refused
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: If a fixed choice has values of mixed kinds, a calculated value or two equal values, then the SnakeOILSystem shall stop with a message that names file, line and member, and write no output.
- Rationale: E-14. The pilot accepts two members of the same value, so the translator checks it itself (round 09).
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-029
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-030 – A member as a start value
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: When an attribute has a member of a fixed choice as its value, the SnakeOILSystem shall write `default := <Name>::<MEMBER>`.
- Rationale: E-4, E-16. Example: `status: attribute[Status] = Status.OPEN`.
- Parent: HR-030, HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-030
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-031 – A start value of the wrong kind
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: If an attribute of a fixed choice has a value that is not a member of it, then the SnakeOILSystem shall stop with a message that names file and line, and write no output.
- Rationale: E-16: no silent conversion. The pilot accepts such a value with a warning at most (round 09), so the translator checks it itself.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-031
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-032 – Comparison with a member
- Level: top   Subject: SnakeOILSystem
- Group: Fixed choice
- Text: When a condition compares a value with a member of a fixed choice by `==` or by `is`, the SnakeOILSystem shall write `==` in both cases.
- Rationale: E-16: both mean the same.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-032
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-033 – A getter
- Level: top   Subject: SnakeOILSystem
- Group: Calculated values
- Text: When a method of a part is marked `@property`, the SnakeOILSystem shall write it as `attribute <name> : <type> = <expression>;`.
- Rationale: E-17, OC-4. `=` and not `:=`, as for every formula: the value follows from the others at all times. Example: `attribute remaining : Integer = limit - rounds;`.
- Parent: HR-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-033
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-034 – The type of a getter
- Level: top   Subject: SnakeOILSystem
- Group: Calculated values
- Text: If a `@property` method has no return type, then the SnakeOILSystem shall stop with a message that names file, line and the method, and write no output.
- Rationale: E-17: the attribute needs a type, and the translator does not guess it (NFR-3).
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-034
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-035 – What a getter may contain
- Level: top   Subject: SnakeOILSystem
- Group: Calculated values
- Text: The SnakeOILSystem shall accept in a `@property` method one `return` of an expression with the forms of a step and `a if c else b`, and a docstring.
- Rationale: E-17. The forms are those of the guards and conditions that the reader reads today.
- Parent: HR-033, HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-035
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-036 – A getter of another form
- Level: top   Subject: SnakeOILSystem
- Group: Calculated values
- Text: If a `@property` method has any other statement, then the SnakeOILSystem shall stop with a message that names file, line and the form, and write no output.
- Rationale: E-17, E-20 (a local variable, a loop, a second `return`).
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-036
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-037 – A step changes a calculated value
- Level: top   Subject: SnakeOILSystem
- Group: Calculated values
- Text: If a step assigns to a `@property`, to a formula or to a bound end, then the SnakeOILSystem shall stop with a message that names file, line and the value, and write no output.
- Rationale: E-6, OC-4. The pilot accepts such an assignment (round 09), so the translator alone refuses it.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-037
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-038 – A kind of data without a counterpart
- Level: top   Subject: SnakeOILSystem
- Group: Calculated values
- Text: If a model uses a kind of data without a counterpart in SysML v2, then the SnakeOILSystem shall stop with a message that names file, line and the kind, and the overlay.
- Rationale: E-18, FR-2: the core does not guess. Examples: a dictionary, a set, a tuple. OQ-22 decides what the overlay makes of them.
- Parent: HR-033, HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-038
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-039 – The marks of a function
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: The SnakeOILSystem shall read a function in the body of a part, a state or a machine only if it carries one of the marks `@effect`, `@property`, `@port`, `@assert_constraint`, `@transition`, `@on_entry` or `@on_exit`.
- Rationale: E-19, HR-034. `@effect` and `@property` are new in a part; the others are read today.
- Parent: HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-039
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-040 – A function without a mark
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: If a function in a part, a state or a machine has none of these marks, then the SnakeOILSystem shall stop with a message that names file, line and function, and write no output.
- Rationale: E-19, NFR-3: also if the function changes nothing. EO-5: this is an error today, with another text (`unsupported construct in part`).
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-040
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-041 – Changes that a step may make
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: The SnakeOILSystem shall accept in a step an assignment to a value of the part, of the machine or of a part reached through them, and `+=`, `-=` and `*=` on numbers.
- Rationale: E-20.
- Parent: HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-041
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-042 – Other forms that a step may use
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: The SnakeOILSystem shall accept in a step `if`, `elif` and `else`, an `assert` at the start, a call of an `@effect` step, a docstring and `pass`.
- Rationale: E-20. The call is REQ-EFF-016, the `assert` REQ-EFF-009.
- Parent: HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-042
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-043 – A form that a step may not use
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: If a step uses any other form, then the SnakeOILSystem shall stop with a message that names file, line and the form, and write no output.
- Rationale: E-20, OC-3. Examples: `for`, `while`, a local variable, `try`, `with`, a returned value, `del`, `lambda`, a comprehension, an assignment to a parameter. The message names the goal that is to take it (LIST, UNSAFE, overlay).
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-043
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-044 – The kind of an assigned value
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: The SnakeOILSystem shall accept an assignment only if the value has the kind of its target.
- Rationale: E-21. The kinds: a member only to its fixed choice, a whole number to a whole or a decimal number, `None` to a part that may be missing, a part to a member of its type. The translator checks it itself and does not rely on mypy, which stays recommended.
- Parent: HR-034
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-044
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-045 – A value of the wrong kind
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: If a step assigns a value of the wrong kind, then the SnakeOILSystem shall stop with a message that names file, line, the value and the kind that is needed, and write no output.
- Rationale: E-21, OC-3. Round 09: the pilot accepts `assign status := 42;`.
- Parent: HR-034, HR-036
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-045
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

### REQ-EFF-046 – A fixed choice as parameter
- Level: top   Subject: SnakeOILSystem
- Group: Allowed forms and errors
- Text: When a parameter of a step has a fixed choice as its type, the SnakeOILSystem shall write it as `in attribute <parameter> : <Name>;`.
- Rationale: E-16.
- Parent: HR-033, HR-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-BEHAVIOR
- Verified by: TC-EFF-046
- Binding: fixed
- Status: Draft
- History: 2026-12-29 drafted in Plan of G-BEHAVIOR.EFFECT

## Assumptions

### REQ-SYN-076 – Asserted relation
- Level: top   Subject: SnakeOILSystem
- Group: Relations
- Text: The SnakeOILSystem shall accept in a part class `assert_constraint(lambda g: formula)`, alone or assigned to a name, as a relation that holds for every such part.
- Rationale: Variant 3. Example: `geared = assert_constraint(lambda g: g.gearbox.input_speed == g.ratio * g.motor.speed)`.
- Parent: HR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SYN-077 – Longer form of a relation
- Level: top   Subject: SnakeOILSystem
- Group: Relations
- Text: The SnakeOILSystem shall accept in a part class a method with the parameter `self` under `@assert_constraint` as a relation with the name of the method, written with the statements that a constraint function of a requirement allows.
- Rationale: A condition with a premise is easier to read as statements.
- Parent: HR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-SYN-078 – Formula at a declaration
- Level: top   Subject: SnakeOILSystem
- Group: Relations
- Text: The SnakeOILSystem shall accept `Expression(lambda g: formula)` as the value of an attribute of a part class as the value that the attribute always equals.
- Rationale: A plain formula fails in Python, because an attribute without a value has no name in the class body.
- Parent: HR-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-STR-047 – Statements of the OMG examples
- Level: top   Subject: SnakeOILSystem
- Group: Relations
- Text: The SnakeOILSystem shall translate the two statements of `vehicle1` and `vehicle2` of `Derivation Constraints`, written in the language, to statements that mean the same.
- Rationale: FR-10. The original uses `MassValue`, the model `float`.
- Parent: HR-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-038
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-DGN-046 – Wrong member in a formula
- Level: top   Subject: SnakeOILSystem
- Group: Relation faults
- Text: If a path in a formula names a member that the part neither has nor inherits, or does not end at an attribute, then the SnakeOILSystem shall report an error naming the member.
- Rationale: The pilot would reject or misread the result.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-033
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-DGN-047 – Types that do not fit in a formula
- Level: top   Subject: SnakeOILSystem
- Group: Relation faults
- Text: If a formula compares or combines values of kinds that do not fit, or gives a value of a kind that does not fit its place, then the SnakeOILSystem shall report an error naming them.
- Rationale: OC-4. The kinds are number, text and truth value. A relation and a condition need a truth value, arithmetic needs numbers, and a declared value needs the kind of its attribute.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-034, TC-CON-039
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27; text changed by A-89

### REQ-DGN-048 – A value from itself
- Level: top   Subject: SnakeOILSystem
- Group: Relation faults
- Text: If the formula of an attribute names that attribute, then the SnakeOILSystem shall report an error naming the attribute.
- Rationale: Such a value says nothing.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-035
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-DGN-049 – Wrong place or shape
- Level: top   Subject: SnakeOILSystem
- Group: Relation faults
- Text: If `assert_constraint` or `Expression` stands at another place or with other arguments than the language defines, then the SnakeOILSystem shall report an error at that line.
- Rationale: Else the statement would be left out. A nested part class and a `@usage` class are such other places.
- Parent: NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-036
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27; text changed by A-89

### REQ-DGN-050 – The overlay stops at a relation
- Level: top   Subject: SnakeOILSystem
- Group: Relation faults
- Text: If building code that the overlay runs calls `assert_constraint` or `Expression`, then the overlay shall stop with an error at that line.
- Rationale: The overlay cannot write them, and they leave nothing behind when they run.
- Parent: NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-037
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-DGN-051 – Relations that say nothing
- Level: top   Subject: SnakeOILSystem
- Group: Relation faults
- Text: If an asserted relation is constantly true, then the SnakeOILSystem shall report an error, and if it is constantly false, a warning, naming the relation.
- Rationale: Such a relation is a mistake; a requirement gets the same warning today.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-051
- Binding: fixed
- Status: Approved
- History: new by A-89, 2026-12-27; Approved confirmed in Emacs on 2026-12-27

### ASM-001 – Toolchain on the owner's machine
- Text: Python 3.12.15, podman 5.7.1 (rootless) and network access for installation are available.
- Rationale: Read on 2026-11-16; validation re-checks it.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-SYN-001 | top | FR-1, HR-001 | SnakeOILSystem | – | – | TC-SYN-001 | Draft |
| REQ-SYN-002 | top | HR-001 | SnakeOILSystem | – | – | TC-SYN-002 | Draft |
| REQ-SYN-003 | top | FR-1, FR-13 | SnakeOILSystem | – | – | TC-SYN-003 | Draft |
| REQ-SYN-004 | top | FR-4 | SnakeOILSystem | – | – | TC-SYN-004 | Draft |
| REQ-SYN-005 | top | FR-4 | SnakeOILSystem | – | – | TC-SYN-005 | Draft |
| REQ-SYN-006 | top | FR-5 | SnakeOILSystem | – | – | TC-SYN-006 | Draft |
| REQ-SYN-007 | top | FR-3 | SnakeOILSystem | – | – | TC-SYN-007 | Draft |
| REQ-SYN-008 | top | FR-4 | SnakeOILSystem | – | – | TC-SYN-008 | Draft |
| REQ-SYN-009 | top | FR-3 | SnakeOILSystem | – | – | TC-SYN-009 | Draft |
| REQ-SYN-010 | top | FR-3 | SnakeOILSystem | – | – | TC-SYN-010 | Draft |
| REQ-SYN-011 | top | FR-4 | SnakeOILSystem | – | – | TC-SYN-011 | Draft |
| REQ-SYN-012 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-014, TC-LIB-013 | Draft |
| REQ-SYN-013 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-015, TC-LIB-014 | Draft |
| REQ-SYN-014 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-016, TC-SRD-017, TC-LIB-015 | Draft |
| REQ-SYN-015 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-018 | Draft |
| REQ-SYN-016 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-019, TC-LIB-016 | Draft |
| REQ-STR-001 | top | FR-2 | SnakeOILSystem | – | – | TC-STR-001 | Draft |
| REQ-STR-002 | top | FR-2 | SnakeOILSystem | – | – | TC-STR-002 | Draft |
| REQ-STR-003 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-003 | Draft |
| REQ-STR-004 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-004 | Draft |
| REQ-STR-005 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-005 | Draft |
| REQ-STR-006 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-006 | Draft |
| REQ-STR-007 | top | FR-2 | SnakeOILSystem | – | – | TC-STR-007 | Draft |
| REQ-STR-008 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-008 | Draft |
| REQ-STR-009 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-009 | Draft |
| REQ-STR-010 | top | FR-3 | SnakeOILSystem | – | – | TC-STR-010 | Draft |
| REQ-STR-011 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-017, TC-TRN-004 | Draft |
| REQ-STR-012 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-018, TC-TRN-004 | Draft |
| REQ-STR-013 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-019, TC-TRN-004 | Draft |
| REQ-STR-014 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-020, TC-TRN-004 | Draft |
| REQ-STR-015 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-021, TC-TRN-004 | Draft |
| REQ-RQT-001 | top | FR-4 | SnakeOILSystem | – | – | TC-RQT-001 | Draft |
| REQ-RQT-002 | top | FR-4 | SnakeOILSystem | – | – | TC-RQT-002 | Draft |
| REQ-RQT-003 | top | FR-4 | SnakeOILSystem | – | – | TC-RQT-003 | Draft |
| REQ-RQT-004 | top | FR-4 | SnakeOILSystem | – | – | TC-RQT-004 | Draft |
| REQ-RQT-005 | top | FR-4 | SnakeOILSystem | – | – | TC-RQT-005 | Draft |
| REQ-BEH-001 | top | FR-5 | SnakeOILSystem | – | – | TC-BEH-001 | Draft |
| REQ-BEH-002 | top | FR-5 | SnakeOILSystem | – | – | TC-BEH-002 | Draft |
| REQ-BEH-003 | top | FR-5 | SnakeOILSystem | – | – | TC-BEH-003 | Draft |
| REQ-BEH-004 | top | FR-5 | SnakeOILSystem | – | – | TC-BEH-004 | Draft |
| REQ-BEH-005 | top | FR-5 | SnakeOILSystem | – | – | TC-BEH-005 | Draft |
| REQ-BEH-006 | top | FR-5 | SnakeOILSystem | – | – | TC-BEH-006 | Draft |
| REQ-DGN-001 | top | FR-13 | SnakeOILSystem | – | – | TC-DGN-001 | Draft |
| REQ-DGN-002 | top | FR-13 | SnakeOILSystem | – | – | TC-DGN-002 | Draft |
| REQ-DGN-003 | top | NFR-3, FR-13 | SnakeOILSystem | – | – | TC-DGN-003 | Draft |
| REQ-DGN-004 | top | FR-13 | SnakeOILSystem | – | – | TC-DGN-004 | Draft |
| REQ-DGN-005 | top | NFR-3 | SnakeOILSystem | – | – | TC-DGN-005 | Draft |
| REQ-DGN-006 | top | NFR-3, FR-13 | SnakeOILSystem | – | – | TC-DGN-006 | Draft |
| REQ-DGN-007 | top | NFR-3, FR-13 | SnakeOILSystem | – | – | TC-DGN-007 | Draft |
| REQ-REP-001 | top | NFR-2 | SnakeOILSystem | – | – | TC-REP-001 | Draft |
| REQ-REP-002 | top | NFR-7 | SnakeOILSystem | – | – | TC-REP-002 | Draft |
| REQ-REP-003 | top | HR-004 | SnakeOILSystem | – | – | TC-REP-003 | Draft |
| REQ-REP-004 | top | HR-004 | SnakeOILSystem | – | – | TC-REP-004 | Draft |
| REQ-REP-005 | top | HR-003 | SnakeOILSystem | – | – | TC-REP-005 | Draft |
| REQ-REP-006 | top | HR-004 | SnakeOILSystem | – | – | TC-REP-006 | Draft |
| REQ-REP-007 | top | NFR-6 | SnakeOILSystem | – | – | TC-REP-007 | Draft |
| REQ-REF-001 | top | HR-002, FR-10 | SnakeOILSystem | – | – | TC-REF-001 | Draft |
| REQ-REF-002 | top | FR-10, HR-003 | SnakeOILSystem | – | – | TC-REF-002 | Draft |
| REQ-REF-003 | top | FR-10 | SnakeOILSystem | – | – | TC-REF-003 | Draft |
| REQ-REF-004 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-004 | Draft |
| REQ-REF-005 | top | FR-2, NFR-5 | SnakeOILSystem | – | – | TC-REF-005 | Draft |
| REQ-REF-006 | top | FR-5, FR-11 | SnakeOILSystem | – | – | TC-REF-006 | Draft |
| REQ-TRN-001 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-001 | Draft |
| REQ-TRN-002 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | TC-TRN-002 | Draft |
| REQ-TRN-003 | top | FR-13 | SnakeOILSystem | – | – | TC-TRN-003 | Draft |
| REQ-TRN-004 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-014 | Draft |
| REQ-TRN-005 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-015 | Draft |
| REQ-TRN-006 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-016 | Draft |
| REQ-TRN-007 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-017 | Draft |
| REQ-TRN-008 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-018 | Draft |
| REQ-SYN-017 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-030, TC-LIB-018 | Draft |
| REQ-SYN-018 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-033 | Draft |
| REQ-SYN-019 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-031, TC-LIB-019 | Draft |
| REQ-SYN-020 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-032, TC-LIB-020 | Draft |
| REQ-SYN-021 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-034, TC-LIB-020 | Draft |
| REQ-SYN-022 | top | FR-3, HR-001 | SnakeOILSystem | – | – | TC-SRD-035, TC-LIB-020 | Draft |
| REQ-STR-016 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-024, TC-TRN-005 | Draft |
| REQ-STR-017 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-027, TC-TRN-005 | Draft |
| REQ-STR-018 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-026, TC-TRN-005 | Draft |
| REQ-STR-019 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-028, TC-TRN-005 | Draft |
| REQ-STR-020 | top | FR-3 | SnakeOILSystem | – | – | TC-SWR-029, TC-TRN-005 | Draft |
| REQ-SYN-023 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-059, TC-SRD-060 | Draft |
| REQ-SYN-024 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-061 | Draft |
| REQ-SYN-025 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-062 | Draft |
| REQ-SYN-026 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-063, TC-SRD-064 | Draft |
| REQ-SYN-027 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-065, TC-SRD-066 | Draft |
| REQ-SYN-028 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-067, TC-SRD-068 | Draft |
| REQ-SYN-029 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-069, TC-SRD-070 | Draft |
| REQ-STR-021 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-041 | Draft |
| REQ-STR-022 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-042 | Draft |
| REQ-STR-023 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-043 | Draft |
| REQ-STR-024 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-044 | Draft |
| REQ-STR-025 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-045 | Draft |
| REQ-STR-026 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-046 | Draft |
| REQ-STR-027 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-047 | Draft |
| REQ-REF-007 | top | FR-10 | SnakeOILSystem | – | – | TC-REF-007 | Draft |
| REQ-SYN-030 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-071, TC-SRD-072 | Draft |
| REQ-SYN-031 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-073, TC-SRD-074 | Draft |
| REQ-SYN-032 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-075, TC-SRD-077 | Draft |
| REQ-SYN-033 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-076, TC-SRD-077 | Draft |
| REQ-SYN-034 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-078, TC-SRD-079 | Draft |
| REQ-SYN-035 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-080, TC-SRD-081 | Draft |
| REQ-SYN-036 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-082, TC-SRD-083, TC-SRD-085 | Draft |
| REQ-SYN-037 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-084, TC-SRD-085 | Draft |
| REQ-STR-028 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-048, TC-SWR-049, TC-TRN-008 | Draft |
| REQ-STR-029 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-050, TC-TRN-008 | Draft |
| REQ-STR-030 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-051, TC-TRN-008 | Draft |
| REQ-STR-031 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-053, TC-TRN-008 | Draft |
| REQ-STR-032 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-054, TC-TRN-008 | Draft |
| REQ-STR-033 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-052, TC-TRN-008 | Draft |
| REQ-STR-034 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-055, TC-TRN-008 | Draft |
| REQ-REF-008 | top | FR-10 | SnakeOILSystem | – | – | TC-REF-008 | Draft |
| REQ-SYN-038 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-100, TC-SRD-101 | Draft |
| REQ-SYN-039 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-102, TC-SRD-103 | Draft |
| REQ-SYN-040 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-104, TC-SRD-105 | Draft |
| REQ-SYN-041 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-111 | Draft |
| REQ-SYN-042 | top | FR-10, HR-001 | SnakeOILSystem | – | – | TC-SRD-109, TC-SRD-110 | Draft |
| REQ-STR-035 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-061, TC-TRN-009 | Draft |
| REQ-STR-036 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-062, TC-TRN-009 | Draft |
| REQ-STR-037 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-063, TC-TRN-009 | Draft |
| REQ-STR-038 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-064, TC-SWR-065, TC-TRN-009 | Draft |
| REQ-STR-039 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-066, TC-TRN-009 | Draft |
| REQ-STR-040 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-067, TC-TRN-009 | Draft |
| REQ-REF-009 | top | FR-10 | SnakeOILSystem | – | – | TC-REF-009 | Draft |
| REQ-REF-010 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-010 | Approved |
| REQ-STR-041 | top | FR-10 | SnakeOILSystem | – | – | TC-SWR-069, TC-TRN-012 | Draft |
| REQ-STR-042 | top | FR-2 | SnakeOILSystem | – | – | TC-TRN-013 | Draft |
| REQ-STR-043 | top | FR-2 | SnakeOILSystem | – | – | TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085, TC-SWR-086, TC-SWR-087, TC-SWR-088, TC-SWR-089, TC-SWR-090 | Draft |
| REQ-REF-011 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-011 | Draft |
| REQ-REF-012 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-012, TC-REF-013, TC-REF-017, TC-REF-018, TC-REF-019, TC-REF-020, TC-REF-021, TC-REF-022 | Draft |
| REQ-REF-013 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-014 | Draft |
| REQ-REF-014 | top | FR-11, FR-3 | SnakeOILSystem | – | – | TC-REF-015, TC-REF-016 | Draft |
| REQ-REF-015 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-023 | Draft |
| REQ-REF-016 | top | FR-10, FR-2 | SnakeOILSystem | – | – | TC-REF-024, TC-REF-025 | Draft |
| REQ-SYN-043 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-044 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-045 | top | FR-4 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-046 | top | FR-4 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-047 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-048 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-049 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-050 | top | FR-4 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-061 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-062 | top | FR-21, FR-13 | SnakeOILSystem | – | – | – | Approved |
| REQ-SYN-063 | top | FR-4, FR-1 | SnakeOILSystem | – | – | – | Approved |
| REQ-RQT-006 | top | FR-4, FR-2 | SnakeOILSystem | – | – | – | Approved |
| REQ-RQT-007 | top | FR-2 | SnakeOILSystem | – | – | – | Approved |
| REQ-RQT-008 | top | FR-2, NFR-5 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-008 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-009 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-010 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-011 | top | FR-13 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-012 | top | FR-13 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-017 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-018 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-019 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-020 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-021 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-022 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-023 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-024 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-025 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-026 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-027 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-028 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | – | Approved |
| REQ-DGN-029 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | TC-DGN-029 | Approved |
| REQ-TRN-009 | top | FR-2, NFR-3 | SnakeOILSystem | – | – | TC-TRN-019 | Approved |
| REQ-TRN-010 | top | FR-2, NFR-3 | SnakeOILSystem | – | – | TC-TRN-020 | Approved |
| REQ-TRN-011 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | TC-TRN-020 | Approved |
| REQ-TRN-012 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | TC-TRN-021 | Approved |
| REQ-TRN-013 | top | FR-13 | SnakeOILSystem | – | – | TC-TRN-022 | Approved |
| REQ-SYN-064 | top | FR-1, NFR-3 | SnakeOILSystem | – | – | TC-SYN-064 | Approved |
| REQ-DGN-030 | top | FR-13, NFR-3 | SnakeOILSystem | – | – | TC-DGN-030 | Approved |
| REQ-DGN-041 | top | FR-13, FR-24, NFR-3 | SnakeOILSystem | – | – | TC-DGN-041 | Approved |

## Won't (this time)
- Reverse translation (FR-8), formal checks (FR-6, FR-7), agent-built demos (FR-9, FR-12), usability study (NFR-1).

### REQ-STR-048 – A member declared again
- Level: top   Subject: SnakeOILSystem
- Group: Members declared again
- Text: The SnakeOILSystem shall write an attribute, part or port that replaces an inherited member as a redefinition of that member.
- Rationale: Python replaces the member. Example: `attribute :>> power : Integer default = 100;` in `part def BrightLamp :> Lamp`.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-STR-048, TC-STR-051
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; TC-STR-051 added by A-96, signed by maldun 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29

### REQ-STR-049 – Declared again over two general types
- Level: top   Subject: SnakeOILSystem
- Group: Members declared again
- Text: If the replaced name is inherited from two general types of which neither derives from the other, then the SnakeOILSystem shall write the member as a redefinition of both.
- Rationale: One member stands for both. Example: `attribute :>> A::m, B::m : Real default = 3.0;`.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-STR-049
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29

### REQ-STR-050 – A plain value is a default
- Level: top   Subject: SnakeOILSystem
- Group: Members declared again
- Text: The SnakeOILSystem shall write the plain value of an attribute as a default value.
- Rationale: A subclass, also one in a later file, may state another value. Example: `attribute power : Integer default = 60;`. Formulas and bound ends keep `=` (REQ-SWR-069, REQ-SWR-071).
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-STR-050
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29

### REQ-DGN-052 – A replacement of another kind
- Level: top   Subject: SnakeOILSystem
- Group: Replacement faults
- Text: If a member declares an inherited name with another kind of member, then the SnakeOILSystem shall report an error naming the class, the member and the general type.
- Rationale: Example: `x: attribute[float]` in the general class, `x: P` (a port) below.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-052
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29

### REQ-DGN-053 – A type that does not fit
- Level: top   Subject: SnakeOILSystem
- Group: Replacement faults
- Text: If the type of a member that replaces an inherited one is neither the inherited type nor derived from it, then the SnakeOILSystem shall report an error naming the member and both types.
- Rationale: The pilot accepts `engine: Banana` over `engine: Engine` without a warning.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-053
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29

### REQ-DGN-054 – Replacing a formula
- Level: top   Subject: SnakeOILSystem
- Group: Replacement faults
- Text: If a member replaces an inherited attribute that has a formula or a bound end, then the SnakeOILSystem shall report an error naming the member and the general type.
- Rationale: `=` holds always, and the pilot refuses to redefine it.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-054
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29

### REQ-DGN-055 – A relation with an inherited name
- Level: top   Subject: SnakeOILSystem
- Group: Replacement faults
- Text: If a relation has the name of an inherited relation, then the SnakeOILSystem shall report a warning that both relations hold.
- Rationale: Python drops the old one; the pilot refuses to redefine a constraint. Both are written, as today.
- Parent: HR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-055
- Binding: fixed
- Status: Verified
- History: new by A-92, signed by maldun 2026-12-27; Approved in batch in Emacs on 2026-12-28; feedback FB-04 (link recorded 2026-12-29, F-9 of the G-REDEFINE Verify); Verified confirmed in Emacs on 2026-12-29
