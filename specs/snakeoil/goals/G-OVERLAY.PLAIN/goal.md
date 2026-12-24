# Goal G-OVERLAY.PLAIN – The core is strict, names through a module belong to the overlay

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-OVERLAY
- Statement: The core translates plain models only and refuses the rest; names through a module are turned into direct names by the overlay.
- Exit criterion: OC-1 to OC-3 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/overlay.plain
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): step 3 of four, order decided by maldun. Needs amendments: REQ-SYN-002 wording for the overlay, TC-SYN-002 (`import os` becomes an error).
- Note (2026-12-22, agreed by maldun in chat): also takes shared rule functions and short names (REQ-SYN-059 and 060 in `draft-rule-forms.md`).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the engine and car pair written with names through a module, when it is processed, then the plain models name the engine directly and give the same result as the pair written with single names | FR-23, FR-2, FR-24 |
| OC-2 | Given a plain model that still imports a foreign module or builds parts in a loop, when it is translated, then it is refused with file, line and the hint that it needs the overlay, and nothing of it has run | NFR-3, FR-13, FR-27 |
| OC-3 | Given a model that was already plain, when it is translated under its old name, then the result is the same as before | FR-2, FR-27 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR | real | Imports between plain models |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not part of this subgoal |
| FR-2 | in | Same result as before |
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
| FR-13 | in | Says that the overlay is needed |
| FR-14 | out | Not part of this subgoal |
| FR-15 | out | Not part of this subgoal |
| FR-16 | out | Not part of this subgoal |
| FR-17 | out | Not part of this subgoal |
| FR-18 | out | Not part of this subgoal |
| FR-19 | out | Not part of this subgoal |
| FR-20 | out | Not part of this subgoal |
| FR-21 | out | Not part of this subgoal |
| FR-22 | out | Not part of this subgoal |
| FR-23 | in | Moves here from G-IMPORT.PAIR |
| FR-24 | in | Names through a module |
| FR-25 | out | Not part of this subgoal |
| FR-26 | out | Not part of this subgoal |
| FR-27 | in | Own item of this subgoal |
| FR-28 | out | G-CHECK |
| NFR-13 | out | Not part of this subgoal |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | out | Not part of this subgoal |
| NFR-2 | out | Not part of this subgoal |
| NFR-3 | in | Refuses instead of losing something |
| NFR-4 | out | Not part of this subgoal |
| NFR-5 | out | Not part of this subgoal |
| NFR-6 | out | Not part of this subgoal |
| NFR-7 | out | Not part of this subgoal |
| NFR-8 | out | Not part of this subgoal |
| NFR-9 | out | Not part of this subgoal |
| NFR-10 | out | Not part of this subgoal |
| NFR-11 | out | Not part of this subgoal |
| STAB-1 | out | Not part of this subgoal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Reader | real | Becomes strict, leaves `.pure` out of the module name |
| Names through a module | real | `module_names.py` of prototype round 04 |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | open | |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
