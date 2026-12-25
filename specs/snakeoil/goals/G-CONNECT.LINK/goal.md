# Goal G-CONNECT.LINK – Values are passed on or linked

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONNECT
- Statement: A person states in the model that a value is passed from one part to another, or that two values are linked, also by a kind of link or of interface they defined themselves.
- Exit criterion: OC-1 to OC-7 hold for variants 4 to 9 of the sketch; VAL-nnn to be set in Plan.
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
| G-CONNECT.VALUE | not built | How a value of a part is named and looked up |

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
| Plan | open |  |
| Implement | open |  |
| Verify | open |  |
| Commit | open |  |
| Deploy | open |  |
| Validate | open |  |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
