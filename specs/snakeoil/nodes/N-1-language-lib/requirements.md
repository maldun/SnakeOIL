# Requirements: Language library N-1 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- Slice 2 of G-MVP.CORE. Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Vocabulary | Names a model imports | REQ-LIB-001, REQ-LIB-002, REQ-LIB-003, REQ-LIB-004, REQ-LIB-005, REQ-LIB-009, REQ-LIB-010, REQ-LIB-011, REQ-LIB-013, REQ-LIB-014, REQ-LIB-015, REQ-LIB-016, REQ-LIB-017 |
| 2 | Quality | Dependencies and type checking | REQ-LIB-006, REQ-LIB-007, REQ-LIB-008, REQ-LIB-012 |
| 3 | Action vocabulary | Names for actions (Flashlight actions, slice 5) | REQ-LIB-018, REQ-LIB-019, REQ-LIB-020, REQ-LIB-021 |
| 4 | State machine vocabulary | Names for state machines (Snake, slice 6) | REQ-LIB-022, REQ-LIB-023, REQ-LIB-024 |
| 5 | Structure form vocabulary | Names for structure forms (corpus, slice 7) | REQ-LIB-025, REQ-LIB-026, REQ-LIB-027, REQ-LIB-028, REQ-LIB-029 |
| 6 | Package vocabulary (corpus) | Names for package forms (corpus, slice 8) | REQ-LIB-030, REQ-LIB-031, REQ-LIB-032, REQ-LIB-033 |
| 7 | Derivation vocabulary (corpus) | Names for requirement derivation (corpus, slice 9) | REQ-LIB-034, REQ-LIB-035 |
| 8 | Interface contracts | What the node hands to others | IF-001 |
| 9 | Demand vocabulary | What the library offers for demands. Suggestion: accept – internal, checked by mypy and ruff | REQ-LIB-036, REQ-LIB-037, REQ-LIB-038, REQ-LIB-039, REQ-LIB-040 |
| 10 | Connecting vocabulary | bind and the named attributes of a part value | REQ-LIB-041, REQ-LIB-042, REQ-LIB-043 |
| 11 | Vocabulary of flows and links | flow and connect between values, Connection, Interface definitions, the arrow; G-CONNECT.LINK | REQ-LIB-044, REQ-LIB-045, REQ-LIB-046, REQ-LIB-047 |

## Requirements

