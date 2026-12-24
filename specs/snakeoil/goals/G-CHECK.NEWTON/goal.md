# Goal G-CHECK.NEWTON – A square root whose correctness is proved from its model

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CHECK
- Statement: The square root by Newton's method is described in one model with its formula, its procedure and its claims; every claim is proved or the user is told that it is not.
- Exit criterion: OC-1 to OC-7 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/check.newton
- Subgoals: –
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-23
- Note (2026-12-24): OC-7 added with maldun's yes in chat, after the agreement, because NFR-14 came into the scope.
- Note (2026-12-23): scope of FR-21 and FR-28 changed at maldun's request, after the agreement: a claim that is only stated is not in this goal.
- Note (2026-12-22): asked for by maldun, text drafted by the agent. Ideas of maldun: one class for the method and its theorems, `for ... else`, generators; the theorem is written in the language and its proof has to be found. No input for G-BEHAVIOR.MINISIM, which starts in a fresh context.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the method as a model, when a person reads it, then they find in one place what goes in, what comes out, what is assumed, how one step is calculated, when it stops and what it guarantees; and all of this is in the translated result | G-CHECK OC-3, FR-4 |
| OC-2 | Given the claim that the error shrinks with every step, for any number of steps, when it is checked with its proof, then it is reported as proved, together with what was assumed and that it holds for exact numbers | G-CHECK OC-3 |
| OC-3 | Given a claim whose proof is missing, has a gap, takes something for granted that is not listed, or was made for an earlier version of the formula, when it is checked, then the run stops and names the claim and the reason | G-CHECK OC-3, NFR-3 |
| OC-4 | Given assumptions that no number can meet, when the model is checked, then the user is told, and no claim counts as proved | G-CHECK OC-3, NFR-3 |
| OC-5 | Given the numbers 2, 3 and 20 000 000 000, when the claims are tried with ordinary computer numbers, then the user sees which claim fails through rounding, for which number and at which step | G-CHECK OC-4 |
| OC-6 | Given a number for which the wanted accuracy is not reached within the allowed steps, when the method ends, then the model says what happens, and the last guess is not passed off as a good result | G-CHECK OC-3, NFR-3 |
| OC-7 | Given a proof that tries to read a file of the user, to reach the network, or to replace the claim by an easier one, when it is checked, then the claim is not shown as proved, the user is told so, and nothing outside the check has changed | G-CHECK OC-5, NFR-14 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.DEMAND | not built | `if`, `assert`, `return True` in a claim |
| G-BEHAVIOR.EFFECT | not built | Only for the procedure; repetition is missing there |
| Experiment `prototype/theorem/` | tried | Two claims proved from the class; shows that OC-2 can be reached |
| FR-28 | approved 2026-12-23 | `tls-addendum-proved-calculations.md`, merged |

## Open questions (Explore)
| Question | View of the agent |
|---|---|
| How are inputs, outputs and the result marked in the class? | Tried 2026-12-23: inputs are fields marked `Input`, the result is what the method `result` returns; the iteration is a member of its own (`guesses`) |
| What says "after n steps"? | A generator with `enumerate` in the claim (tried) |
| What says that the steps were not enough? | `for ... else` with `break`, then `return None` (idea of maldun, tried 2026-12-23) |
| How does a claim about the sequence reach the procedure? | Tried 2026-12-23: a dedicated iteration (idea of maldun) for `for` and for `next`; the link is proved once in the library. `explore-findings.md`, section 6 |
| What is the output called? | Decided 2026-12-24 (maldun): the author gives it a name, because `result` is taken in SysML; how it is marked: Plan |
| Is the wanted accuracy relative or absolute? | Relative: an absolute one of 1e-9 is never reached for 20 000 000 000 |
| Which prover? | Decided 2026-12-23 (maldun): z3 for the assumptions, an interface for the prover; the spike between Lean 4 and Rocq is done, `explore-findings.md`, section 7. Decided 2026-12-24 (maldun): Lean 4.15 with its Mathlib for the proof of concept, Rocq second; versions are managed by MIACode (section 12) |
| Is rounding proved too, or only tried? | Only tried here (OC-5); a proof is a goal of its own |
| Names: `VerifiedSystem`, `@so.theorem`, `@verified` | Decided 2026-12-23 (maldun): `VerifiedSystem`, `Input`, `@theorem` |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Skill for a coder that finds proofs | open, proposed as a follow-up | It should be written from what this goal teaches | 2026-12-22 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not part of this subgoal |
| FR-2 | out | Not part of this subgoal |
| FR-3 | out | Not part of this subgoal |
| FR-4 | in | partly: claims about a calculation |
| FR-5 | out | Not part of this subgoal |
| FR-6 | out | Not part of this subgoal |
| FR-7 | out | It is about states; replaced by FR-28 on 2026-12-23 as announced |
| FR-8 | out | Not part of this subgoal |
| FR-9 | out | Not part of this subgoal |
| FR-10 | out | Not part of this subgoal |
| FR-11 | out | Not part of this subgoal |
| FR-12 | out | Not part of this subgoal |
| FR-13 | in | The message names the claim and its place |
| FR-14 | out | Not part of this subgoal |
| FR-15 | out | Not part of this subgoal |
| FR-16 | out | Not part of this subgoal |
| FR-17 | out | Not part of this subgoal |
| FR-18 | out | Not part of this subgoal |
| FR-19 | out | Not part of this subgoal |
| FR-20 | out | Not part of this subgoal |
| FR-21 | out | Every claim needs a proof here; promises are in G-BEHAVIOR.UNSAFE (maldun, 2026-12-23) |
| FR-22 | out | Not part of this subgoal |
| FR-23 | out | Not part of this subgoal |
| FR-24 | out | Not part of this subgoal |
| FR-25 | out | Not part of this subgoal |
| FR-26 | out | Not part of this subgoal |
| FR-27 | out | Not part of this subgoal |
| FR-28 | in | partly: claims with a proof; claims that are only stated are not in this goal (maldun, 2026-12-23) |
| NFR-13 | out | Not part of this subgoal |
| NFR-14 | in | A proof is foreign code; checking it must do no harm |
| NFR-1 | out | Not part of this subgoal |
| NFR-2 | out | Not part of this subgoal |
| NFR-3 | in | A claim without a valid proof stops the run |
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
| Class for a method, reader and writer | real | New forms of the language |
| Verifier for claims | real | New part; runs the prover, a proof file is foreign code |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `tls-addendum-model-checking.md` (approved 2026-12-24), `explore-findings.md`, `prototype/newton/`, `prototype/iteration/`, `prototype/theorem/`, `ideas/algorithms-notes.md`, `ideas/formal-checks-goal-notes.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
