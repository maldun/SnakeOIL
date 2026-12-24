# Goal G-IMPORT.PAIR – Two files in one folder: an engine and a car

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A programmer writes `engine.pyoil` and `car.pyoil` in one folder, the car having an engine of the imported type; translated, the pair gives a correct result that the reference tooling accepts together, and every wrong import is reported with file, line and reason.
- Exit criterion: OC-1 to OC-4 hold for the engine/car pair and for each failure case; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.pair
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 1 of five, in this order. Living prototype: round 04 (authorized by maldun on 2026-12-22, level MVP, `prototype/rounds/04/run.md`). First and thinnest: it needs nothing but the core and settles the central risk, dependent files in the reference check.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given `engine.pyoil` with an engine and `car.pyoil` with a car that has an engine of that type, when the car is translated, then the result shows the engine as coming from `engine`, the reference tooling accepts both results together, and a second translation on another machine and in another folder gives identical results | FR-14, NFR-8 |
| OC-2 | Given each of these faults in turn (the file is missing, the name is not in the file, the two files import each other, the file name cannot be a module name such as `my-engine`), when translated, then the run stops, names the file, the line, the reason and the chain of importing files, and writes nothing | FR-19 |
| OC-3 | Given an import of a file that lies in the same folder only, when the car imports an engine from another folder, then the user is told it was not found and that file was not read | FR-17 |
| OC-4 | Given the engine/car pair written with names imported singly, and the same pair written with the language and the engine file reached through a module name (`so.Part`, `e.Engine`), when both are translated, then the results are identical; and given a name the module does not have, then the run stops and names module, name, file and line | FR-23 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference check for dependent files (one session, imported files first) | real, built by this subgoal | Spike result: one JVM session, order matters; `refcheck` runs one file per session today |
| Translator, reference tooling of G-MVP | real |  |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| FR-23 (names through a module) in a subgoal of its own | keep together | maldun: both import forms share the lookup of files and names | 2026-12-22 |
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
| FR-21 | out | Not part of this example |
| FR-22 | out | Not part of this example |
| FR-23 | in | Decided by maldun 2026-12-22 (OQ-16): same lookup of files and names as FR-14 |
| FR-24 | out | G-OVERLAY |
| FR-25 | out | G-OVERLAY |
| FR-26 | out | G-OVERLAY |
| FR-27 | out | G-OVERLAY |
| FR-28 | out | G-CHECK |
| NFR-13 | out | G-OVERLAY |
| NFR-14 | out | Belongs to G-CHECK |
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
| Explore | in progress | Scope given by G-IMPORT (`tls-addendum-model-imports.md`, spike in `ideas/cross-file-imports-notes.md`); prototype round 04 (`prototype/rounds/04/run.md`) |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
