# Goal G-IMPORT.OMG – One OMG example written as several files

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: One public OMG example is written as several files that import each other, and the translated set has the same structure as the OMG original.
- Exit criterion: OC-1 and OC-2 hold for the chosen OMG example; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.omg
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 5 of five, in this order. Living prototype: round 09 (proposed number, 05 went to G-OVERLAY.BUILD; needs the approved TLS and a `run.md` filled by a person). Independent external reference, as G-MVP.CORE did. The example is to be chosen by maldun: one of the ports in `third_party/omg-ports` that splits naturally (open).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given an OMG example written as several files, when translated, then the whole set has the same structure as the original, confirmed by the model comparison of the project | FR-14, FR-16, FR-18 |
| OC-2 | Given the files of the set, when checked, then the reference tooling accepts them together in dependency order | FR-14 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR, PACKAGES and CONCEPT | real | Needs their rules |
| OMG example models | real, fetched by script | Never committed (EPL-2.0) |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| One example now | keep together | More OMG examples can follow, as G-MVP.CORPUS did | 2026-12-21 |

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
| FR-16 | in | Own item of this example |
| FR-17 | out | Not part of this example |
| FR-18 | in | Own item of this example |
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
| Translator, model comparison (`tools/model_graph.py`) | real | | 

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
