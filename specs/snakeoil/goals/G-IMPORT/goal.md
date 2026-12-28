# Goal G-IMPORT – Models use other models

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A programmer can split a model into several files and use definitions of one file in another, with the rules they know from Python imports; the result is one checkable model set.
- Exit criterion: OC-1 to OC-6 hold on the examples of the subgoals; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import
- Subgoals: G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE
- Status: Proposed
- Order (maldun, 2026-12-22, later the same day): runs in parallel with G-BEHAVIOR, starting with G-IMPORT.PAIR; this replaces "waits until G-BEHAVIOR is done". Only G-IMPORT.PROMISE still waits (it needs G-BEHAVIOR.UNSAFE).
- Note (maldun, 2026-12-21): split into subgoals, one per example, in this order; the living prototype is built up from them round by round. Facts: `ideas/cross-file-imports-notes.md`. The draft items (FR-14 to FR-19, NFR-8, NFR-9, STAB-1) are in `tls-addendum-model-imports.md` and move into `top-level-spec.md` when approved.
- Note (maldun, 2026-12-26): feedback item `feedback/FB-01.md` belongs to this goal: parts of the same name from two files are mixed up in `redefines`, guards and constraints. Subgoal and time are open. Decided 2026-12-27 (maldun, chat): G-IMPORT.PAIR.
- Change (maldun, 2026-12-27, chat; recorded by the agent): FR-23 moves to G-OVERLAY.PLAIN, so OC-7 is dropped here.
- Note (maldun, 2026-12-27, chat; recorded by the agent): `import *`, `as`, dotted and relative imports are wanted, but in a later goal. Agreed by maldun on the same day: `from engine import *` and `from engine import Engine as E` with G-IMPORT.HIDING (a star needs the rule of what is private), dotted and relative imports with G-IMPORT.PACKAGES (they need folders). `import engine as e` is part of FR-23 (G-OVERLAY.PLAIN).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a file that defines an engine and a file with a car that uses it, when the car is translated, then the result shows the engine's origin and the reference tooling accepts both files together | FR-14, NFR-8 |
| OC-2 | Given a module whose requirement and action are private, when another model tries to name them, then it is told they are private; the whole set still checks and lists them, also in the importer's traces | FR-15 |
| OC-3 | Given a folder with a front page and a file below it, and named search folders, when a model uses the file, then the folder is an enclosing level of the result and nothing outside the named places is read | FR-16, FR-17, NFR-9 |
| OC-4 | Given a set of files, when translated, then there is one result per file, or one combined result when asked, and both are accepted by the reference tooling | FR-18, STAB-1 |
| OC-5 | Given an import that cannot be satisfied (missing file, name not in the module, name not public, a cycle, an unusable file name), when translated, then the run stops, names file, line, reason and the chain of files, and writes nothing | FR-19 |
| OC-6 | Given a module with a verified and an only promised definition, when a model uses both, then it relies on their promises without looking inside, the user sees which promise was checked and which only stated, and a changed module no longer counts as checked | FR-22 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, reference tooling and model comparison of G-MVP | real | Reference check needs a mode for dependent files (spike 2026-12-21) |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| One subgoal per example, in the order PAIR, HIDING, PACKAGES, CONCEPT, OMG | split | maldun: examples are the subgoals; the living prototype grows from them | 2026-12-21 |
| G-IMPORT.PROMISE: rely on the promise of an imported definition | split, last | maldun: verified descriptions can come from another package; needs marked code with a promise (FR-21, G-BEHAVIOR) | 2026-12-22 |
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
| FR-21 | out | Draft in `tls-addendum-promises.md`; marked code itself: G-BEHAVIOR |
| FR-22 | in | Draft in `tls-addendum-promises.md` (G-IMPORT.PROMISE) |
| FR-23 | out | Moved to G-OVERLAY.PLAIN (maldun, 2026-12-27) |
| FR-24 | out | G-OVERLAY |
| FR-25 | out | G-OVERLAY |
| FR-26 | out | G-OVERLAY |
| FR-27 | out | G-OVERLAY |
| FR-28 | out | G-CHECK |
| NFR-13 | out | G-OVERLAY |
| NFR-14 | out | Belongs to G-CHECK |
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
| FR-14 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Core of every example |
| FR-19 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Failure rule of every example |
| NFR-8 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Same result everywhere |
| FR-15 | G-IMPORT.HIDING, G-IMPORT.CONCEPT | Hiding rule |
| FR-16 | G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG | Package rule |
| FR-17 | G-IMPORT.PAIR, G-IMPORT.PACKAGES | Where files are found |
| FR-18 | G-IMPORT.CONCEPT, G-IMPORT.OMG | One result per file or combined |
| REQ-IMP-001 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-002 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-003 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-004 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-005 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-006 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-007 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-008 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-009 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-010 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-011 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-012 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-013 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-015 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-016 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-017 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-018 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-019 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-020 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-021 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-022 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-023 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-024 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-025 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |
| REQ-IMP-026 | G-IMPORT.PAIR, G-IMPORT.HIDING, G-IMPORT.PACKAGES, G-IMPORT.CONCEPT, G-IMPORT.OMG, G-IMPORT.PROMISE | Rule of the pair, every later example builds on it |

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|
| G-IMPORT.PAIR | maldun | 2026-12-27 |
| G-IMPORT.HIDING | | |
| G-IMPORT.PACKAGES | | |
| G-IMPORT.CONCEPT | | |
| G-IMPORT.OMG | | |
| G-IMPORT.PROMISE | | |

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
| A-93 | REQ-IMP-013, REQ-IMP-017 (requirements and their ids too; G-IMPORT.PAIR) | maldun | 2026-12-28 |