### REQ-LIB-001 – Part base class
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the base class Part for the parts of a model.
- Rationale: IF-001. Example: `class Heater(Part)`.
- Parent: REQ-STR-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-002 – Attribute annotation
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the generic annotation attribute[T] for the attributes of a part.
- Rationale: IF-001. Example: `max_safe: attribute[Celsius]`.
- Parent: REQ-STR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-003 – Port declaration
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the generic annotation Port[direction, T] for the ports of a part.
- Rationale: IF-001, REQ-SYN-007. Example: `power_on: Port[In, bool]`.
- Parent: REQ-SYN-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-004 – Direction markers
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the direction markers In and Out.
- Rationale: Used inside Port[...] (REQ-LIB-003).
- Parent: REQ-SYN-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-005 – Signature port decorator
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the decorator port for the signature form of a port.
- Rationale: IF-001, REQ-SYN-010. Example: `@port def status(self, setpoint: Celsius) -> Celsius`.
- Parent: REQ-SYN-010
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-006 – Standard library only
- Level: high   Subject: LanguageLib
- Group: Quality
- Text: The LanguageLib shall depend on nothing outside the Python standard library.
- Rationale: Offline use and few dependencies (REQ-REP-002, HR-004).
- Parent: REQ-REP-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-007 – Library type check
- Level: high   Subject: LanguageLib
- Group: Quality
- Text: The LanguageLib shall pass the strict type check without findings.
- Rationale: Models written with the library must be checkable (REQ-SYN-003, ASM-7).
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-008 – Model type check
- Level: high   Subject: LanguageLib
- Group: Quality
- Text: The LanguageLib shall let a structure model that uses only its names pass the strict type check without findings.
- Rationale: FR-1 outcome: standard Python tools work on a model. Example: the thermostat structure example.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-009 – Requirement decorator
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the class decorator requirement with the parameter id for the requirements of a model.
- Rationale: IF-001. Example: `@requirement(id="REQ-T-001") class TargetBelowLimit:`.
- Parent: REQ-RQT-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-009
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-010 – Implication function
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the function implies(a, b) that is false only if a is true and b is false.
- Rationale: REQ-SYN-008. The reader never runs it; the meaning is for type checkers and tests.
- Parent: REQ-SYN-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-010
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-011 – Always function
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the function always(p) that returns p.
- Rationale: REQ-SYN-011. The temporal meaning is for the checkers of a later goal.
- Parent: REQ-SYN-011
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-011
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-012 – Requirements example type check
- Level: high   Subject: LanguageLib
- Group: Quality
- Text: The LanguageLib shall let a model with requirement classes that uses only its names pass the strict type check without findings.
- Rationale: FR-1 for requirements: constraints are checkable by the people's type checker.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-012
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-LIB-013 – Attribute base class
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the class Attribute as the base class of attribute definitions.
- Rationale: Example: `class OnOffCmd(Attribute): ...`.
- Parent: REQ-SYN-012
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-013
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-014 – Port definition base class
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the class PortDef as the base class of port definitions.
- Rationale: Example: `class LightPort(PortDef)`.
- Parent: REQ-SYN-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-014
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-015 – Conjugate marker
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the generic marker Conjugate[P] for annotations, so that the strict type check accepts it.
- Rationale: `~P` is rejected by mypy in an annotation (owner decision 2026-11-19). Example: `light_port: Conjugate[LightPort]`.
- Parent: REQ-SYN-014
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-015
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-016 – Connect function
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall provide the function connect(first, second) that takes two ports or two values.
- Rationale: Example: `connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)` passes the strict type check.
- Parent: REQ-SYN-016
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-016
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20; 2026-12-28 changed by amendment A-99 (signed by maldun): two values as ends

### REQ-LIB-017 – Port model type check
- Level: high   Subject: LanguageLib
- Group: Vocabulary
- Text: The LanguageLib shall let a model with port definitions, nested parts and interfaces pass the strict type check and the style check without findings.
- Rationale: OC-2: the usual checks of the host language work on these forms. Example: `examples/lamp_structure.pyoil`.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-017
- Status: Approved
- History: slice 4 draft, 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-018 – Action base class
- Level: high   Subject: LanguageLib
- Group: Action vocabulary
- Text: The LanguageLib shall provide the base class Action for the action definitions of a model.
- Rationale: IF-001. Example: `class IlluminateRegion(Action)`.
- Parent: REQ-SYN-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-018
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-019 – Parameter annotation
- Level: high   Subject: LanguageLib
- Group: Action vocabulary
- Text: The LanguageLib shall provide the generic annotation Param[D, T] for typed parameters and accept In and Out alone as annotations for untyped parameters.
- Rationale: Example: `light: Param[Out, Light]` and `on_off_cmd: In` pass the strict type check.
- Parent: REQ-SYN-019
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-019
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-020 – Flow and perform functions
- Level: high   Subject: LanguageLib
- Group: Action vocabulary
- Text: The LanguageLib shall provide the function flow(first, second) and the function perform(action, **bindings), and the keyword perform of connect.
- Rationale: Example: all three forms of REQ-SYN-020 to REQ-SYN-022 pass the strict type check.
- Parent: REQ-SYN-020, REQ-SYN-021, REQ-SYN-022
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-020
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-021 – Action model type check
- Level: high   Subject: LanguageLib
- Group: Action vocabulary
- Text: The LanguageLib shall let a model with action definitions, parameters, flows and performs pass the strict type check and the style check without findings.
- Rationale: OC-2: the usual checks of the host language work on these forms. Example: the action look-alike in `examples/`. Spike in T-24: bare `In`, and a port name used in a perform binding before it has a value.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-021
- Status: Approved
- History: slice 5 draft, 2026-11-25; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-022 – State machine base classes
- Level: high   Subject: LanguageLib
- Group: State machine vocabulary
- Text: The LanguageLib shall provide the base classes StateMachine and State for the state machines of a model.
- Rationale: IF-001. Example: `class GameFlow(StateMachine)` with the nested `class Idle(State)`.
- Parent: REQ-SYN-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-022
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved confirmed in Emacs on 2026-11-28

