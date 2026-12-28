# Goal G-OVERLAY.BUILD – Python code builds definitions from a data file

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-OVERLAY
- Statement: A programmer builds parts and requirements from a data file with Python code and gets a plain model that a person can read.
- Exit criterion: OC-1 to OC-4 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/overlay.build
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): step 1 of four, order decided by maldun. Main risk: finished rules out of running code. Until RULES is done, only our own models are processed.
- Note (2026-12-25): OC-4 added at maldun's request (chat); the wording is the agent's draft. Idea and findings: `ideas/overlay-notes.md`, "Connections built by code". `connect` between ports can be done as it is; `bind` needs G-CONNECT.VALUE, `>>` needs G-CONNECT.LINK.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a data file with three sensors (name, unit, limit) and a model that builds a part and a requirement for each, when it is processed, then the plain model holds three parts and three requirements with the numbers of the data file, and the reference tooling accepts the result | FR-1, FR-2, FR-25 |
| OC-2 | Given a fourth sensor in the data file, when the model is processed again, then the plain model has it too and the model was not changed | FR-2, FR-25 |
| OC-3 | Given code in the model that fails, or a rule that cannot be read back, when it is processed, then the user is told file, line and reason, and nothing is written | NFR-3, FR-13 |
| OC-4 | Given parts and a list of their connections, when the model is processed, then the plain model holds one connection per pair, between the right parts; and an end that is no member of the enclosing part is reported with its place, and nothing is written | FR-2, FR-25, NFR-3, FR-13 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator and reference tooling of G-MVP | real | Translates the plain model |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Editors and style checkers still work on the model |
| FR-2 | in | Same meaning in the plain model |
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
| FR-13 | in | Place in the model the programmer wrote |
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
| FR-24 | in | partly: the plain model is written and translated; names through a module are in PLAIN |
| FR-25 | in | Own item of this subgoal |
| FR-26 | out | Not part of this subgoal |
| FR-27 | out | Not part of this subgoal |
| FR-28 | out | G-CHECK |
| NFR-13 | out | Not part of this subgoal |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | out | Not part of this subgoal |
| NFR-2 | out | Not part of this subgoal |
| NFR-3 | in | Nothing written on a failure |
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
| Overlay: run, read back, write the plain model | real | New part |
| Rules for running code | stand-in | Not enforced yet; built by RULES |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `prototype/rounds/05/run.md`, waits for authorization |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
