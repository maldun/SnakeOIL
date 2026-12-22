# Goal G-IMPORT.CONCEPT – The concept model split into several files

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: maldun's own concept model `input/snake_oil.pyoil` (a very rough draft, used here only as a larger real example) is split into several files that belong together and translates as one model, with one result per file or one combined result.
- Exit criterion: OC-1 to OC-3 hold for the split concept model; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.concept
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 4 of five, in this order. Living prototype: round 08 (proposed number, 05 went to G-OVERLAY.BUILD; needs the approved TLS and a `run.md` filled by a person). The concept is an artifact for discussion, not a target of its own (G-CONCEPT note); the example only has to be a real, larger model. Use the corrected copy `input/snake_oil_corrected.pyoil` as the base, once it translates.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the concept model as one file and the same model split into several files, when both are translated, then the split set contains the same elements as the single file (same parts, definitions and requirements) | FR-14, FR-15, FR-16 |
| OC-2 | Given the split set, when translated by default and with the combined option, then the default gives one result per file, the combined option gives one result, and the reference tooling accepts both | FR-18 |
| OC-3 | Given a generated set ten times as large as the split concept, or the split concept moved to another folder and machine, when translated, then the results are identical and finish without a noticeable wait for one edited file | STAB-1, NFR-8 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR, HIDING and PACKAGES | real | Needs their rules |
| `input/snake_oil_corrected.pyoil` | real | maldun's file; not edited by this goal |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Use the original or the corrected copy | corrected copy | The original does not translate | 2026-12-21 |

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
| FR-15 | in | Frozen at G-IMPORT, shared with other examples |
| FR-16 | in | Frozen at G-IMPORT, shared with other examples |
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
| STAB-1 | in | Own item of this example |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Translator, command line (combined option) | real | | 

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
