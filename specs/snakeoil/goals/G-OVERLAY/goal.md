# Goal G-OVERLAY – Python builds the model, the core translates it

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A programmer uses Python to build a model, also from data files, and gets a plain model that people can read and that the core translates without running anything.
- Exit criterion: OC-1 to OC-5 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/overlay
- Subgoals: G-OVERLAY.BUILD, G-OVERLAY.RULES, G-OVERLAY.PLAIN, G-OVERLAY.PROMISE, G-OVERLAY.INHERIT
- Status: Proposed
- Note (2026-12-22): drafted by the agent from maldun's answers. The items FR-24 to FR-27 and NFR-13 come from `tls-addendum-overlay.md` (approved 2026-12-22, NFR-12 there).
- Note (2026-12-26): maldun wants the overlay to add what the core demands: the value of a member or own port that a connection names, and a shared port definition for `Port[...]` ports that are bound (A-84, proposed). Collected in `ideas/overlay-notes.md`, last section; which subgoal takes it is open.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the engine and car pair written with names through a module, when it is processed, then the plain models name the engine directly and give the same result as the pair written with single names | FR-23, FR-2, FR-24 |
| OC-2 | Given a data file with three sensors and a model that builds a part and a requirement for each, when it is processed, then the plain model holds all six with the numbers of the data file and a person can read it; a fourth sensor needs no change to the model | FR-1, FR-2, FR-25 |
| OC-3 | Given code that tries to read outside the project, delete a file, or reach the network, when it is processed, then it is stopped with a message naming the place, nothing is written, and nothing outside has changed; and processing the same model with the same data and seed twice gives the same plain model, unless it read the clock or used chance that no seed repeats, which the plain model says; on request time and chance are refused | NFR-2, NFR-3, NFR-7, NFR-9, NFR-13 |
| OC-4 | Given a step that uses a function of a Python module, when its promise is missing, then the user is told where; with the promise, the result shows it as not proven | FR-21, FR-13, FR-26 |
| OC-5 | Given a plain model that still contains a Python feature, when it is translated, then it is refused with file and line, and nothing of it has run | NFR-3, FR-13, FR-27 |

## Findings taken over
From the verification of G-BEHAVIOR.DEMAND, moved here by maldun (chat, 2026-12-25). Details: `verification-report-g-behavior-demand-7.md` and `-8.md`; the points without a number: `implementation-log.md`, T-73 and T-74. The subgoal of each is set in Plan.

| Finding | What the overlay does today | To do |
|---|---|---|
| V-33 | A requirement class whose `@requirement` was forgotten is left out: exit code 0, no message | first of these, because the mistake is easy to make; needs a requirement |
| V-32 | Loses a requirement class without a message in three forms: a class below `Requirement` inside a class without a base; a class made in a helper that a copied statement runs, with no building code after it; a class that a helper of an imported file makes with `type(...)`. The last two give a warning, but about something else. A part is lost in the first and the last form, too (no requirement covers that) | message, or write it (REQ-DGN-041) |
| T-73, two forms | Loses a requirement function that an imported file marks when the named file calls it, and a `requirement(...)` of the named file on something of an imported file | message, or write it (REQ-DGN-041) |
| V-35 | `limits` called through `exec`, `eval` or a thread is lost without a message | message |
| V-34 | "too large or too deeply nested" names no requirement and no line | A-81 (decision 7) and REQ-DGN-041 contradict each other: settle the text, then the message |
| T-74, speed | Walks the syntax tree again for each requirement class with a rule: 200 classes take about 20 s | walk it once |
| T-73, messages | Some refusals name another thing than the requirement, or give the line of the building statement | name the requirement and its line (REQ-DGN-041) |
| V-37, overlay part | Rules of the overlay that no test guards (list in the report) | unit tests |
| V-39 (report 8) | No test notices when classes without a mark are no longer followed (`_note_derived`); the code is right where probed | one unit test |

Proposed by the agent, for Plan: one general rule in place of single forms. Whatever the overlay leaves out and could be part of the model gets a message.

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-IMPORT.PAIR | real | Imports between plain models; `module_names.py` of prototype round 04 |
| G-BEHAVIOR.UNSAFE | stand-in until built | Form of a promise (FR-21); only OC-4 needs it |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Four subgoals in this order: BUILD (sensors from a data file, OC-2), RULES (OC-3), PLAIN (strict core and names through a module, OC-1 and OC-5), PROMISE (OC-4) | split (maldun) | BUILD first because it holds the main risk: getting finished rules out of running code. PROMISE last because it needs G-BEHAVIOR.UNSAFE. Until RULES is done, only our own models are processed | 2026-12-22 |
| INHERIT: inheritance between requirements is resolved by the overlay | split (maldun) | The core stays clear; for later, place in the order open | 2026-12-24 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | partly: editors see definitions built at run time only in the plain model |
| FR-2 | in | The plain model is what is translated |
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
| FR-13 | in | Messages name the place in the model the programmer wrote |
| FR-14 | out | Not needed for this goal |
| FR-15 | out | Not needed for this goal |
| FR-16 | out | Not needed for this goal |
| FR-17 | out | Not needed for this goal |
| FR-18 | out | Not needed for this goal |
| FR-19 | out | Not needed for this goal |
| FR-20 | out | Not needed for this goal |
| FR-21 | in | partly: the promise for functions of Python modules; marked code itself is built by G-BEHAVIOR.UNSAFE |
| FR-22 | out | Not needed for this goal |
| FR-23 | in | Moves here from G-IMPORT.PAIR when this goal is agreed |
| FR-24 | in | Subgoals BUILD and PLAIN |
| FR-25 | in | Subgoal BUILD |
| FR-26 | in | Subgoal PROMISE |
| FR-27 | in | Subgoal PLAIN |
| FR-28 | out | G-CHECK |
| NFR-13 | in | Subgoal RULES |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | out | Not needed for this goal |
| NFR-2 | in | Same model and data, same plain model |
| NFR-3 | in | Nothing is written when a rule is broken |
| NFR-4 | out | Not needed for this goal |
| NFR-5 | out | Not needed for this goal |
| NFR-6 | out | Not needed for this goal |
| NFR-7 | in | Code of a model has no network |
| NFR-8 | out | Not needed for this goal |
| NFR-9 | in | Code of a model reads only named places |
| NFR-10 | out | Not needed for this goal |
| NFR-11 | out | Not needed for this goal |
| STAB-1 | out | Not needed for this goal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Overlay | real | New part |
| Reader | real | Becomes strict |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `tls-addendum-overlay.md`, `ideas/overlay-notes.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
