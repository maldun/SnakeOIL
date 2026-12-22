# Draft: the settled forms of rules as requirements

Sign with: M-x requirement-sign

Status: Draft

Written by the agent on 2026-12-22 at maldun's request. This file changes nothing: no approved
requirement, no check, no code. It turns what was settled on the alarm clock
(`ideas/alarm-clock-gaps.md`, gaps 11 to 20) into 33 draft requirements (REQ-DGN-017 was added after the signature) at the level of the whole system.
The forms were settled with maldun; proposals of the agent are the sentences, the SysML forms, the groups,
REQ-SYN-049 (from maldun's own model), REQ-SYN-053 and the errors REQ-DGN-009 to 012, 015 and 016.

## 1. Three groups
| Group | Requirements | Needs | Suggestion |
|---|---|---|---|
| A. Requirement forms | 17 | No states or events: usable for rules about parts at once | Build first |
| B. Rules about a machine | 14 | `on`, `after`, effects, durations, fixed choices (G-BEHAVIOR.EFFECT and EVENT) | After EVENT |
| C. Overlay | 2 | The overlay (G-OVERLAY.PLAIN) | With G-OVERLAY.PLAIN |

Core or overlay: the core reads the forms of A and B itself. They are plain text to be read, nothing has to run
(FR-27), and a model written by hand stays a plain model. Only C needs the overlay.

Out of this draft: proving the rules (G-CHECK; the trial is `prototype/proof/`), example runs
(G-BEHAVIOR.RUNS), and two sentences without a form yet: "only at the start" and "the same as before the step".

## 2. Group A: requirement forms

### REQ-SYN-043 – Requirement as a function
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read a top-level function decorated with `requirement(id=...)` as a requirement whose subject is the type of its only parameter.
- Rationale: Short form for simple requirements (gap 14). Example: `@requirement(id="R1") def positive(c: Clock) -> bool: return c.limit > 0.0`. The name of the function is the name of the requirement, its docstring is the prose.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-044 – Constraint method with self
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read `def constraint(self, u: T) -> bool` of a requirement class as its constraint, where u is the subject of type T and self is the requirement.
- Rationale: Form for larger requirements (gap 15). The base class stays free for SYN-046, and it is always visible whose value is meant.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-045 – Values of a requirement
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read an assignment in a requirement class, other than subject and constraint, as a value of the requirement that its constraint reaches as `self.<name>`.
- Rationale: Example: `longest = 60.0`, used as `u.elapsed <= self.longest`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-046 – Version of a requirement
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read a requirement class derived from another requirement class as a specialization that keeps the constraint and every value not given anew.
- Rationale: Example: `class Short(Long): longest = 5.0`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-047 – Assert as a demand
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read each assert statement in a constraint function as a condition that holds whenever the conditions of the if statements around it hold.
- Rationale: `if a: assert b` means `implies(a, b)`; under `else` the condition of the `if` counts as false (gap 18). Decided by maldun as the readable form.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-048 – Conditional expression
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read `b if a else c` in a constraint as: b where a holds, and c otherwise.
- Rationale: `b if a else True` is the one-line form of `implies(a, b)`.
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-049 – Named values in a constraint function
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall accept assignments to new local names before the first other statement of a constraint function and read each name as the assigned expression.
- Rationale: Example: `is_closed: Status = Status.CLOSED`, as maldun wrote in REQ-AC-002. Assigning a name twice is refused (DGN-009).
- Parent: FR-4, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-050 – Always is understood
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall read a constraint without `always` as a condition that holds at every moment.
- Rationale: Decided by maldun. `always(p)` stays allowed and means the same (REQ-SYN-011, REQ-LIB-011). The result does not change: the comment of REQ-RQT-005 is still written only where the model says `always`.
- Parent: FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-RQT-006 – One constraint for each assert
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall write each assert statement of a constraint function as a require constraint of its own.
- Rationale: A checker can then name the demand that fails. Pilot: accepted.
- Parent: FR-4, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-RQT-007 – Conditional expression in SysML
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall write `b if a else c` as the SysML conditional expression `if a ? b else c`.
- Rationale: Pilot: accepted.
- Parent: FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-RQT-008 – Values and versions in SysML
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: The SnakeOILSystem shall write a value of a requirement as an attribute with a default value, and a version of a requirement as a specialization that redefines the values given anew.
- Rationale: `attribute longest : Real default = 60.0;`, then `attribute :>> longest = 5.0;`. Pilot: with `=` instead of `default =` the version is refused ("Cannot override a binding feature value").
- Parent: FR-2, NFR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-008 – Missing return True
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: If a constraint function with assert statements does not end with `return True` outside every if statement, then the SnakeOILSystem shall report an error naming the function and its line.
- Rationale: Decided by maldun: the author writes it, nothing supplies it. The decorator changes nothing about the function.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-009 – Other statement in a constraint function
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: If a constraint function holds a statement outside the forms of SYN-047 to SYN-049 and a final return, then the SnakeOILSystem shall report an error naming the statement and its line.
- Rationale: Among them: a forgotten `assert`, a loop, a name assigned twice, a `return` inside an `if`.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-010 – Constraint that demands nothing
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: If a constraint function demands nothing, or an assert statement tests a tuple, then the SnakeOILSystem shall report an error naming the line.
- Rationale: `assert (a, b)` is always true in Python. `return True` alone demands nothing.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-011 – Two different subjects
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: If a requirement class names a subject and the parameter of its constraint has another type, then the SnakeOILSystem shall report an error naming both.
- Rationale: With SYN-044 the line `subject = ...` is no longer needed; if it is there, it has to agree.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-012 – Unknown value of a requirement
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: If a constraint uses `self.<name>` and neither the requirement nor a requirement it derives from has that value, then the SnakeOILSystem shall report an error naming the name and the line.
- Rationale: Example: `self.limt`.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-017 – Requirement that can be False by its text
- Level: top   Subject: SnakeOILSystem
- Group: Requirement forms
- Text: If a constraint has the constant False as one of its possible results, then the SnakeOILSystem shall warn that the requirement fails in this case, naming the requirement and the line.
- Rationale: Wish of maldun after the signature of this draft (decision 3, made general): a hint to check whether it is meant. Examples: `b if a else False`, which means `a and b`; `return False`; `assert False` under an `if`. An ordinary comparison such as `c.limit > 0.0` gives no warning, although it can be false.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent at maldun's wish, after the draft was signed; maldun confirmed in chat that only a written `False` counts

## 3. Group B: rules about a machine

### REQ-SYN-051 – Machine as the subject
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall accept a state machine as the subject of a requirement and read `u.subject` as the part of that machine.
- Rationale: Today only a part can be the subject (REQ-RQR-002). Pilot: accepted.
- Parent: FR-4, FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-052 – Active state
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read `u.state is Usage.Idle` as the condition that the machine is in that state.
- Rationale: `==` means the same.
- Parent: FR-4, FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-053 – Time in the state
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read `u.elapsed` as the time since the machine entered its active state.
- Rationale: Needs the durations of G-BEHAVIOR.EVENT (gap 3). A step from a state to itself starts this time again.
- Parent: FR-4, FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-054 – Current step
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read `u.current_step is Usage.sound` as the condition that this step is about to happen, with all values as they are before its effect.
- Rationale: Gap 19, name decided by maldun. While no step happens the value is `None`.
- Parent: FR-4, FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-055 – Latest step
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read `u.last_step(Usage.start).time` as the value given for time when the step start last happened.
- Rationale: Gap 19, name decided by maldun. Before the first `start` it has no value: decision 4.
- Parent: FR-4, FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-056 – Next state
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read an assert of `u.next_state is B` under `if u.state is A` as: A is left at some time, and the next other state is B.
- Rationale: Normal form for "sooner or later" (gap 20). `in (B, C)` allows each of the states named.
- Parent: FR-4, FR-5, FR-7
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-057 – Leads to
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read `leads_to(a, b)` as: whenever a holds, b holds then or at some later time.
- Rationale: Stays for the cases where the way from a to b does not matter.
- Parent: FR-4, FR-5, FR-7
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-058 – Event without a step
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: The SnakeOILSystem shall read `on(event, A, None)` above a method that holds only a docstring and `pass` as: in state A this event changes nothing.
- Rationale: Gap 12, form decided by maldun. The state stays and its time goes on; `on(event, A, A)` is a step and starts the time again.
- Parent: FR-5
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-RQT-009 – Rule about one state in SysML
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: Where the only condition about the machine in a demand is its active state, the SnakeOILSystem shall write the demand as a requirement on the part that is satisfied inside that state.
- Rationale: `requirement def <'R1'> R { subject ac : AlarmClock; ... }`, `requirement r1 : R;` and `state Idle { satisfy r1 by _AlarmClock; }`: id, prose and data stay real elements. Pilot: accepted. Decision 1.
- Parent: FR-4, FR-2
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-RQT-010 – Rule without a SysML form
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: Where a demand uses the time in the state, a step, the next state or leads_to, the SnakeOILSystem shall write its source text into the requirement as a textual representation in the language SnakeOIL.
- Rationale: `rep language "SnakeOIL" /* ... */` is an element, not a comment. Pilot: accepted, but it does not look inside. Decision 1.
- Parent: FR-4, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-013 – Warning for a rule carried as text
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: When a demand is written as a textual representation, the SnakeOILSystem shall warn that other tools cannot check it, naming the requirement.
- Rationale: Otherwise the result looks more complete than it is.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-014 – Event that a state does not mention
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: If a state neither has a step for an event of its machine nor says that the event changes nothing, then the SnakeOILSystem shall warn, naming the event and the state.
- Rationale: Decided by maldun: not silently. The message shows the form of SYN-058.
- Parent: FR-13, NFR-3
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-015 – Event with and without a step
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: If a state has a step for an event and also says that the event changes nothing, then the SnakeOILSystem shall report an error naming both lines.
- Rationale: The model contradicts itself.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-DGN-016 – Step named through the parameter
- Level: top   Subject: SnakeOILSystem
- Group: Rules about a machine
- Text: If a constraint compares `current_step` with a step reached through the parameter, then the SnakeOILSystem shall report an error that shows the form with the class.
- Rationale: `use.current_step is use.sound` is never true in Python, and neither mypy nor pyright reports it.
- Parent: FR-13
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

## 4. Group C: overlay

### REQ-SYN-059 – Shared rule function
- Level: top   Subject: SnakeOILSystem
- Group: Overlay
- Text: When a constraint calls an undecorated function of the model that only returns an expression, the SnakeOILSystem shall put that expression in the place of the call in the plain model.
- Rationale: Gap 13. Example: `def in_state(u, state, rule): return implies(u.state is state, rule)`. The core still refuses the call.
- Parent: FR-24, FR-4
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

### REQ-SYN-060 – Short names
- Level: top   Subject: SnakeOILSystem
- Group: Overlay
- Text: When a model imports a name of the language under another name, the SnakeOILSystem shall write the original name into the plain model.
- Rationale: Gap 17. Example: `from snakeoil import always as T`. The core still refuses the short name.
- Parent: FR-24, FR-1
- Priority: Must
- Verification method: Test
- Acceptance criterion: a test of this requirement passes on its worked example in the test spec
- Status: Draft
- History: 2026-12-22 drafted by the agent from `ideas/alarm-clock-gaps.md`

## 5. Approved requirements that have to change
Each one needs an amendment in Plan, with its test cases (partly protected).

| Requirement | Says today | Has to say |
|---|---|---|
| REQ-RQR-004 | The constraint is a static method with one return | Also a method with `self`, and the statements of SYN-047 to SYN-049 |
| REQ-RQR-024 | A constraint that is not a static method is an error | Only if it has no `self` either |
| REQ-RQR-023, REQ-RQR-016 | The subject is written `subject = Part` | Or it is the type of the parameter |
| REQ-RQR-035 | Every parameter is annotated with the subject | Except `self` |
| REQ-RQR-002 | The subject is a part | Or a state machine (group B) |
| REQ-SRD-127 | A top-level function that takes a part or a machine is an example run | Except one decorated with `requirement` |

## 6. What was tried
| Tried | Result |
|---|---|
| The forms of A and B and both of C in the proof prototype, for a machine | Read by z3 and TLA+ (`leads_to`, `next_state`: TLA+ decides); the alarm clock uses most of them |
| SysML of RQT-006 to RQT-010, by hand, with the pilot | Accepted; a wrong name in a constraint is refused |
| A value written with `=` and given anew | Refused by the pilot, hence `default =` |

Accepted by the pilot does not mean that the meaning is right: RQT-009 needs a person who knows SysML.
Not settled: a requirement whose demands speak about several states (`if` and `else`) needs one SysML requirement for each state.
Seen on the way: a step called `start` gives a warning, because every SysML state already has a member `start`
(for G-BEHAVIOR.EVENT).

## 7. Decisions (my recommendation first)
1. **Rules about states in SysML.** a) A rule about one state as a requirement satisfied inside that state, the rest as text
   with a warning (recommended). b) All rules about a machine as text: simpler, but then no other tool can check any of them.
