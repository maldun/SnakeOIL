# Goal G-IMPORT.HIDING – An engine module with hidden requirement and action

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A module marks some of its content private; another model can use everything else, also what stands inside a class through the name of that class, while the private requirement and action still belong to the module and to every check and trace of the whole set.
- Exit criterion: OC-1 to OC-4 hold for the engine module with a private requirement and a private action; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.hiding
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 2 of five, in this order. Living prototype: the next free round number (needs the approved TLS and a `run.md` filled by a person). Own risk: what hidden means for each kind of element. Decided: hidden requirements still count in the importer's traces (OQ-11). Changed 2026-12-22 (maldun, with the new text of FR-15): public unless private; private is written with the `__` prefix as in Python, or with `@private` as the alternative; `Engine.Valve` reaches what stands inside a class (`ideas/visibility-notes.md`).
- Note (2026-12-22, agreed by maldun in chat): a requirement can be a function after G-BEHAVIOR.DEMAND; Plan has to say how such a requirement is private.
- Note (maldun, 2026-12-28, chat; recorded by the agent): from F-4 of `verification-report-g-import-pair.md`. A `private` definition cannot be imported ("'Engine' is private in the module 'engine'"): built in G-IMPORT.PAIR, but no requirement says so. Plan states it, with OC-1. Until then `test_f_4_a_private_definition_cannot_be_imported` (`tests/unit/test_import_pair_verify.py`) protects it.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given an engine module with a private requirement and a private action, when a car model tries to name either, then it is told that it is private, naming module, name and line | FR-15, FR-19 |
| OC-2 | Given the same set, when it is checked as a whole, then the engine's requirement is checked and listed, and it appears in the traces of the importing model, though the car cannot name it | FR-15 |
| OC-3 | Given the engine module whose requirement is not private, when the car names it, then it is accepted and the result shows where it comes from | FR-15, FR-14 |
| OC-4 | Given an engine with a valve defined inside it, when the car uses the valve through the engine's name, then it is accepted and the result shows where it comes from; and given a private seat inside the engine, then the car is told that it is private | FR-15, FR-14 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR | real | This subgoal builds on the pair |
| Existing visibility forms (`@private`, `@public`, `public_import`, REQ-SYN-033) | real | Reused where they fit |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Which element kinds (requirement, action, state machine) | keep together | Same rule for all, per maldun ("everything the language can name"); falls back to whole modules with hidden contents if too large (R-15) | 2026-12-21 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not part of this example |
| FR-2 | out | Not part of this example |
| FR-3 | out | Not part of this example |
| FR-4 | out | Not part of this example |
| FR-5 | out | Not part of this example |
| FR-6 | out | Not part of this example |
| FR-7 | out | Not part of this example |
| FR-8 | out | Not part of this example |
| FR-9 | out | Not part of this example |
| FR-10 | out | Not part of this example |
| FR-11 | out | Not part of this example |
| FR-12 | out | Not part of this example |
| FR-13 | out | Not part of this example |
| FR-14 | in | Frozen at G-IMPORT, shared by all examples |
| FR-15 | in | Own item of this example |
| FR-16 | out | Not part of this example |
| FR-17 | out | Not part of this example |
| FR-18 | out | Not part of this example |
| FR-19 | in | Frozen at G-IMPORT, shared by all examples |
| FR-20 | out | Not part of this example |
| NFR-1 | out | Not part of this example |
| NFR-2 | out | Not part of this example |
| NFR-3 | out | Not part of this example |
| NFR-4 | out | Not part of this example |
| NFR-5 | out | Not part of this example |
| NFR-6 | out | Not part of this example |
| NFR-7 | out | Not part of this example |
| NFR-8 | in | Frozen at G-IMPORT, shared by all examples |
| NFR-9 | out | Not part of this example |
| NFR-10 | out | Not part of this example |
| NFR-11 | out | Not part of this example |
| STAB-1 | out | Not part of this example |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Reader, translator, check of the whole set | real | Traces of hidden requirements are the new part |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | empty | Scope given by G-IMPORT (`tls-addendum-model-imports.md`, spike in `ideas/cross-file-imports-notes.md`) |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
