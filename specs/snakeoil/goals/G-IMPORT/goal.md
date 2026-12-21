# Goal G-IMPORT – Models use other models

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A programmer can split a model into several files and use definitions of one file in another, with the rules they know from Python imports; the result is one checkable model set.
- Exit criterion: OC-1 to OC-5 hold on the examples of the subgoals; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import
- Subgoals: G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG
- Status: Proposed
- Note (maldun, 2026-12-21): split into subgoals, one per example, in this order; the living prototype is built up from them round by round. Facts: `ideas/cross-file-imports-notes.md`. The draft items (FR-14 to FR-19, NFR-8, NFR-9, STAB-1) are in `tls-addendum-model-imports.md` and move into `top-level-spec.md` when approved.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a file that defines an engine and a file with a car that uses it, when the car is translated, then the result shows the engine's origin and the reference tooling accepts both files together | FR-14, NFR-8 |
| OC-2 | Given a module whose requirement and action are not public, when another model tries to name them, then it is told they are not public; the whole set still checks and lists them, also in the importer's traces | FR-15 |
| OC-3 | Given a folder with a front page and a file below it, and named search folders, when a model uses the file, then the folder is an enclosing level of the result and nothing outside the named places is read | FR-16, FR-17, NFR-9 |
| OC-4 | Given a set of files, when translated, then there is one result per file, or one combined result when asked, and both are accepted by the reference tooling | FR-18, STAB-1 |
| OC-5 | Given an import that cannot be satisfied (missing file, name not in the module, name not public, a cycle, an unusable file name), when translated, then the run stops, names file, line, reason and the chain of files, and writes nothing | FR-19 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, reference tooling and model comparison of G-MVP | real | Reference check needs a mode for dependent files (spike 2026-12-21) |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| One subgoal per example, in the order PAIR, HIDING, PACKAGES, CONCEPT, OMG | split | maldun: examples are the subgoals; the living prototype grows from them | 2026-12-21 |
| Module library (SnakeLib, FR-20) | own later goal | Needs the import to be stable first | 2026-12-21 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-14 | in | Addendum `tls-addendum-model-imports.md` |
| FR-15 | in | Addendum `tls-addendum-model-imports.md` |
| FR-16 | in | Addendum `tls-addendum-model-imports.md` |
| FR-17 | in | Addendum `tls-addendum-model-imports.md` |
| FR-18 | in | Addendum `tls-addendum-model-imports.md` |
| FR-19 | in | Addendum `tls-addendum-model-imports.md` |
| NFR-8 | in | Addendum `tls-addendum-model-imports.md` |
| NFR-9 | in | Addendum `tls-addendum-model-imports.md` |
| STAB-1 | in | Addendum `tls-addendum-model-imports.md` |
| NFR-10 | out | Goal G-CONCEPT.SPLIT |
| NFR-11 | out | Goal G-CONCEPT.PROOF |
| FR-1 | out | Not touched by this goal; unchanged |
| FR-2 | out | Not touched by this goal; unchanged |
| FR-3 | out | Not touched by this goal; unchanged |
| FR-4 | out | Not touched by this goal; unchanged |
| FR-5 | out | Not touched by this goal; unchanged |
| FR-6 | out | Not touched by this goal; unchanged |
| FR-7 | out | Not touched by this goal; unchanged |
| FR-8 | out | Not touched by this goal; unchanged |
| FR-9 | out | Not touched by this goal; unchanged |
| FR-10 | out | Not touched by this goal; unchanged |
| FR-11 | out | Not touched by this goal; unchanged |
| FR-12 | out | Not touched by this goal; unchanged |
| FR-13 | out | Not touched by this goal; unchanged |
| FR-20 | out | Not touched by this goal; unchanged |
| NFR-1 | out | Not touched by this goal; unchanged |
| NFR-2 | out | Not touched by this goal; unchanged |
| NFR-3 | out | Not touched by this goal; unchanged |
| NFR-4 | out | Not touched by this goal; unchanged |
| NFR-5 | out | Not touched by this goal; unchanged |
| NFR-6 | out | Not touched by this goal; unchanged |
| NFR-7 | out | Not touched by this goal; unchanged |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Reader, translator, command line, reference check | real | Extended by the subgoals |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|
| FR-14 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG | Core of every example |
| FR-19 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG | Failure rule of every example |
| NFR-8 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG | Same result everywhere |
| FR-15 | G-IMPORT.HIDING, G-IMPORT.CONCEPT | Hiding rule |
| FR-16 | G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG | Package rule |
| FR-17 | G-IMPORT.PAIR, G-IMPORT.PACKAGES | Where files are found |
| FR-18 | G-IMPORT.CONCEPT, G-IMPORT.OMG | One result per file or combined |

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|
| G-IMPORT.PAIR | | |
| G-IMPORT.HIDING | | |
| G-IMPORT.PACKAGES | | |
| G-IMPORT.CONCEPT | | |
| G-IMPORT.OMG | | |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `tls-addendum-model-imports.md`, `ideas/cross-file-imports-notes.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