2. **Order.** a) Group A now, as a small goal of its own; B after EVENT (recommended). b) All together after EVENT.
3. **`b if a else False`.** a) A warning, because it means `a and b` and is probably a mistake (recommended). b) Nothing.
4. **`last_step` before the first such step.** a) An error in the check if a rule can read it then (recommended).
   b) A start value; the proof prototype uses 0.

Signing below accepts the recommendations; write any other choice behind its number first.

## 8. Where each group is built (agreed by maldun in chat, 2026-12-22, after the signature)
| Requirements | Goal | Why |
|---|---|---|
| Group A: all 17 | G-BEHAVIOR.DEMAND | Needs no states and no events |
| REQ-SYN-058, REQ-DGN-014, REQ-DGN-015 (`None`, events not mentioned) | G-BEHAVIOR.EVENT | Its OC-2 asks for this |
| REQ-SYN-051 to 055, REQ-RQT-009, REQ-RQT-010, REQ-DGN-013, REQ-DGN-016 | G-BEHAVIOR.EVENT | Need its steps and times |
| REQ-SYN-056, REQ-SYN-057 (`next_state`, `leads_to`) | G-CHECK (no goal file yet) | Only text in the result until something checks them |
| Group C: REQ-SYN-059, REQ-SYN-060 | G-OVERLAY.PLAIN | It replaces names already |

This makes decision 2 more exact: group B is built within EVENT and G-CHECK, not in a goal of its own.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-22
