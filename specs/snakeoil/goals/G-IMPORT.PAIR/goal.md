# Goal G-IMPORT.PAIR – Two files in one folder: an engine and a car

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A programmer writes `engine.pyoil` and `car.pyoil` in one folder, the car having an engine of the imported type; translated, the pair gives a correct result that the reference tooling accepts together, and every wrong import is reported with file, line and reason.
- Exit criterion: OC-1 to OC-3 hold for the engine/car pair and for each failure case; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.pair
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 1 of five, in this order. Living prototype: round 04 (proposed number; needs the approved TLS and a `run.md` filled by a person). First and thinnest: it needs nothing but the core and settles the central risk, dependent files in the reference check.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given `engine.pyoil` with an engine and `car.pyoil` with a car that has an engine of that type, when the car is translated, then the result shows the engine as coming from `engine`, the reference tooling accepts both results together, and a second translation on another machine and in another folder gives identical results | FR-14, NFR-8 |
| OC-2 | Given each of these faults in turn (the file is missing, the name is not in the file, the two files import each other, the file name cannot be a module name such as `my-engine`), when translated, then the run stops, names the file, the line, the reason and the chain of importing files, and writes nothing | FR-19 |
| OC-3 | Given an import of a file that lies in the same folder only, when the car imports an engine from another folder, then the user is told it was not found and that file was not read | FR-17 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference check for dependent files (one session, imported files first) | real, built by this subgoal | Spike result: one JVM session, order matters; `refcheck` runs one file per session today |
| Translator, reference tooling of G-MVP | real |  |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Failure cases in a subgoal of their own | keep together | They are small and need the same reader code as the pair | 2026-12-21 |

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
| FR-15 | out | Not part of this example |
| FR-16 | out | Not part of this example |
| FR-17 | in | Own item of this example |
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
| Reader, translator, command line, reference check | real | Extended for imports of the same folder |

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
