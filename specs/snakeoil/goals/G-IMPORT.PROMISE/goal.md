# Goal G-IMPORT.PROMISE – A model relies on the promise of an imported module

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-IMPORT
- Statement: A model uses a definition of another module by its promise (what it may change, what holds afterwards) without looking inside, and the user sees for each promise whether it was checked or only stated.
- Exit criterion: OC-1 to OC-4 hold for a timer module with one verified and one only promised step, used by the pomodoro model; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/import.promise
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-22): added after the discussion of code in models; example no. 6, after the five of 2026-12-21 (order proposed by the agent). FR-22 is a draft item in `tls-addendum-promises.md`. Sketch of the user model: `ideas/pomodoro-sketch.pyoil`.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a module with a verified countdown, when the pomodoro model uses it, then the rules of the pomodoro model are checked against the countdown's promise, and nothing inside the countdown is needed for that | FR-22, FR-14 |
| OC-2 | Given the same module with a save step that is only promised, when the set is checked, then the report shows the countdown as checked earlier and the save step as stated only, also for a model that uses the module through another one | FR-22 |
| OC-3 | Given a verified module, when anything in it is changed, then it no longer counts as checked until it is verified again, and the user of the module is told | FR-22 |
| OC-4 | Given a rule of the pomodoro model that the imported promise does not support, when the set is checked, then the user is told which rule and which promise do not fit | FR-22 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR | real | This subgoal builds on the pair |
| G-IMPORT.HIDING | real | The inside of a definition stays hidden, its promise is visible |
| Marked code with a promise (FR-21) | not built | Proposed as subgoal UNSAFE of G-BEHAVIOR; must exist before this subgoal starts |
| Checking rules against effects | not built | FR-6 and FR-7: candidate goal G-CHECK, no goal file yet |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| The mark "verified" and its record, apart from using a promise | keep together for now | The mark only has a meaning where a promise is used; split if the record turns out large | 2026-12-22 |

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
| FR-15 | out | Built by G-IMPORT.HIDING; used, not changed |
| FR-16 | out | Not part of this example |
| FR-17 | out | Not part of this example |
| FR-18 | out | Not part of this example |
| FR-19 | in | Frozen at G-IMPORT, shared by all examples |
| FR-20 | out | Not part of this example |
| FR-21 | out | The marked code itself: G-BEHAVIOR (see dependencies) |
| FR-22 | in | Own item of this example (draft addendum) |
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
| Reader, translator, check of the whole set | real | The report of promises is the new part |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | open | Draft items in `tls-addendum-promises.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