### REQ-LIB-023 – Transition and action decorators
- Level: high   Subject: LanguageLib
- Group: State machine vocabulary
- Text: The LanguageLib shall provide the decorators on_entry, on_exit and transition(source, target, trigger=None).
- Rationale: Owner decisions 2026-11-16 and 2026-11-28 (design sheet point 3): the function under `@transition` is the guard, `trigger` is an optional lambda. Example: `@transition(Idle, Running, trigger=lambda g: g.key_in == "space")`.
- Parent: REQ-BEH-003, REQ-BEH-004, REQ-BEH-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-023
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved confirmed in Emacs on 2026-11-28

### REQ-LIB-024 – State machine model type check
- Level: high   Subject: LanguageLib
- Group: State machine vocabulary
- Text: The LanguageLib shall let a model with state machines, states, the class attributes subject and initial, entry and exit actions and transitions pass the strict type check and the style check without findings.
- Rationale: OC-2: the usual checks of the host language work on these forms. Example: the Snake model `examples/snake.pyoil`.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-024
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved confirmed in Emacs on 2026-11-28

### REQ-LIB-025 – Ref and Many types
- Level: high   Subject: LanguageLib
- Group: Structure form vocabulary
- Text: The LanguageLib shall provide the generic types Ref and Many for the reference parts and the multiplicities of a model.
- Rationale: Example: `Ref[Person]`, `Many[Wheel, Literal[4]]`. Many takes a part class and zero, one or two Literal bounds.
- Parent: REQ-SYN-024, REQ-SYN-027
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-025
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-026 – Abstract decorator
- Level: high   Subject: LanguageLib
- Group: Structure form vocabulary
- Text: The LanguageLib shall provide the class decorator abstract that returns its class unchanged.
- Rationale: Example: `@abstract class Vehicle(Part): ...`.
- Parent: REQ-SYN-025
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-026
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-027 – Subsets and redefines markers
- Level: high   Subject: LanguageLib
- Group: Structure form vocabulary
- Text: The LanguageLib shall provide the functions subsets and redefines, which mark a member and are never evaluated by the reader.
- Rationale: Example: `eng: Engine = subsets("parts")`. Typed so that the value fits any annotation.
- Parent: REQ-SYN-028, REQ-SYN-029
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-027
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-028 – Structure forms pass the strict type check
- Level: high   Subject: LanguageLib
- Group: Structure form vocabulary
- Text: The LanguageLib shall type the forms of Ref, Many, abstract, subsets and redefines so that a model with them passes strict mypy and ruff.
- Rationale: OC-2. Example: a subclass that redefines a member with a more special type.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-028
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-029 – Corpus structure examples pass the checks
- Level: high   Subject: LanguageLib
- Group: Structure form vocabulary
- Text: The LanguageLib shall let the language versions of OMG training lessons 02 to 05 pass strict mypy and ruff.
- Rationale: OC-2 for slice 7. Example: the shipped originals `examples/corpus_*.pyoil`.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-029
- Status: Approved
- History: slice 7 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-030 – Library modules
- Level: high   Subject: LanguageLib
- Group: Package vocabulary (corpus)
- Text: The LanguageLib shall provide the modules snakeoil.lib.isq and snakeoil.lib.scalar_values with the library members the corpus examples use.
- Rationale: Only names an example needs (TorqueValue in isq); more are added when an example needs them. Typed, so that mypy checks every name.
- Parent: REQ-SYN-030, REQ-SYN-031
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-LIB-030
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-031 – Visibility decorators
- Level: high   Subject: LanguageLib
- Group: Package vocabulary (corpus)
- Text: The LanguageLib shall provide the class decorators private and public, which return the class unchanged.
- Rationale: Example: `@private class Automobile(Part)`.
- Parent: REQ-SYN-033
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-LIB-031
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-032 – Comment, doc and public_import
- Level: high   Subject: LanguageLib
- Group: Package vocabulary (corpus)
- Text: The LanguageLib shall provide the functions comment, doc and public_import, which do nothing when called.
- Rationale: Example: `comment("text", about=Car)`. The reader looks at the syntax only; the arguments are never evaluated in a translation.
- Parent: REQ-SYN-032, REQ-SYN-036, REQ-SYN-037
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-LIB-032
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-033 – Corpus package example passes the checks
- Level: high   Subject: LanguageLib
- Group: Package vocabulary (corpus)
- Text: The LanguageLib shall let the language version of OMG training lesson 01 pass strict mypy and ruff.
- Rationale: OC-2 for slice 8. Example: the shipped originals `examples/corpus_packages.pyoil`, `corpus_comments.pyoil`, `corpus_documentation.pyoil`.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-033
- Status: Approved
- History: slice 8 draft, 2026-11-29; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-034 – Derivation vocabulary
- Level: high   Subject: LanguageLib
- Group: Derivation vocabulary (corpus)
- Text: The LanguageLib shall provide the names Requirement, Derivation, Original, Derived, usage, ref and satisfy, and let Part take keyword arguments that are parts.
- Rationale: Example: `System(sub1=Subsystem1())`. The names do nothing when run; the reader looks at the syntax only.
- Parent: REQ-SYN-038, REQ-SYN-039, REQ-SYN-040, REQ-SYN-041, REQ-SYN-042
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-LIB-034
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-035 – Corpus derivation example passes the checks
- Level: high   Subject: LanguageLib
- Group: Derivation vocabulary (corpus)
- Text: The LanguageLib shall let the language version of the OMG RequirementDerivationExample pass strict mypy and ruff.
- Rationale: OC-2 for slice 9. Example: the shipped original `examples/corpus_derivation.pyoil`.
- Parent: REQ-SYN-003
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-035
- Status: Approved
- History: slice 9 draft, 2026-12-01; Approved in batch in Emacs on 2026-12-20

