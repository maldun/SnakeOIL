# Goal G-IMPORT.PACKAGES – A folder with a front page: package and search folders

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A folder with a front-page file is a package that holds the files below it; a model can use a file in it, and the user can name further folders to search; nothing outside the named places is read.
- Exit criterion: OC-1 to OC-3 hold for a `parts/` folder with a front page and a `piston` file below it; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.packages
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): example no. 3 of five, in this order. Living prototype: the next free round number (needs the approved TLS and a `run.md` filled by a person). Folder and path rules as in Python (`__init__.pyoil`, a path variable); exact names are decided in Plan.
- Note (maldun, 2026-12-28, chat; recorded by the agent): from F-4 of `verification-report-g-import-pair.md`. An output (`-o`) that is also the result of an imported file, or that would overwrite an imported model file, is refused with exit code 2: built in G-IMPORT.PAIR, but no requirement says so. Plan states it together with where results go when two files of different folders have the same name. Until then two tests `test_f_4_the_output_...` (`tests/unit/test_import_pair_verify.py`) protect it.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a folder `parts` with a front-page file and a file `piston` below it, when a model outside the folder uses something from `parts.piston`, then the result shows the folder as an enclosing level of the piston's contents and the reference tooling accepts the set | FR-16, FR-14 |
| OC-2 | Given a folder without a front-page file, when a model imports from it, then the user is told it is not a package | FR-16, FR-19 |
| OC-3 | Given a search folder named by the user and a model that imports from a path outside all named places (also by a link or a step upwards), when translated, then the file in the named folder is found, the other is not read, and the user is told | FR-17, NFR-9 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR | real | This subgoal builds on the pair |
| Threat model entries for path escape, links and nesting | to be written | THR-002 (size limit) still open |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Folders and search folders in one subgoal | keep together | Both are about where files are found; the safety rule needs both | 2026-12-21 |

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
| FR-17 | in | Frozen at G-IMPORT, shared with other examples |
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
| NFR-9 | in | Own item of this example |
| NFR-10 | out | Not part of this example |
| NFR-11 | out | Not part of this example |
| STAB-1 | out | Not part of this example |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Reader (file finding), translator, threat model | real | Safety rule NFR-9 is tested here |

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
