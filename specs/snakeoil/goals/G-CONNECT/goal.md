# Goal G-CONNECT – Values of parts are connected without ports

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A person connects attributes of parts directly, without defining a port for each, and says which kind of connection is meant: the values are equal or related, a value is passed on, or the two are only linked. A closed, reusable part can hand its own port on to a part inside, and its ports can be connected wherever it is used.
- Exit criterion: OC-1 to OC-5 hold for the nine variants of the sketch, and OC-6 and OC-7 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/connect
- Subgoals: G-CONNECT.VALUE, G-CONNECT.LINK
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-25
- Note (2026-12-24): asked for by maldun, drafted by the agent. The variants and their numbers are those of `ideas/attribute_connections_sketch.pyoil`; what works today is in `ideas/attribute_connections_today.pyoil`. The spellings there are proposals.
- Order (proposed): VALUE first; it settles how a value of a part is named, which LINK uses too.
- Arrow (maldun, 2026-12-24): `a >> b` is used only where there is a direction (ports, directed attributes) and means "goes from out to in"; everything else is written with a word. This adds variant 8, the arrow between ports, to LINK.
- Note (2026-12-25): maldun decided questions 1 to 9 (table at the end). Statement, OC-6, OC-7, split check and FR-3 were widened for the ports of reusable parts (questions 8 and 9) and for the public examples (question 5); the wording is the agent's draft.
- No new top-level item: FR-3 already names attributes, ports and connections.
- **Change (2026-12-25, agreed by maldun):** variant 9, a definition of an interface with named port ends, in G-CONNECT.LINK. The exit criterion counts nine variants.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a motor and a gearbox, when a person states that their speeds are equal, or related by a ratio, then the result says exactly that, and no port had to be defined | FR-2, FR-3 |
| OC-2 | Given the same two parts, when a person states that the torque is passed from one to the other, or that two values are linked, then the result has that connection with its ends and, where stated, its direction and its kind | FR-2, FR-3 |
| OC-3 | Given one model per variant, when the results are given to the reference tooling, then each is accepted without an error or a warning | FR-2 |
| OC-4 | Given each of these faults in turn (an end that does not exist, two ends whose types do not fit, an arrow or a flow against the stated directions), when translated, then the run stops, names the place and the reason, and writes nothing | FR-13, NFR-3 |
| OC-5 | Given the model of each variant, when it is opened in an ordinary editor, checked for style and types, and run as an ordinary program, then none of them reports an error | FR-1, FR-24 |
| OC-6 | Given a part with ports of its own that is defined once and used in two architectures, when it hands a port on to a part inside and each architecture connects to its ports, then the result has all these connections and the part had to be written only once | FR-2, FR-3 |
| OC-7 | Given the statements of public example models that use these forms, when a person writes them in the language, then the result states the same as the original | FR-10 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator and reference check of G-MVP | real | The pinned pilot accepts the SysML text of all eight variants. It also accepts reversed flows and interfaces and out to out without a warning, so the translator has to check directions (tried 2026-12-24) |
| G-BEHAVIOR.DEMAND | in Verify, not merged | It changes how a formal statement is written and read; variant 3 (relation) should use the same form. Merge it first, or agree the form |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Variants 1 to 3 (equal, value at the declaration, relation) and 4 to 8 (flows, links, arrow between ports) | split: VALUE and LINK | maldun: one subgoal for the first three, one for the rest. The first three say something about the values, the others do not say that they are equal | 2026-12-24 |
| Attribute connected to a port | open, not in this goal | Not one of the variants; ports keep the form they have | 2026-12-24 |
| Ports of reusable parts: `bind` between ports, `connect` through a member | keep together, in VALUE | maldun: same word and same SysML `bind`; the way to name an end is settled in VALUE, for values and ports at once | 2026-12-25 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | The new forms stay ordinary Python |
| FR-2 | in |  |
| FR-3 | in | partly: connections between attributes, the arrow between ports, `bind` between ports, and `connect` to a port of a reused part; `connect` between ports as it is today stays valid |
| FR-4 | out | A relation between values is part of the architecture here, not a requirement with an ID |
| FR-5 | out | Flows between actions stay as they are |
| FR-6 | out | Not touched by this goal; unchanged |
| FR-7 | out | Not touched by this goal; unchanged |
| FR-8 | out | Later goal G-REVERSE |
| FR-9 | out | Not touched by this goal; unchanged |
| FR-10 | in | partly: the forms of VALUE; for flows and links between attributes no public example was found (`ideas/connect-omg-examples.md`) |
| FR-11 | out | Not touched by this goal; unchanged |
| FR-12 | out | Not touched by this goal; unchanged |
| FR-13 | in | partly: messages about the new forms |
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
| FR-24 | in | partly: a model with the new forms still runs as ordinary Python |
| FR-25 | out | Not touched by this goal; unchanged |
| FR-26 | out | Not touched by this goal; unchanged |
| FR-27 | out | Not touched by this goal; unchanged |
| FR-28 | out | Belongs to G-CHECK |
| NFR-1 | out | Not touched by this goal; unchanged |
| NFR-2 | out | Not touched by this goal; unchanged |
| NFR-3 | in | partly: wrong use of the new forms |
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
| Vocabulary, structure reader, model, structure writer | real | Extended by both subgoals |
| Reference check | real | Used as it is |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|
| REQ-SYN-067 | G-CONNECT.VALUE, G-CONNECT.LINK | Same way to name an end |
| REQ-SYN-068 | G-CONNECT.VALUE, G-CONNECT.LINK | Same way to name an end |
| REQ-SYN-070 | G-CONNECT.VALUE, G-CONNECT.LINK | Same way to name an end |
| REQ-DGN-031 | G-CONNECT.VALUE, G-CONNECT.LINK | Same way to name an end |
| REQ-DGN-032 | G-CONNECT.VALUE, G-CONNECT.LINK | Same way to name an end |
| REQ-DGN-033 | G-CONNECT.VALUE, G-CONNECT.LINK | Same way to name an end |

