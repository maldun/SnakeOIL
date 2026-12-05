# Requirements: Behavior reader N-2.3 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- A-23, proposed 2026-12-05: the node's requirements, moved from the structure node. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | State machine reading | State machine elements read from the syntax tree | REQ-SRD-047, REQ-SRD-048, REQ-SRD-049, REQ-SRD-050, REQ-SRD-051 |
| 2 | State machine problems | Problems found while reading state machines | REQ-SRD-052, REQ-SRD-053, REQ-SRD-054, REQ-SRD-055, REQ-SRD-056, REQ-SRD-057, REQ-SRD-058 |

## Requirements

### REQ-SRD-047 – State machine classes
- Level: low   Subject: BehaviorReader
- Group: State machine reading
- Text: The BehaviorReader shall read a module-level class with the single base StateMachine as a state machine with its name, its line and its subject, the part class named by the class attribute `subject`.
- Rationale: Example: `class GameFlow(StateMachine): subject = SnakeGame`. The subject becomes `ref snakeGame : SnakeGame;` (A-16).
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-047
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved confirmed in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-048 – States and the initial state
- Level: low   Subject: BehaviorReader
- Group: State machine reading
- Text: The BehaviorReader shall read each nested class with the single base State as a state of the machine in source order, and the state with the class attribute `initial = True` as the initial state.
- Rationale: Example: `class Idle(State): initial = True`. The annotated form `initial: bool = True` is read the same way (A-17, F-3).
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-048, TC-SRD-058
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-049 – Entry and exit actions
- Level: low   Subject: BehaviorReader
- Group: State machine reading
- Text: The BehaviorReader shall read each method of a state decorated with on_entry or on_exit as an entry action or an exit action with its name, in source order, and keep the source text of its body.
- Rationale: The SysML result holds the name and the body as a comment (REQ-BEH-003). The body is never executed (DR-5). The body is kept as unparsed text, formatting normalized (A-17, F-4); a second action of a kind is an error (REQ-SRD-057).
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-049
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-050 – Transitions
- Level: low   Subject: BehaviorReader
- Group: State machine reading
- Text: The BehaviorReader shall read each method of a machine decorated with transition(source, target) as a transition with the name of the method, its source state, its target state and its line.
- Rationale: Example: `@transition(Idle, Running) def begin(g): ...` gives the transition `begin` from `Idle` to `Running`. The name comes from the method (design sheet point 4).
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-050
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-051 – Guards and triggers
- Level: low   Subject: BehaviorReader
- Group: State machine reading
- Text: The BehaviorReader shall read the single return expression of a transition method, and the lambda given as trigger, with the constraint expression subset, the first parameter standing for the subject, and hand both as guard and trigger of the transition.
- Rationale: REQ-BEH-005: both are joined with `and` by the writer. The function is the guard, the lambda an optional trigger (decision of maldun 2026-11-28). Example: `g.key_in == "space"` is the feature path `keyIn` of the subject.
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-051
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-052 – Missing or wrong subject
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If a state machine has no class attribute `subject` or its subject is not a part class of the model, then the BehaviorReader shall report an error with the name of the machine and its line.
- Rationale: Without a subject there is nothing the guards can read (A-16).
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-052
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-053 – Not exactly one initial state
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If a state machine has no initial state or more than one, then the BehaviorReader shall report an error naming the machine and, for more than one, the states.
- Rationale: REQ-BEH-002 needs one target for `entry; then ...;`. Decision proposed 2026-11-28: no initial state is an error too (to be confirmed by maldun).
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-053
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-054 – Unknown source or target
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If the source or the target of a transition is not a state of its own machine, then the BehaviorReader shall report an error naming the transition and the state, with the line of the transition.
- Rationale: Example: `@transition(Idle, Elsewhere)` with `Elsewhere` defined in another machine.
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-054
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-055 – Guard outside the subset or off the subject
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If the body of a transition method is not a single return of an expression of the constraint expression subset, or a feature path of a guard or trigger does not start at the first parameter with a feature of the subject, then the BehaviorReader shall report an error naming the transition and the construct, with its line.
- Rationale: REQ-BEH-006 as amended by A-16: every feature path starts at the subject. Same subset as for requirement constraints (OQ-9), so no locals and no calls.
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-055
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-056 – Malformed state machine class
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If a class has StateMachine and another base, a nested class of a machine is no State, a state class has another base or a name used twice in the machine, or a decorator has the wrong arguments, then the BehaviorReader shall report an error with the name and the line.
- Rationale: Same rule as REQ-SRD-039 and REQ-SRD-041 for actions: nothing is dropped silently.
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-056
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-057 – Second entry or exit action
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If a state has more than one entry action or more than one exit action, then the BehaviorReader shall report an error naming the second one and its line.
- Rationale: The pilot rejects a state with more than one entry action ("at most one entry action"); verification finding F-2 of slice 6 (A-17). The first action of each kind is kept.
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-057
- Status: Approved
- History: slice 6 verification finding, 2026-11-28 (A-17); Approved confirmed in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)

### REQ-SRD-058 – Constructs that would be lost
- Level: low   Subject: BehaviorReader
- Group: State machine problems
- Text: If a method has more than one transition decorator, an async method has a decorator of the language, a method of the machine has an entry or exit decorator, or a machine gives its subject more than once, then the BehaviorReader shall report an error with the name and the line.
- Rationale: Same rule as REQ-SRD-056: nothing is dropped silently (verification finding F-3 of slice 6, A-17). For a repeated subject the first one is used.
- Parent: REQ-RDR-013
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SRD-058
- Status: Approved
- History: slice 6 verification finding, 2026-11-28 (A-17); Approved confirmed in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-2.1, subject BehaviorReader (was Approved)
