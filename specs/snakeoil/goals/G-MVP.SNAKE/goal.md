# Goal G-MVP.SNAKE – Snake model translates

- Kind: subgoal
- Parent: G-MVP
- Statement: The Snake game model (parts, a wall-collision requirement with formal part, states with guards) is written in the language and translates into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-4 and OC-5 hold (VAL-002 proposed).
- Supervision: supervised
- Accepted by: –
- Line of work: goal/mvp.snake
- Subgoals: –
- Status: Proposed

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | As G-MVP OC-4 | OC-4 (parent) |
| OC-2 | As G-MVP OC-3 (formal part, prose warning) on the Snake requirement | OC-3 (parent) |

## Dependencies and bounds
| Item | Real or stand-in | Note |
|---|---|---|
| Translator core of G-MVP.CORE | stand-in until its first slice is merged, then real | order to be confirmed |
| Reference tooling | real | |

## Split check
| Suggestion | Decision | Reason | Date |
|---|---|---|---|
| none | keep together | about 4 items in scope | 2026-11-16 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-3, FR-4, FR-5 (states, transitions, guards), FR-11 (game model) | in | |
| all others | out | belong to CORE or later goals |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Behavior translation (state machines, guards) | real | |
| Snake model | real | |
| Translator core | stand-in then real | CORE |

## Frozen requirements
see G-MVP

## Agreement
see G-MVP

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | empty | scope given by G-MVP |
| Plan | in progress | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | empty | nothing users can reach alone (reason to confirm) |
| Validate | open | |
