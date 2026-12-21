# Requirements: Behavior writer N-3.3 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline

<!-- A-23, proposed 2026-12-05: the node's requirements, moved from the structure node. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | State machine elements | State machine elements written as SysML | REQ-SWR-030, REQ-SWR-031, REQ-SWR-032, REQ-SWR-033 |
| 2 | State machine layout and problems | Order and name collisions for state machines | REQ-SWR-034, REQ-SWR-035, REQ-SWR-036 |

## Requirements

### REQ-SWR-030 – State definitions
- Level: low   Subject: BehaviorWriter
- Group: State machine elements
- Text: The BehaviorWriter shall write each state machine as a state definition with the name of the class, containing the reference `ref _<Part> : <Part>;` named with a leading underscore and the class name of the subject.
- Rationale: REQ-BEH-001, REQ-BEH-006 (A-16, A-58). Example: `state def GameFlow { ref _SnakeGame : SnakeGame; ... }`. Pilot spike 2026-11-28; the pilot accepts the name with the underscore (A-58, dry run).
- Parent: REQ-WRT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-034
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved); A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-031 – States and the entry transition
- Level: low   Subject: BehaviorWriter
- Group: State machine elements
- Text: The BehaviorWriter shall write each state as `state <name>;` or as a state with a body when it has actions, and the initial state as the target `entry; then <name>;` before the states.
- Rationale: REQ-BEH-001, REQ-BEH-002. Round 03: `entry; then idle;` accepted.
- Parent: REQ-WRT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-035
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved)

### REQ-SWR-032 – Entry and exit actions
- Level: low   Subject: BehaviorWriter
- Group: State machine elements
- Text: The BehaviorWriter shall write an entry action as `entry action <name>;` and an exit action as `exit action <name>;` in the body of its state, each with the source text of the Python body as a comment.
- Rationale: REQ-BEH-003: the SysML result holds the name only; real action bodies come in a later goal.
- Parent: REQ-WRT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-036
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved)

### REQ-SWR-033 – Transitions with conditions
- Level: low   Subject: BehaviorWriter
- Group: State machine elements
- Text: The BehaviorWriter shall write a transition as `transition <name> first <source> if <condition> then <target>;`, the condition being the trigger and the guard joined with `and` when both exist and the one that exists otherwise, with the feature paths written from the reference to the subject.
- Rationale: REQ-BEH-004, REQ-BEH-005. Example: `transition begin first idle if snakeGame.keyIn == "space" then running;`. The condition uses the expression writer of the requirements (minimal parentheses, REQ-SWR precedence rules).
- Parent: REQ-WRT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-037
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved)

### REQ-SWR-034 – Order of state definitions
- Level: low   Subject: BehaviorWriter
- Group: State machine layout and problems
- Text: The BehaviorWriter shall write the state definitions after the part definitions, in source order.
- Rationale: A state definition refers to a part, so the part comes first; keeps the output the same for the same model (REQ-WRT-002). Extends REQ-SWR-021 and REQ-SWR-028.
- Parent: REQ-WRT-002
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-SWR-038
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved)

### REQ-SWR-035 – Names in state machines
- Level: low   Subject: BehaviorWriter
- Group: State machine layout and problems
- Text: If two members of one state machine (states, transitions, the subject reference), or a state definition and another definition of the package, get the same name, then the BehaviorWriter shall report an error naming both, and a name that is a reserved word shall be written as in REQ-SWR-013 and give the warning of REQ-SWR-012.
- Rationale: Applies REQ-SWR-012 to REQ-SWR-015 to state machines. Example: a transition named `start` clashes with an inherited name (round 03), `begin` does not.
- Parent: REQ-SWR-015, REQ-WRT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SWR-039
- Status: Approved
- History: slice 6 draft, 2026-11-28; Approved in batch in Emacs on 2026-11-28; A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved); A-23 proposed 2026-12-05: parent REQ-WRT-008 added (one level up); A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-SWR-036 – Subject reference
- Level: low   Subject: BehaviorWriter
- Group: State machine layout and problems
- Text: The BehaviorWriter shall name the reference to the subject of a machine with a leading underscore and the class name of the subject.
- Rationale: A-58. The pilot rejects a reference with the name of its type (`ref gadget : gadget;`, F-1 of slice 6, A-17); the underscore means that this never happens, so the error case of A-17 is gone. Example: `class gadget(Part)` gives `ref _gadget : gadget;`.
- Parent: REQ-SWR-015, REQ-WRT-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Frozen: G-MVP
- Verified by: TC-SWR-040
- Status: Approved
- History: slice 6 verification finding, 2026-11-28 (A-17); A-23 proposed 2026-12-05: moved from N-3.1, subject BehaviorWriter (was Approved); A-23 proposed 2026-12-05: parent REQ-WRT-008 added (one level up); Approved in batch in Emacs on 2026-12-05; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)
