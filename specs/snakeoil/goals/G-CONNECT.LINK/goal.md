# Goal G-CONNECT.LINK – Values are passed on or linked

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONNECT
- Statement: A person states in the model that a value is passed from one part to another, or that two values are linked, also by a kind of link or of interface they defined themselves.
- Exit criterion: OC-1 to OC-7 hold for variants 4 to 9 of the sketch; VAL-007 (proposed in Plan, 2026-12-28; for maldun to sign).
- Supervision: supervised
- Accepted by:
- Line of work: goal/connect.link
- Subgoals: –
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-25
- Note (2026-12-24): variants 4 (directed flow), 5 (flow without directions), 6 (plain connection), 7 (connection with a definition of its own) and 8 (arrow between ports) of `ideas/attribute_connections_sketch.pyoil`. Open questions: `goals/G-CONNECT/goal.md`.
- Decided (maldun, 2026-12-25; questions 2 to 4, 6 and 7 of `goals/G-CONNECT/goal.md`): the self-defined link derives from `Connection`; types that do not fit are an error; a flow without directions is translated with a warning; an arrow between ports that both send and receive is an error that names `connect(a, b)`; whether a formula may use a directed attribute is settled in Plan.
- Starts after G-CONNECT.VALUE (proposed): the way to name a value is settled there.
- **Change (2026-12-25, agreed by maldun):** `interface def` is added as variant 9, drafted by the agent. It changes the Statement, the Exit criterion, OC-7, the FR-3 row and the Parts row. In it: a definition with two named port ends, and its use. Not in it: attributes, constraints and flows inside the definition. The pinned pilot accepts the SysML of the sketch (tried 2026-12-25); directions and types at the ends are for the translator to check, as for `connect`. Open for Plan: `Interface` is today the result of `connect` in the library.