### REQ-LIB-041 – Bind function
- Level: high   Subject: LanguageLib
- Group: Connecting vocabulary
- Text: The LanguageLib shall provide the function bind(first, second), which returns nothing.
- Rationale: A statement in a class body. Example: `bind(motor.speed, gearbox.input_speed)`.
- Parent: REQ-SYN-065
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-001
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25

### REQ-LIB-042 – Named attributes of a part value
- Level: high   Subject: LanguageLib
- Group: Connecting vocabulary
- Text: When an instance of a part class is asked for a name that its class annotates without a value, the LanguageLib shall return a placeholder that keeps the instance and the name.
- Rationale: So that `motor.speed` works with `motor: Motor = Motor()`; an unknown name still raises. A name with a value gives that value, as in Python. The overlay can later write a connection that code built (`ideas/overlay-notes.md`).
- Parent: REQ-SYN-073
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-009
- Binding: fixed
- Status: Approved
- History: draft of 2026-12-25, Plan of G-CONNECT.VALUE; Approved in batch in Emacs on 2026-12-25; text changed by A-85

### REQ-LIB-036 – Requirement mark on functions
- Level: high   Subject: LanguageLib
- Group: Demand vocabulary
- Text: The LanguageLib shall provide `requirement(id=...)` for a function as well as for a class, returning it unchanged with its type.
- Rationale: Today mypy rejects it on a function (probe 2026-12-23, `type-var`). The decorator never changes what a function returns.
- Parent: REQ-SYN-043
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-LIB-037 – Unsafe mark in the library
- Level: high   Subject: LanguageLib
- Group: Demand vocabulary
- Text: The LanguageLib shall provide the decorator `unsafe`, returning the function unchanged with its type.
- Rationale: IF-001. Example: `@unsafe def half(x: float) -> float:`.
- Parent: REQ-SYN-062
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-LIB-038 – Demand forms pass the checks
- Level: high   Subject: LanguageLib
- Group: Demand vocabulary
- Text: The LanguageLib shall let a model that uses the forms of SYN-043 to SYN-046 pass strict mypy and ruff.
- Rationale: A programmer's usual editor and style checks must accept what the language asks them to write.
- Parent: REQ-SYN-043
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-LIB-039 – Misspelt name found by the type check
- Level: high   Subject: LanguageLib
- Group: Demand vocabulary
- Text: The LanguageLib shall let strict mypy report a member that the part does not have when a demand uses it.
- Rationale: OC-5 of G-BEHAVIOR.DEMAND: found without the translator. Example: `c.limt` for `c.limit` (probe 2026-12-23: found in the long form).
- Parent: REQ-SYN-044
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-LIB-040 – Limits in the library
- Level: high   Subject: LanguageLib
- Group: Demand vocabulary
- Text: The LanguageLib shall provide a function `limits` with the optional keyword arguments `max_parts` and `recursion`, both whole numbers.
- Rationale: Editors and mypy find a misspelt setting without the translator (FR-1).
- Parent: REQ-SYN-064
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-LIB-040
- Binding: fixed
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun)

