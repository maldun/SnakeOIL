# Goal G-OVERLAY.INHERIT – Inheritance between requirements is resolved before the core reads them

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-OVERLAY
- Statement: A programmer builds a requirement from several others and protects a demand that must not be replaced; the plain model shows the one demand that is in force.
- Exit criterion: OC-1 to OC-4 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/overlay.inherit
- Subgoals: –
- Status: Proposed
- Note (2026-12-24): asked for by maldun in chat, for later. Decided there: Python's rule and order hold, only one constraint survives, `final` protects one, the overlay resolves it and the core stays clear. Name, outcomes and scope are drafted by the agent. Renaming, like `super`, is an idea and in no outcome yet.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a requirement built from two others, when it is processed, then the plain model holds one demand for it, the one of the first named, and the core translates it | FR-24, FR-2 |
| OC-2 | Given the same requirement, when it is processed, then the user is told which demand is no longer in force (proposal of the agent) | FR-13, NFR-3 |
| OC-3 | Given a demand marked as protected, when another requirement would replace or hide it, then the user is told the place, and nothing is written | FR-13, NFR-3 |
| OC-4 | Given the same unresolved requirement, when it is given to the core directly, then it is refused with file and line | FR-27, NFR-3 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.DEMAND | not finished | Values and versions; the core's error for a further base (A-75) |
| G-OVERLAY.BUILD, G-OVERLAY.RULES | prototype | The running code; the overlay does not read values and constraints with `self` yet |
| SysML cannot replace an inherited constraint | given | Tried with the pilot, see the notes |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Renaming and combining as a goal of its own | open | Not needed for OC-1 to OC-4; what is renamed is not clear yet | 2026-12-24 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not needed for this goal |
| FR-2 | in | The resolved requirement is what is translated |
| FR-3 | out | Not needed for this goal |
| FR-4 | out | Not needed for this goal |
| FR-5 | out | Not needed for this goal |
| FR-6 | out | Not needed for this goal |
| FR-7 | out | Not needed for this goal |
| FR-8 | out | Not needed for this goal |
| FR-9 | out | Not needed for this goal |
| FR-10 | out | Not needed for this goal |
| FR-11 | out | Not needed for this goal |
| FR-12 | out | Not needed for this goal |
| FR-13 | in | A demand that is hidden or protected is said |
| FR-14 | out | Not needed for this goal |
| FR-15 | out | Not needed for this goal |
| FR-16 | out | Not needed for this goal |
| FR-17 | out | Not needed for this goal |
| FR-18 | out | Not needed for this goal |
| FR-19 | out | Not needed for this goal |
| FR-20 | out | Not needed for this goal |
| FR-21 | out | Not needed for this goal |
| FR-22 | out | Not needed for this goal |
| FR-23 | out | Not needed for this goal |
| FR-24 | in | Inheritance is resolved in the plain model |
| FR-25 | out | Not needed for this goal |
| FR-26 | out | Not needed for this goal |
| FR-27 | in | The core sees one base and one constraint only |
| FR-28 | out | Not needed for this goal |
| NFR-13 | out | Not needed for this goal |
| NFR-1 | out | Not needed for this goal |
| NFR-2 | out | Not needed for this goal |
| NFR-3 | in | No demand disappears in silence |
| NFR-4 | out | Not needed for this goal |
| NFR-5 | out | Not needed for this goal |
| NFR-6 | out | Not needed for this goal |
| NFR-7 | out | Not needed for this goal |
| NFR-8 | out | Not needed for this goal |
| NFR-9 | out | Not needed for this goal |
| NFR-10 | out | Not needed for this goal |
| NFR-11 | out | Not needed for this goal |
| STAB-1 | out | Not needed for this goal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Overlay | real | Resolves the classes and writes the plain model; the core does not change |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | open | `ideas/requirement-inheritance-notes.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