The frozen set stays these six (maldun, 2026-12-29, chat, after G-CONNECT.LINK was planned). `goal_check` GL5 reports 482 requirements as shared by both subgoals: they are in both scopes only through the top-level items FR-1, FR-2, FR-3, FR-13, FR-24 and NFR-3, which both have in scope. Those errors are accepted: 80 of them already carry `Frozen: G-MVP` (a requirement holds one value), and freezing the others would make about 290 open requirements fixed (the reason A-42-style freezing was declined on 2026-12-25).

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|
| G-CONNECT.VALUE | owner | 2026-12-25 |
| G-CONNECT.LINK | owner | 2026-12-25 |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | done | `ideas/attribute_connections_sketch.pyoil`, `ideas/attribute_connections_today.pyoil`, `ideas/subsystem-boundary-notes.md`, `ideas/connect-omg-examples.md`; questions 1 to 10 below are decided; closed by maldun in the chat, 2026-12-25 |
| Plan | open |  |
| Implement | open |  |
| Verify | open |  |
| Commit | open |  |
| Deploy | open |  |
| Validate | open |  |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|

## Open questions
| No. | Question | Goal | Proposal of the agent | Decision (maldun) |
|---|---|---|---|---|
| 1 | How is a value of a part named: by the member (`motor.speed`) or by the class (`Motor.speed`, as `connect` does for ports today)? | both | By the member: it also works for two parts of the same type. Costs `# noqa: F821` on each such line, as `perform` does | 2026-12-25: both forms are allowed; the class form is an error if two members have the same type |
| 2 | Names of the new words | both | `bind`, `invariant`, `Connection`; `bind(a, b)` as a call. `a @ bind @ b` works too, but says nothing more than the call | 2026-12-24: `bind(a, b)` and `connect(a, b)` as calls for connections without a direction, no `@`. 2026-12-25: `assert_constraint` (proposed by maldun, instead of `invariant`; it is the SysML word) and `Connection` |
| 3 | Two ends whose types do not fit: the pilot only warns for a binding and says nothing for a link | both | An error in all variants | 2026-12-25: as proposed |
| 4 | A flow between two values without a direction (variant 5) | LINK | Translate it, with a warning that the direction is missing | 2026-12-25: as proposed |
| 5 | Is a public OMG example with these forms compared as well (FR-10)? | both | Look for one in Explore; if there is one, take FR-10 in | 2026-12-25: as proposed. Searched the same day: examples for VALUE and for variant 8, none for variants 4 to 6, see `ideas/connect-omg-examples.md`; FR-10 is in |
| 6 | An arrow between ports that both send and receive | LINK | An error that names `connect(a, b)` | 2026-12-25: as proposed |
| 7 | A directed attribute is no plain number for the type checker, so `motor.torque + 1.0` fails in mypy | LINK | Settle in Plan whether a formula may use it and how | 2026-12-25: as proposed, settled in Plan. In Plan of LINK, 2026-12-28: `Param[D, T]` is T for the type checkers, every formula may use a directed attribute; a flow between values is written `flow(a, b)`, the arrow stays between ports (`goals/G-CONNECT.LINK/goal.md`) |
| 8 | Is `bind` between ports taken in, so that a part can hand its own port on to a part inside (closed subsystem)? Findings: `goals/G-CONNECT.VALUE/goal.md`, `ideas/subsystem-boundary-notes.md` | VALUE | Yes, in VALUE: same word, same SysML `bind`. The statement of this goal ("without defining a port"), the split check and FR-3 then have to name it | 2026-12-25: yes, in VALUE |
| 9 | Is `connect` to a port of a reused part taken in (`verifier: Verifier`, then `verifier.reader`)? Refused today; the pilot accepts the SysML | VALUE or LINK | Yes, together with question 1, which settles the name; the model of maldun uses the member | 2026-12-25: yes, in VALUE |
| 10 | OC-5 ("none of them reports an error") does not hold for the member form (question 1) or for an own port in `bind` (question 8): ruff reports F821, pyright "is unbound". Is there an exception, or another way? | both | Look for a way in Plan; if there is none, OC-5 names `# noqa: F821` and the message of pyright as an exception | 2026-12-25: as proposed. In Plan of VALUE, same day: a way was found, no exception: the member has a value (`motor: Motor = Motor()`), demanded by the core, added by the overlay. In Plan of LINK, 2026-12-28: holds for variants 4 to 9 too (tried) |
