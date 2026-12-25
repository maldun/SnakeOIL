# Goal G-BEHAVIOR.REPLAY – An example run is part of the model and agrees with it

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: A programmer writes down an example of how the system is used, step by step with the waiting in between, and the model keeps it and says where the example and the model disagree.
- Exit criterion: OC-1 to OC-5 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.replay
- Subgoals: –
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-22
- Note (2026-12-22): wished by maldun, text drafted by the agent. Comes after G-BEHAVIOR.EVENT and before G-BEHAVIOR.RUNS, which needs readable runs. Replaces the error of A-66 (REQ-SRD-127).
- Note (2026-12-25): maldun adds that a run can verify a requirement, see "Addition" below. The text above and OC-1 to OC-5 are unchanged since the agreement; the addition still has to be agreed.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the alarm clock with its example run (start with 5 seconds, wait 5 seconds, it rings, close), when it is translated, then the run is an element of the result with its steps in order, and other tools accept the result | FR-9, G-BEHAVIOR OC-6 |
| OC-2 | Given an example run that uses an event the system does not have, or leaves out a value the event needs, when it is translated, then the user is told the line and the reason, and nothing is written | FR-9, G-BEHAVIOR OC-4 |
| OC-3 | Given an example run that expects something the model does not do, when it is checked, then the user is told the first line where they disagree and the state the system is in there | FR-9, G-BEHAVIOR OC-6 |
| OC-4 | Given an example run that waits, when a person reads the language description, then it is clear whether a timer that ends exactly then has already gone off, and what happens when several end during one wait | FR-9 |
| OC-5 | Given the same model and run, when it is checked twice, then the answer is the same and comes without real waiting | FR-9, G-BEHAVIOR OC-5 |

## Addition: a run verifies a requirement (maldun, 2026-12-25, to be agreed)
An acceptance criterion about a sequence ("after the start with 5 seconds and 5 seconds of waiting, it rings") cannot be written as a `constraint`, which compares values of one moment. An example run can show it, if it says which requirement it is about. Background and tries: `ideas/outcomes-acceptance-notes.md` (branch `docs/idea-notes`).

**Decided by maldun:** it belongs to this goal, and a run keeps its `assert` lines; it does not return a `bool`. An `assert` also shows at which step the run failed.

Outcome criteria proposed by the agent, not in the table above until agreed:
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-6 | Given an example run that names the requirement it verifies, when it is translated, then the result says that this run verifies this requirement, and other tools accept the result | FR-9 |
| OC-7 | Given such a run, when it is checked, then the user is told for the requirement whether the run passed, and if not, the first `assert` that failed; and the message does not claim that the requirement always holds | FR-9 |

Form, a sketch of the agent (`verifies` is a proposal):
```python
@so.verifies(RingsOnTime)
def one_use(use: Usage) -> None:
    use.start(so.seconds(5))
    use.wait(so.seconds(5))
    assert use.state is Usage.Alarm
```

- The run points to the requirement; the requirement does not call the run. A `constraint` holds always, a run shows one course of events.
- `@requirement` on a function is taken: there the `return` is a condition that always holds (`ideas/alarm-clock-gaps.md`, gap 14).
- SysML: a `verification def` with steps, `verify requirement` and a verdict (`return verdict : VerdictKind = PassIf(...)`) is accepted by the pilot 2026-09.1 (tried by hand, 2026-12-25). How several `assert` lines become one verdict is open.

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.EFFECT, G-BEHAVIOR.EVENT | not built | A run sends events, waits, and sees the changes |
| Alarm clock of G-BEHAVIOR.SELF | real | The example; maldun's file, not edited by this goal |
| Proof prototype (`prototype/proof/`) | tried | It replays the run of the alarm clock with a solver; for one run with fixed values a solver is probably not needed |

## Open questions (Explore)
| Question | Proposal of the agent |
|---|---|
| Does this goal only read a run, or also replay it against the model (OC-3, OC-5)? | RESOLVED 2026-12-22: also replay (maldun agreed the goal on this condition). A run that nobody checks can be wrong unnoticed |
| Has a timer of 5 s gone off after waiting 5 s? | Yes |
| Several timers end during one wait | All go off in order, the rest of the time is carried on |
| What does an event do that the state does not mention? | Nothing, if the model says so (`None`); otherwise the run fails with the line |
| Form in SysML | Not tried yet; first task of the prototype |
| A run without a type (`def one_use(use):`) | Stays silent today (A-66, decision 2); to look at again |
| `use.start(...)` for editors and type checkers: `start` expects the part, not the machine | Open |
| Name of the mark that links a run to its requirement | `verifies`, after the word in SysML |
| May a run verify several requirements, and a requirement have several runs? | Yes to both |
| May a run verify a requirement that is only prose (an outcome)? | Yes; the run is then the only exact statement about it |
| Is a requirement without a run reported? | Not by the translator; a matter of the workflow |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Reading and replaying as two steps | open, to decide in Plan | Replaying is in scope and a risk of its own | 2026-12-22 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| FR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| FR-3 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-4 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-5 | out | Home is G-BEHAVIOR.EVENT; it holds for every step |
| FR-6 | out | Not part of this step |
| FR-7 | out | Not part of this step |
| FR-8 | out | Not part of this step |
| FR-9 | in | Example runs are part of a model that is complete enough to build from; the two builds stay with G-BEHAVIOR.RUNS |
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
| FR-23 | out | Not part of this step |
| FR-24 | out | Not part of this step |
| FR-25 | out | Not part of this step |
| FR-26 | out | Not part of this step |
| FR-27 | out | Not part of this step |
| FR-28 | out | G-CHECK |
| NFR-13 | out | Not part of this step |
| NFR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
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
| Language library, reader, writer, messages | real | Extended for runs |
| Replay of a run | real | New part |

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
