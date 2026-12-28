# Prototype run 09: G-BEHAVIOR.EFFECT

Sign with: M-x requirement-sign

Drafted by the agent on 2026-12-28. `tls-addendum-effect.md` is approved and merged; the goal G-BEHAVIOR.EFFECT is Agreed. The round answers R-22 of the top-level spec and EO-1 of `goals/G-BEHAVIOR.EFFECT/goal.md`.

**Kind:** prototype
**Authorized by:** Mal'Dun Finsterschreck
**Date:** 2026-12-28
**Level:** mock-up
**Scope:** G-BEHAVIOR.EFFECT, R-22 and EO-1: the SysML forms behind decisions E-2, E-3, E-4, E-10, E-11 and E-13 (OC-2, OC-4; FR-2)
**Budget:** one agent session (Sonnet); the run stops there and reports
**Worktree:** .claude/worktrees/prototype-effect
**Branch:** prototype/effect (from goal/behavior.effect, at the commit of this run.md)

## Questions of the run
| # | Question | Form to try first | Decision it serves |
|---|---|---|---|
| Q-1 | Does the pilot accept a start value that a subclass redefines? | `attribute x : Integer default := 312;` in the general part, `attribute :>> x = 100;` and `attribute :>> x := 100;` in a subclass, and an `assign x := ...` in an action of the general part | E-4 |
| Q-2 | Does it accept a fixed choice with values? | `enum def Status :> String { enum OPEN = "active"; enum CLOSED = "inactive"; }`, an attribute of that type with `default := Status::CLOSED`, and `assign` of another member | E-13 |
| Q-3 | Which form of a call means "do that step here"? | in `action start` of the machine: `then perform ac.set { in time = time; }`; else `then action : AlarmClock::set { ... }` or another form the pilot accepts | E-10, E-11 |
| Q-4 | Can a step in the `state def` change a value of the machine itself? | `state def Usage { attribute count : Integer default := 0; action def start { ... then assign count := count + 1; } }` | E-2, E-3 |

## What the agent may do
- Work only inside the worktree. Write SysML by hand, and extend the throwaway `prototype/effect/effect.py` where that is quicker. Feed each form to the pilot (`snakeoil-pilot` image, podman) and record the exact answer: accepted, warning, or error with its text.
- Try other forms where the first one is refused, and say which one is closest in meaning, with the reading of SysML v2 it rests on.
- Write the report `prototype/rounds/09/prototype-report.md` with one row per question.

## What the agent may not do
- Change the top-level spec (only propose), touch `src/`, the goal's line of work, or protected material (`tests/acceptance`, `tests/helpers`, ...), install software, or change settings of the machine.
- Decide a question in place of maldun: a form that changes what the Python says (E-4, E-13 refused) comes back as a finding.
- Present the result as verified or approved. "The pilot accepts it" is not "it means what we want"; say what was read and what was checked.

## Stop rules
Stop at the budget, when a question cannot be answered with the pilot, or when something not allowed above is needed. Write the report either way.

## Assumptions for this run (change them before signing)
| ID | Question | Assumed |
|---|---|---|
| ASM-A | Is the translator changed? | no; hand-written SysML and the throwaway script only. Implement builds the translator |
| ASM-B | If Q-1 is refused | the agent tries `default :=` in both places and `:>> x default := 100`, reports all, and stops for maldun |
| ASM-C | If Q-2 is refused | names alone (the fallback of E-13), and the agent reports whether `doc` on each member keeps the value readable |
| ASM-D | Is the meaning of a call checked beyond the pilot's parse? | no; the agent writes which reading of SysML v2 it relies on, for a SysML reader to confirm |

## TLS fingerprint (the protected part)
| Fingerprint | Reason | Decided by | Date |
|---|---|---|---|
| 425ff9c0f9f6 | state this run starts from, with `tls-addendum-effect.md` (see Authorized by above) | – | 2026-12-28 |

## Validation plan
maldun goes through the report with the agent, one question after the other, and sees each pilot answer. Verdicts go into `validation.md`, one row per top-level item in scope (FR-2). A refused form goes back to the decision it serves; then Plan of EFFECT starts.