### REQ-LIB-043 – Names for relations
- Level: high   Subject: LanguageLib
- Group: Connecting vocabulary
- Text: The LanguageLib shall provide `assert_constraint` and `Expression` such that the example of TC-CON-031 runs in Python and gets no report from ruff, mypy --strict, pyright and ty.
- Rationale: OC-5.
- Parent: REQ-SYN-076
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-031
- Binding: fixed
- Status: Approved
- History: new by A-88, 2026-12-27; Approved in batch in Emacs on 2026-12-27

### REQ-LIB-044 – Connection base class
- Level: high   Subject: LanguageLib
- Group: Vocabulary of flows and links
- Text: The LanguageLib shall provide the class Connection, whose subclasses take their ends as keyword arguments that the type checkers check against the annotated ends.
- Rationale: With `typing.dataclass_transform`: mypy, pyright and ty then report an unknown, missing or ill-typed end (tried 2026-12-28).
- Parent: REQ-SYN-084, REQ-SYN-085
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-050, TC-CON-052
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-LIB-045 – Interface as a base class
- Level: high   Subject: LanguageLib
- Group: Vocabulary of flows and links
- Text: The LanguageLib shall let a subclass of Interface take its ends as keyword arguments that the type checkers check against the annotated ends.
- Rationale: As REQ-LIB-044. `connect` still returns `Interface()` without ends.
- Parent: REQ-SYN-087, REQ-SYN-088
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-050, TC-CON-052
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-LIB-046 – Directed attribute is its value type
- Level: high   Subject: LanguageLib
- Group: Vocabulary of flows and links
- Text: The LanguageLib shall make Param[D, T] the type T for a type checker.
- Rationale: Question 7 (maldun, 2026-12-28): a formula with `motor.torque` passes the checkers; action parameters keep their form (REQ-LIB-019).
- Parent: REQ-SYN-080, REQ-SYN-081
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-051
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