- Decided (maldun, 2026-12-28, chat, Plan; recorded by the agent): question 7: a directed attribute is a plain value for the type checkers (`Param[D, T]` is T), so every formula may use it; a flow between values is written `flow(source, target)`, its direction read from the declarations; `>>` stays only between ports. Tried before the decision with ruff, mypy --strict, pyright, ty and Python (scratch, not kept): with `Param` as a class the arrow works, but a method with `self` and a typed requirement function that compare a directed attribute fail in the three type checkers. A flow with only one directed end is translated with a warning, as one without a direction. The validation criterion is a new VAL-007 in the shape of VAL-005. A definition of a connection or interface has exactly two ends; others are "not supported yet".
- Question 10 (OC-5): nothing new: with the values of HR-007 (`motor: Motor = Motor()`) all variants 4 to 9 pass the four checkers without `noqa` (tried 2026-12-28).
- `Interface` (open point of the change of 2026-12-25): a model derives its interface definitions from `Interface`; `connect` still returns a plain `Interface()`. Both `Connection` and `Interface` let the type checkers check the ends of a call (`typing.dataclass_transform`).
- Note (2026-12-28): variant 4 of the sketch changes its spelling from `motor.torque >> gearbox.input_torque` to `flow(motor.torque, gearbox.input_torque)` (question 7); T-104 updates `ideas/attribute_connections_sketch.pyoil`. OC-1 is unchanged: it says what is stated, not how.
- Implement starts after G-REDEFINE (`goal/redefine`) is merged into `main`; it changes `vocabulary.py`, `writer/structure.py` and `support/`.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a motor that gives a torque and a gearbox that takes one, when a person states that it is passed on, then the result has both directions and the flow from the motor to the gearbox | FR-2, FR-3 |
| OC-2 | Given two values without a direction, when a person states a flow between them, then the result has the flow and the person is told that the direction is missing | FR-3, FR-13 |
| OC-3 | Given two values, when a person links them, plainly or by a kind of link defined in the model with named ends, then the result has the link, its kind and which value is at which end, and does not claim that the values are equal | FR-2, FR-3 |
| OC-4 | Given each of these faults in turn (an arrow or a flow against the directions, an arrow between ports that both send and receive, an end that does not exist, a named end left out or given twice, types that do not fit), when translated, then the run stops, names the place and the reason, and writes nothing | FR-13, NFR-3 |
| OC-5 | Given the model of each variant, when it is opened in an ordinary editor, checked for style and types, and run as an ordinary program, then none of them reports an error | FR-1, FR-24 |
| OC-6 | Given two parts with matching ports, when a person draws an arrow from the sending to the receiving port, then the result is the same as with the longer form that exists today | FR-2, FR-3 |
| OC-7 | Given two parts with matching ports, when a person defines a kind of interface with two named port ends in the model and uses it between them, then the result has that definition and an interface of that kind, with which port is at which end | FR-2, FR-3 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference check of G-MVP | real |  |
| G-CONNECT.VALUE | real (closed, on `main`) | How a value of a part is named and looked up; REQ-SYN-067, 068, 070, REQ-DGN-031 to 033 are reused, not redefined |
| G-REDEFINE | in Implement, not merged | Changes `vocabulary.py`, `writer/structure.py`, `writer/hiding.py`, `support/`; merged before T-95 |
| HR-022 to HR-029 | Draft | `high-level-spec.md`, for maldun's approval |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Flows (4, 5) and links (6, 7) apart | keep together | maldun: one subgoal for the rest; small forms that share the ends | 2026-12-24 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Frozen at G-CONNECT |
| FR-2 | in | Frozen at G-CONNECT |
| FR-3 | in | Frozen at G-CONNECT; here: flows and links between values, directed attributes, arrow between ports; interface definitions with port ends |
| FR-4 | out | Not touched by this goal; unchanged |
| FR-5 | out | Not touched by this goal; unchanged |
| FR-6 | out | Not touched by this goal; unchanged |
| FR-7 | out | Not touched by this goal; unchanged |
| FR-8 | out | Not touched by this goal; unchanged |
| FR-9 | out | Not touched by this goal; unchanged |
| FR-10 | out | Not touched by this goal; unchanged |
| FR-11 | out | Not touched by this goal; unchanged |
| FR-12 | out | Not touched by this goal; unchanged |
| FR-13 | in | Frozen at G-CONNECT |
| FR-14 | out | Belongs to G-IMPORT |
| FR-15 | out | Not touched by this goal; unchanged |
| FR-16 | out | Not touched by this goal; unchanged |
| FR-17 | out | Not touched by this goal; unchanged |
| FR-18 | out | Not touched by this goal; unchanged |
| FR-19 | out | Not touched by this goal; unchanged |
| FR-20 | out | Not touched by this goal; unchanged |
| FR-21 | out | Belongs to G-BEHAVIOR.UNSAFE |
| FR-22 | out | Belongs to G-IMPORT.PROMISE |
| FR-23 | out | Not touched by this goal; unchanged |
| FR-24 | in | Frozen at G-CONNECT; partly, as there |
| FR-25 | out | Not touched by this goal; unchanged |
| FR-26 | out | Not touched by this goal; unchanged |
| FR-27 | out | Not touched by this goal; unchanged |
| FR-28 | out | Belongs to G-CHECK |
| NFR-1 | out | Not touched by this goal; unchanged |
| NFR-2 | out | Not touched by this goal; unchanged |
| NFR-3 | in | Frozen at G-CONNECT |
| NFR-4 | out | Not touched by this goal; unchanged |
| NFR-5 | out | Not touched by this goal; unchanged |
| NFR-6 | out | Not touched by this goal; unchanged |
| NFR-7 | out | Not touched by this goal; unchanged |
| NFR-8 | out | Not touched by this goal; unchanged |
| NFR-9 | out | Not touched by this goal; unchanged |
| NFR-10 | out | Belongs to G-CONCEPT.SPLIT |
| NFR-11 | out | Belongs to G-CONCEPT.PROOF |
| NFR-13 | out | Belongs to G-OVERLAY |
| NFR-14 | out | Belongs to G-CHECK |
| STAB-1 | out | Not touched by this goal; unchanged |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Vocabulary, structure reader, model, structure writer | real | New: directed attribute, flow and connection between values, definition of a connection; definition of an interface |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | done | Scope given by G-CONNECT; sketch, variants 4 to 8; closed by maldun in the chat, 2026-12-25 |
| Plan | in progress | Plan package drafted 2026-12-28: HR-022 to 029, requirements (groups 36 to 40 and the node groups of LINK), TC-CON-041 to 069, TR-CON-015 to 025 and the red tests staged in `staging/connect-link/`, A-99, `plan.md` T-95 to T-104; open items in `plan.md`, "Open before the plan gate" |
| Implement | open |  |
| Verify | open |  |
| Commit | open |  |
| Deploy | open |  |
| Validate | open |  |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
