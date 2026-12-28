# Goal G-BEHAVIOR.MINISIM – A very simple simulation, step by step

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: maldun writes a very simple computer simulation in the language, and maldun and the agent go slowly through every step together, from the first line to the running program.
- Exit criterion: OC-1 to OC-4 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.minisim
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-22): the deeper experiment beside SELF. SELF is blind and shows whether the model is enough; here nothing is hidden and the aim is to understand and shape the language. maldun writes the model, the agent translates, explains and proposes. The choice of the simulation is maldun's. Proposed place: `input/minisim/`.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given each step, when it ends, then the record says what maldun wrote, what it became, what surprised either of them, and whether the model or the language was changed; the next step starts only after maldun agrees | G-BEHAVIOR OC-7 |
| OC-2 | Given the model, when a person reads it, then they find the quantities with their units, the start values, the rule for one step of time, the size of the step, when the run ends and what is reported | G-BEHAVIOR OC-7 |
| OC-3 | Given a case with a known answer, when the program built from the model runs, then its result agrees with that answer within the deviation the model allows | G-BEHAVIOR OC-7 |
| OC-4 | Given the same model and start values, when the program runs twice, then both results are identical, and any chance in the simulation comes from a start number the model names | G-BEHAVIOR OC-7 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.EFFECT | prototype | One time step is a change of the data; events and lists only if the simulation needs them |
| Repetition, arithmetic with units, allowed deviation | not built | Expected new needs of the language, to be found out here |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Used here, home is another subgoal of G-BEHAVIOR |
| FR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| FR-3 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-4 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-5 | out | Home is G-BEHAVIOR.EVENT; it holds for every step |
| FR-6 | out | Not part of this step |
| FR-7 | out | Not part of this step |
| FR-8 | out | Not part of this step |
| FR-9 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| FR-10 | out | Not part of this step |
| FR-11 | out | Not part of this step |
| FR-12 | out | Not part of this step |
| FR-13 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| FR-14 | out | Not part of this step |
| FR-15 | out | Not part of this step |
| FR-16 | out | Not part of this step |
| FR-17 | out | Not part of this step |
| FR-18 | out | Not part of this step |
| FR-19 | out | Not part of this step |
| FR-20 | out | Not part of this step |
| FR-21 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| FR-22 | out | Not part of this step |
| NFR-1 | out | Used here, home is another subgoal of G-BEHAVIOR |
| NFR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-3 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| NFR-4 | out | Not part of this step |
| NFR-5 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-6 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| NFR-7 | out | Not part of this step |
| NFR-8 | out | Not part of this step |
| NFR-9 | out | Not part of this step |
| NFR-10 | out | Not part of this step |
| NFR-11 | out | Not part of this step |
| STAB-1 | out | Not part of this step |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Language library, reader, writer, messages | real | Changed where the step needs it |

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
