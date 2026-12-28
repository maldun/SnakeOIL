# Goal G-CONNECT.VALUE – Values are equal or related

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONNECT
- Statement: A person states in the model that two values are equal, that a new value equals an existing one, or that values are related by a formula. A closed, reusable part hands its own port on to a part inside, and its ports can be connected wherever it is used.
- Exit criterion: OC-1 to OC-5 hold for variants 1 to 3 of the sketch, and OC-6 to OC-8 hold; VAL-005 (variant 3 is added when it is planned).
- Supervision: supervised
- Accepted by:
- Line of work: goal/connect.value
- Subgoals: –
- Status: Closed
- History: Agreed confirmed in Emacs on 2026-12-25; Closed at maldun's request on 2026-12-28 (chat; set by the agent)
- Note (2026-12-25): VAL-005 set in the exit criterion (maldun, signed `plan-gate-proposals.md`).
- Note (2026-12-26): VAL-005 is postponed by maldun (in chat; recorded by the agent) until more examples are seen and written and maldun feels at home with the syntax. It has no date, maldun says when; it stays in the exit criterion.
- Note (2026-12-24): variants 1 (binding), 2 (value at the declaration) and 3 (constraint) of `ideas/attribute_connections_sketch.pyoil`. Open questions: `goals/G-CONNECT/goal.md`.
- Note (2026-12-25): a second use of `bind` was found, between ports: a closed, reusable subsystem hands its own port on to a part inside. Findings below. maldun took it into this subgoal on the same day, together with `connect` to a port of a reused part (questions 8 and 9 of `goals/G-CONNECT/goal.md`); the wording of statement, OC-4 and OC-6 to OC-8 is the agent's draft.
- Names (maldun, 2026-12-25): the end of a connection is named by the member (`motor.speed`) or by the class (`Motor.speed`), the class only if one member has that type; the relation is written `assert_constraint(...)`.
- Decided (maldun, 2026-12-25, chat, start of Plan): a member or own port that a connection names has a value of its own class (`motor: Motor = Motor()`); the core demands it, and the overlay is to add a missing one (G-OVERLAY, not part of this goal). OC-5 then holds without an exception. An excerpt of the OMG examples is enough for FR-10. G-BEHAVIOR.DEMAND is merged before variant 3 is planned; variants 1, 2 and the ports are planned now. An own port that is handed on to nothing is not reported. The added fault in OC-4 is the agent's draft.
- Architecture (maldun, 2026-12-25, chat): variant B (`architecture-b.pyoil`): the structure reader takes the connecting forms, in a module of its own (`reader/connections.py`); variant A, a node of its own, is not taken.
- Decided (maldun, 2026-12-25, chat): a declared value may also be a formula (`total: attribute[float] = a + b.mass`, as in `vehicle2` of `Derivation Constraints`). It is planned with `assert_constraint` (variant 3) after G-BEHAVIOR.DEMAND is merged; until then REQ-SYN-066 takes a single value. The scope then has: an amendment of statement and OC-2, requirements, scenarios, and the two `Derivation Constraints` statements of HR-012.
- Decided (maldun, 2026-12-27, chat, Plan of variant 3; recorded by the agent): `assert_constraint` has an optional name (`geared = assert_constraint(...)` or a bare call); its longer form is a method with `self` under `@assert_constraint`. A formula at a declaration may be written with a lambda (tried: Python, mypy, pyright and ty accept it; the plain form `total = chassis + motor.speed` fails in Python, because `chassis` has no value). maldun's wish for the cleaner form is a class `Expression` that holds a formula as an object: `Expression(lambda g: g.chassis + g.motor.speed)`, `Expression("total = chassis + motor.speed")`, or symbols as in SymPy (`x = Expression("x")`, `y = Expression("y")`, `total = x + y`). Decided (maldun, same day): variant 3 takes only the lambda form, `Expression(lambda g: ...)`; the string and symbol forms are an idea (`ideas/formula-expressions-notes.md`).
- Prototype: none was built in Explore and none is planned: the goal is small (agent's proposal).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a motor and a gearbox in one drive, when a person states that the two speeds are equal, then the result says that both have the same value at all times | FR-2, FR-3 |
| OC-2 | Given a drive that shows the speed of its motor, when the shown value is declared as the speed of the motor, or by a formula, then the result has the new value and says that it equals the speed | FR-2, FR-3 |
| OC-3 | Given a drive with a ratio, when a person states the speed of the gearbox as ratio times the speed of the motor, then the result asserts this relation for every such drive, not as a requirement that may be missed | FR-2, FR-3 |
| OC-4 | Given each of these faults in turn (a value or port that does not exist, a text set equal to a number, a part named by its class although two members have that class, a member named in a connection without a value of its own, an own port handed on to a port of another type or of the opposite direction), when translated, then the run stops, names the place and the reason, and writes nothing | FR-13, NFR-3 |
| OC-5 | Given the model of each variant, when it is opened in an ordinary editor, checked for style and types, and run as an ordinary program, then none of them reports an error | FR-1, FR-24 |
| OC-6 | Given a part with a port of its own and a part inside with a matching port, when a person hands the port on, then the result says that both are the same port, and the reference tooling accepts it without an error or a warning | FR-2, FR-3 |
| OC-7 | Given a part that is defined on its own and used twice in one architecture, when a person connects to a port of one of the two, then the result has the connection to exactly that one | FR-2, FR-3 |
| OC-8 | Given the statements of public example models that use these forms, when a person writes them in the language, then the result states the same as the original | FR-10 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference check of G-MVP | real |  |
| G-BEHAVIOR.DEMAND | in Verify, not merged | Form of the relation in OC-3; merged before variant 3 is planned |
| HR-005 to HR-012 | Draft | `high-level-spec.md`, for maldun's approval |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Relation (variant 3) in a subgoal of its own, because it depends on DEMAND | keep together | maldun: the first three belong together; if DEMAND is late, variants 1 and 2 can be built first | 2026-12-24 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Frozen at G-CONNECT |
| FR-2 | in | Frozen at G-CONNECT |
| FR-3 | in | Frozen at G-CONNECT; here: equal and related values, `bind` between ports, `connect` to a port of a reused part |
| FR-4 | out | Not touched by this goal; unchanged |
| FR-5 | out | Not touched by this goal; unchanged |
| FR-6 | out | Not touched by this goal; unchanged |
| FR-7 | out | Not touched by this goal; unchanged |
| FR-8 | out | Not touched by this goal; unchanged |
| FR-9 | out | Not touched by this goal; unchanged |
| FR-10 | in | partly: the statements proposed in `ideas/connect-omg-examples.md`; whether an excerpt is enough is settled in Plan |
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
| Vocabulary, structure reader, model, structure writer | real | New: binding (values and ports), relation; extended: value of an attribute, ends of `connect` |
| Expressions of the requirement reader and writer | real | Used for the relation |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | done | Scope given by G-CONNECT; sketch, variants 1 to 3; closed by maldun in the chat, 2026-12-25 |
| Plan | done | Plan package in `plan.md` (T-64 to T-71), signed by maldun 2026-12-25; variant 3: A-88 and A-89 (T-76 to T-83), signed 2026-12-27 |
| Implement | done | T-64 to T-71, 2026-12-26; variant 3: T-76 to T-83 and the findings of reports 4 and 5, `implementation-log.md`, 2026-12-27 |
| Verify | done | First run of 2026-12-26: not verified (`verification-report-g-connect-value.md`). Second run of 2026-12-26 at `4b69640`: F-1 to F-4 fixed, proposed "verified with accepted deviations" for variants 1, 2 and the ports (`verification-report-g-connect-value-2.md`), verdict approved by maldun 2026-12-26. Variant 3: fourth report (`ac6c247`) not verified; fifth report (`337956d`) "verified with accepted deviations", approved by maldun 2026-12-27. F-35 to F-38 were fixed after it, without an independent check |
| Commit | done | Variants 1, 2 and the ports: merged into `goal/connect` by maldun on 2026-12-26 (fast-forward to `04fe3d3`); `merge_gate.py --allow-local` PASS, approved by maldun; local runs, no CI. Variant 3: merged into `goal/connect` on 2026-12-27 at `59de9b9`, gate PASS (`--allow-local`) approved by maldun; local runs, no CI |
| Deploy | done | Current-state deployment of `1059987` on `main`, no release: `deployment/current-state.md`; both examples translate and the pilot accepts them (2026-12-28). User documentation: the README sections "Connecting values and ports" and "Relations and formulas" |
| Validate | done | User tests suggested in `validation-tests.md`; closed at maldun's request (chat, 2026-12-28; recorded by the agent) without waiting for them. Not validated: VAL-005 is open, postponed by maldun (2026-12-26, note above) |

## Findings: `bind` between ports (2026-12-25)
From a workflow model of maldun's own (another repository); background and all tries in `ideas/subsystem-boundary-notes.md`. `Verifier` must stay a class of its own, so that it can be reused (maldun). Its own ports go to parts inside:

```python
bind(reader, AnalyseWorkflow.pipeline)    # bind reader = AnalyseWorkflow.pipeline;
bind(feedback, Summary.feedback)          # bind feedback = Summary.feedback;
```

What is new compared with variant 1: the ends are ports, and one end is a member of the part itself, not of a part inside.

| Tried (source of `b45229d`, pilot 2026-09.1; `bind` as a stand-in function) | Result |
|---|---|
| Translator, `connect` with an own port as an end | refused, there is no form for it today |
| Pilot, `bind` between ports of the same definition and direction | accepted |
| Pilot, `bind` between ports of opposite direction | accepted **without a warning** |
| Pilot, `bind` between ports of different definitions, also if one carries a type derived from the other's | accepted with a warning ("Bound features should have conforming types") |
| Run as ordinary Python; `mypy --strict` | no error |
| ruff | F821 for the own port (`reader`), as for `motor.speed` |
| pyright | "is unbound" for the own port |

What follows (ports are taken in, maldun, 2026-12-25):
- The translator has to check the direction itself: both ends have the same one (in and in, out and out). This is the opposite of `connect`, where they differ.
- OC-5 ("none of them reports an error") needs the same answer as for `motor.speed`: `# noqa: F821` or another way to name the own port (question 10 of `goals/G-CONNECT/goal.md`; decided 2026-12-25: a value at the declaration).

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
