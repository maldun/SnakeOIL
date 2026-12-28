# Goal G-OVERLAY.PROMISE – Functions of foreign modules come with a promise

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-OVERLAY
- Statement: The behavior of a model may use a function of a Python module when its promise is stated.
- Exit criterion: OC-1 to OC-2 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/overlay.promise
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): step 4 of four, order decided by maldun. Last, because it needs G-BEHAVIOR.UNSAFE. Functions that only help to build the model need no promise.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a step that uses a square root from a foreign module, when no promise is stated for it, then the user is told the function, file and line, and nothing is written | FR-21, FR-13, FR-26 |
| OC-2 | Given the same step with the promise, when it is processed and translated, then the result shows the function with its promise, listed as not proven | FR-21, FR-26 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.UNSAFE | real | Form of a promise (FR-21) |
| G-OVERLAY.PLAIN | real | Plain model that carries the promise |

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
| FR-13 | in | Names function, file and line |
| FR-14 | out | Not part of this subgoal |
| FR-15 | out | Not part of this subgoal |
| FR-16 | out | Not part of this subgoal |
| FR-17 | out | Not part of this subgoal |
| FR-18 | out | Not part of this subgoal |
| FR-19 | out | Not part of this subgoal |
| FR-20 | out | Not part of this subgoal |
| FR-21 | in | partly: the promise of a function of a foreign module |
| FR-22 | out | Not part of this subgoal |
| FR-23 | out | Not part of this subgoal |
| FR-24 | out | Not part of this subgoal |
| FR-25 | out | Not part of this subgoal |
| FR-26 | in | Own item of this subgoal |
| FR-27 | out | Not part of this subgoal |
| FR-28 | out | G-CHECK |
| NFR-13 | out | Not part of this subgoal |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | out | Not part of this subgoal |
| NFR-2 | out | Not part of this subgoal |
| NFR-3 | out | Not part of this subgoal |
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
| Promise of a foreign function | real | Uses the form of G-BEHAVIOR.UNSAFE |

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
