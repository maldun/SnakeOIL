# Goal G-OVERLAY.RULES – Code of a model runs only by the rules

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-OVERLAY
- Statement: Python code of a model is held to the rules of NFR-13, so that a model of someone else can be processed without harm.
- Exit criterion: OC-1 to OC-3 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/overlay.rules
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): step 2 of four, order decided by maldun. Checks made in Python can be got around by Python code; the separation has to come from the operating system.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given code that tries to read a file outside the project, to delete a file, or to reach the network, when it is processed, then it is stopped with a message naming the place, no plain model is written, and nothing outside has changed | NFR-3, NFR-7, NFR-9, NFR-13 |
| OC-2 | Given the same model, data and seed, when it is processed twice and in two different folders, then both plain models are identical, unless it read the clock or used chance that no seed repeats, which the plain model says | NFR-2, NFR-13 |
| OC-3 | Given a plain model whose source or data has changed since, when it is translated, then the user is told it is outdated; and given a plain model edited by hand, when the overlay runs, then it is not overwritten and the user is told | NFR-3, NFR-13 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-OVERLAY.BUILD | real | Provides the running code to be held to the rules |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not part of this subgoal |
| FR-2 | out | Not part of this subgoal |
| FR-3 | out | Not part of this subgoal |
| FR-4 | out | Not part of this subgoal |
| FR-5 | out | Not part of this subgoal |
| FR-6 | out | Not part of this subgoal |
| FR-7 | out | Not part of this subgoal |
| FR-8 | out | Not part of this subgoal |
| FR-9 | out | Not part of this subgoal |
| FR-10 | out | Not part of this subgoal |
| FR-11 | out | Not part of this subgoal |
| FR-12 | out | Not part of this subgoal |
| FR-13 | out | Not part of this subgoal |
| FR-14 | out | Not part of this subgoal |
| FR-15 | out | Not part of this subgoal |
| FR-16 | out | Not part of this subgoal |
| FR-17 | out | Not part of this subgoal |
| FR-18 | out | Not part of this subgoal |
| FR-19 | out | Not part of this subgoal |
| FR-20 | out | Not part of this subgoal |
| FR-21 | out | Not part of this subgoal |
| FR-22 | out | Not part of this subgoal |
| FR-23 | out | Not part of this subgoal |
| FR-24 | out | Not part of this subgoal |
| FR-25 | out | Not part of this subgoal |
| FR-26 | out | Not part of this subgoal |
| FR-27 | out | Not part of this subgoal |
| FR-28 | out | G-CHECK |
| NFR-13 | in | Own item of this subgoal |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | out | Not part of this subgoal |
| NFR-2 | in | Same input, same plain model |
| NFR-3 | in | Nothing written when a rule is broken |
| NFR-4 | out | Not part of this subgoal |
| NFR-5 | out | Not part of this subgoal |
| NFR-6 | out | Not part of this subgoal |
| NFR-7 | in | No network |
| NFR-8 | out | Not part of this subgoal |
| NFR-9 | in | Only named places |
| NFR-10 | out | Not part of this subgoal |
| NFR-11 | out | Not part of this subgoal |
| STAB-1 | out | Not part of this subgoal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Rules for running code | real | New part |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `prototype/rounds/06/run.md`, authorized by maldun 2026-12-22 |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