### REQ-LIB-047 – Arrow between ports
- Level: high   Subject: LanguageLib
- Group: Vocabulary of flows and links
- Text: The LanguageLib shall give a port of a part value the operator >> with a port as its right side, returning an Interface, for Python and for the type checkers.
- Rationale: Example: `motor.shaft >> gearbox.shaft` with `motor: DrivingMotor = DrivingMotor()`.
- Parent: REQ-SYN-086
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-CON-050, TC-CON-051
- Status: Draft
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-LIB-001 | high | REQ-STR-004 | LanguageLib | – | – | TC-LIB-001 | Draft |
| REQ-LIB-002 | high | REQ-STR-006 | LanguageLib | – | – | TC-LIB-002 | Draft |
| REQ-LIB-003 | high | REQ-SYN-007 | LanguageLib | – | – | TC-LIB-003 | Draft |
| REQ-LIB-004 | high | REQ-SYN-007 | LanguageLib | – | – | TC-LIB-004 | Draft |
| REQ-LIB-005 | high | REQ-SYN-010 | LanguageLib | – | – | TC-LIB-005 | Draft |
| REQ-LIB-006 | high | REQ-REP-002 | LanguageLib | – | – | TC-LIB-006 | Draft |
| REQ-LIB-007 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-007 | Draft |
| REQ-LIB-008 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-008 | Draft |
| REQ-LIB-009 | high | REQ-RQT-001 | LanguageLib | – | – | TC-LIB-009 | Draft |
| REQ-LIB-010 | high | REQ-SYN-008 | LanguageLib | – | – | TC-LIB-010 | Draft |
| REQ-LIB-011 | high | REQ-SYN-011 | LanguageLib | – | – | TC-LIB-011 | Draft |
| REQ-LIB-012 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-012 | Draft |
| REQ-LIB-013 | high | REQ-SYN-012 | LanguageLib | – | – | TC-LIB-013 | Draft |
| REQ-LIB-014 | high | REQ-SYN-013 | LanguageLib | – | – | TC-LIB-014 | Draft |
| REQ-LIB-015 | high | REQ-SYN-014 | LanguageLib | – | – | TC-LIB-015 | Draft |
| REQ-LIB-016 | high | REQ-SYN-016 | LanguageLib | – | – | TC-LIB-016 | Draft |
| REQ-LIB-017 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-017 | Draft |
| REQ-LIB-018 | high | REQ-SYN-017 | LanguageLib | – | – | TC-LIB-018 | Draft |
| REQ-LIB-019 | high | REQ-SYN-019 | LanguageLib | – | – | TC-LIB-019 | Draft |
| REQ-LIB-020 | high | REQ-SYN-020, REQ-SYN-021, REQ-SYN-022 | LanguageLib | – | – | TC-LIB-020 | Draft |
| REQ-LIB-021 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-021 | Draft |
| REQ-LIB-022 | high | REQ-SYN-006 | LanguageLib | – | – | TC-LIB-022 | Draft |
| REQ-LIB-023 | high | REQ-BEH-003, REQ-BEH-004, REQ-BEH-005 | LanguageLib | – | – | TC-LIB-023 | Draft |
| REQ-LIB-024 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-024 | Draft |
| REQ-LIB-025 | high | REQ-SYN-024, REQ-SYN-027 | LanguageLib | – | – | TC-LIB-025 | Draft |
| REQ-LIB-026 | high | REQ-SYN-025 | LanguageLib | – | – | TC-LIB-026 | Draft |
| REQ-LIB-027 | high | REQ-SYN-028, REQ-SYN-029 | LanguageLib | – | – | TC-LIB-027 | Draft |
| REQ-LIB-028 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-028 | Draft |
| REQ-LIB-029 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-029 | Draft |
| REQ-LIB-030 | high | REQ-SYN-030, REQ-SYN-031 | LanguageLib | – | – | TC-LIB-030 | Draft |
| REQ-LIB-031 | high | REQ-SYN-033 | LanguageLib | – | – | TC-LIB-031 | Draft |
| REQ-LIB-032 | high | REQ-SYN-032, REQ-SYN-036, REQ-SYN-037 | LanguageLib | – | – | TC-LIB-032 | Draft |
| REQ-LIB-033 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-033 | Draft |
| REQ-LIB-034 | high | REQ-SYN-038, REQ-SYN-039, REQ-SYN-040, REQ-SYN-041, REQ-SYN-042 | LanguageLib | – | – | TC-LIB-034 | Draft |
| REQ-LIB-035 | high | REQ-SYN-003 | LanguageLib | – | – | TC-LIB-035 | Draft |
| REQ-LIB-036 | high | REQ-SYN-043 | LanguageLib | – | – | – | Approved |
| REQ-LIB-037 | high | REQ-SYN-062 | LanguageLib | – | – | – | Approved |
| REQ-LIB-038 | high | REQ-SYN-043 | LanguageLib | – | – | – | Approved |
| REQ-LIB-039 | high | REQ-SYN-044 | LanguageLib | – | – | – | Approved |
| REQ-LIB-040 | high | REQ-SYN-064 | LanguageLib | – | – | TC-LIB-040 | Approved |

### IF-001 – Model vocabulary interface
- Level: high   Subject: LanguageLib
- Group: Interface contracts
- Text: The LanguageLib shall provide the names Part, Port, Requirement, StateMachine, implies and always for import from the package snakeoil.
- Rationale: Contract between the language library, the reader and the model author (IF-001). The stand-in offers these names and checks nothing. Example: `from snakeoil import Part, Port`.
- Parent: REQ-SYN-001
- Priority: Must
- Verification method: Test
- Acceptance criterion: the contract suite passes against the stand-in and against the real provider
- Verified by: TC-IFC-001
- Status: Approved
- History: A-23 proposed 2026-12-05; A-23 Approved by maldun 2026-12-05, executed by agent at their request
