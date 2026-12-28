# Goal G-IMPORT.PAIR – Two files in one folder: an engine and a car

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A programmer writes `engine.pyoil` and `car.pyoil` in one folder, the car having an engine of the imported type; translated, the pair gives a correct result that the reference tooling accepts together, and every wrong import is reported with file, line and reason.
- Exit criterion: OC-1 to OC-3 and OC-5 hold for the engine/car pair and for each failure case; VAL-006.
- Supervision: supervised
- Accepted by: Mal'Dun Finsterschreck, 2026-12-28
- Line of work: goal/import.pair
- Subgoals: –
- Status: Closed
- History: Agreed confirmed in Emacs on 2026-12-27
- Note (maldun, 2026-12-21): example no. 1 of five, in this order. Living prototype: round 04 (authorized by maldun on 2026-12-22, level MVP, `prototype/rounds/04/run.md`). First and thinnest: it needs nothing but the core and settles the central risk, dependent files in the reference check.
- Change (maldun, 2026-12-27, chat; recorded by the agent): FR-23 (names through a module) moves to G-OVERLAY.PLAIN, so OC-4 is dropped and its number is not used again. `feedback/FB-01.md` (definitions of the same name in two files) is part of this goal; OC-5 is the agent's draft for it.
- Note (maldun, 2026-12-27, chat; recorded by the agent): `import *`, `as`, dotted and relative imports are wanted, but in a later goal. PAIR reports them as not supported yet (REQ-IMP-014).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given `engine.pyoil` with an engine and `car.pyoil` with a car that has an engine of that type, when the car is translated, then the result shows the engine as coming from `engine`, the reference tooling accepts both results together, and a second translation on another machine and in another folder gives identical results | FR-14, NFR-8 |
| OC-2 | Given each of these faults in turn (the file is missing, the name is not in the file, the two files import each other, the file name cannot be a module name such as `my-engine`), when translated, then the run stops, names the file, the line, the reason and the chain of importing files, and writes nothing | FR-19 |
| OC-3 | Given an import of a file that lies in the same folder only, when the car imports an engine from another folder, then the user is told it was not found and that file was not read | FR-17 |
| OC-5 | Given two files that each define something under the same name, when a third file uses both files, then every use means the definition that the file it comes from means: a correct model is translated, and a wrong one is refused with file, line and name | FR-14 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference check for dependent files (one session, imported files first) | real, built by this subgoal | Spike result: one JVM session, order matters; `refcheck` runs one file per session today |
| Translator, reference tooling of G-MVP | real |  |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| FR-23 (names through a module) in a subgoal of its own | keep together | maldun: both import forms share the lookup of files and names | 2026-12-22 |
| FR-23 to G-OVERLAY.PLAIN | split off | maldun: it belongs to the overlay (round 04 validation, confirmed in chat); replaces the row above | 2026-12-27 |
| FB-01 in a later subgoal | keep together | maldun: a pair of files must give a correct result | 2026-12-27 |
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
| FR-23 | out | Moved to G-OVERLAY.PLAIN (maldun, 2026-12-27) |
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
| Explore | done | Scope given by G-IMPORT (`tls-addendum-model-imports.md`, spike in `ideas/cross-file-imports-notes.md`); prototype round 04 validated and signed by maldun, 2026-12-22 (`prototype/rounds/04/validation.md`) |
| Plan | done | Started 2026-12-27; REQ-IMP-001 to 024 and HR-013 to HR-021 approved in chat (Status set by maldun in Emacs); scenarios TC-IMP-001 to 026 approved in chat; reuse map signed; REQ-IMP-025 and TC-IMP-027 approved in chat; red tests and A-90 installed; plan package `plan.md` (T-84 to T-87), `binding-map.md` and `plan-gate-proposals.md` signed by maldun 2026-12-27 |
| Implement | done | T-84 to T-87 and A-91 done, 2026-12-27 (`implementation-log.md`) |
| Verify | done | First run of 2026-12-28 at `1d23d45`: not verified (`verification-report-g-import-pair.md`). Second run at `e68fdb5`: F-1 and F-2 fixed, F-8 fixed by the verifier (`57629f3`); verified with accepted deviations, signed by maldun 2026-12-28 (`verification-report-g-import-pair-2.md`) |
| Commit | done | Merged into `goal/connect.value` at `6b1ec35` (fast-forward) and pushed, 2026-12-28, by the agent at maldun's request; merge gate passed on that commit with local runs, no CI, approval of maldun executed by the agent at their request |
| Deploy | done | Current-state deployment of `53a4566`, no release: `deployment/current-state.md`; user documentation `docs/imports.md` |
| Validate | done | User tests suggested in `validation-tests.md`; closed at maldun's request (chat, 2026-12-28; recorded by the agent) without waiting for them. Not validated: VAL-006 is open |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
