# Goal G-IMPORT.HIDING – An engine module with hidden requirement and action

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A module marks only some of its content public; another model sees only that, while the hidden requirement and action still belong to the module and to every check and trace of the whole set.
- Exit criterion: OC-1 to OC-3 hold for the engine module with a requirement and an action that are not public; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.hiding
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 2 of five, in this order. Living prototype: round 05 (proposed number; needs the approved TLS and a `run.md` filled by a person). Own risk: what hidden means for each kind of element. Decided: hidden requirements still count in the importer's traces (OQ-11).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given an engine module with a requirement and an action, neither public, when a car model tries to name either, then it is told that it is not public, naming module, name and line | FR-15, FR-19 |
| OC-2 | Given the same set, when it is checked as a whole, then the engine's requirement is checked and listed, and it appears in the traces of the importing model, though the car cannot name it | FR-15 |
| OC-3 | Given the engine module with the requirement marked public, when the car names it, then it is accepted and the result shows where it comes from | FR-15, FR-14 |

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
