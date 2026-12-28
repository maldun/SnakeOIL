# Goal G-CHECK – What a model claims is checked before anyone builds from it

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A person learns from the model itself whether its rules hold, whether they contradict each other, and which of its claims are proved and which are only stated.
- Exit criterion: OC-1 to OC-5 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/check
- Subgoals: G-CHECK.NEWTON
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-24
- Note (2026-12-22): drafted by the agent as the parent of NEWTON, which maldun asked for; candidate goal of the top-level spec until now. Only NEWTON is worked out; the rest is a frame.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given two rules that contradict each other, when the model is checked, then both are named; given rules that fit together, none is reported | FR-6 |
| OC-2 | Given the alarm clock with its eight rules, when it is checked, then each is reported as proved; given a changed step that breaks one, then the rule is named with an example of how it comes to that | FR-7, FR-13 |
| OC-3 | Given a numerical method with its claims, when it is checked, then the person sees for each claim whether it is proved, and a claim without a valid proof stops the run | FR-28, FR-4, FR-13 |
| OC-4 | Given a claim that is only stated, when the result is read, then nobody can take it for proved | FR-21, NFR-3 |
| OC-5 | Given a proof that tries to read a file of the user, to reach the network, or to replace the claim by an easier one, when it is checked, then the claim is not shown as proved, the user is told so, and nothing outside the check has changed | NFR-14 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.DEMAND, EFFECT, EVENT | not built | Rules, steps and events to check; NEWTON needs only DEMAND |
| Proof prototypes (`prototype/proof/`, `prototype/theorem/`) | tried | No code is taken over |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| NEWTON: a numerical method with its claims (OC-3) | split, asked for by maldun | A risk of its own; needs no states and no events | 2026-12-22 |
| Rules about a machine, "sooner or later" included (OC-2); contradictions (OC-1) | open, proposed as two more subgoals | OC-2 has to wait for EVENT, OC-1 does not | 2026-12-22 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not needed for this goal |
| FR-2 | out | Not needed for this goal |
| FR-3 | out | Not needed for this goal |
| FR-4 | in | partly: claims about a calculation and `next_state`, `leads_to` |
| FR-5 | out | Not needed for this goal |
| FR-6 | in | Own item of this goal |
| FR-7 | in | Own item of this goal |
| FR-8 | out | Not needed for this goal |
| FR-9 | out | Not needed for this goal |
| FR-10 | out | Not needed for this goal |
| FR-11 | out | Not needed for this goal |
| FR-12 | out | Not needed for this goal |
| FR-13 | in | A failed check names the place in the model |
| FR-14 | out | Not needed for this goal |
| FR-15 | out | Not needed for this goal |
| FR-16 | out | Not needed for this goal |
| FR-17 | out | Not needed for this goal |
| FR-18 | out | Not needed for this goal |
| FR-19 | out | Not needed for this goal |
| FR-20 | out | Not needed for this goal |
| FR-21 | in | partly: proved and only stated are told apart |
| FR-22 | out | Not needed for this goal |
| FR-23 | out | Not needed for this goal |
| FR-24 | out | Not needed for this goal |
| FR-25 | out | Not needed for this goal |
| FR-26 | out | Not needed for this goal |
| FR-27 | out | Not needed for this goal |
| FR-28 | in | Own item of this goal |
| NFR-13 | out | Not needed for this goal |
| NFR-14 | in | A proof is foreign code; checking it must do no harm |
| NFR-1 | out | Not needed for this goal |
| NFR-2 | out | Not needed for this goal |
| NFR-3 | in | A run without a valid proof does not look successful |
| NFR-4 | out | Not needed for this goal |
| NFR-5 | out | Not needed for this goal |
| NFR-6 | out | Not needed for this goal |
| NFR-7 | out | Not changed by this goal: checks run on the machine of the user |
| NFR-8 | out | Not needed for this goal |
| NFR-9 | out | Not needed for this goal |
| NFR-10 | out | Not needed for this goal |
| NFR-11 | out | Not needed for this goal |
| STAB-1 | out | Not needed for this goal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Verifier | real | New part, a step of its own; the core translator still runs nothing |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal        | Agreed by                  | Date |
|----------------|----------------------------|------|
| G-CHECK.NEWTON | [x] Mal'Dun Finsterschreck | 2026-12-24     |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `ideas/formal-checks-goal-notes.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
