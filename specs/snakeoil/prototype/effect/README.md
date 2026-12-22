# Prototype EFFECT: the step "close" as SysML

Throwaway, written by the agent on 2026-12-22 for G-BEHAVIOR.EFFECT. It is a separate script and shares no code with `src/`. Question: can a step written in plain Python become real SysML elements instead of a comment?

Run: `python3 effect.py close_method.pyoil`

**Answer: yes, for assignments, `+=`, `if`/`else` and a precondition.** The pilot accepts the result.

## Three places for the step
| Variant | SysML | Pilot | `mypy --strict` |
|---|---|---|---|
| `close_method.pyoil`: a method of the part, with `self` | `action close` inside the part, `assign current := null;` | accepted | clean |
| `close_function.pyoil`: a function of its own, with `p: Pomodoro` | `action def close` with `inout ref part p` | accepted | clean |
| `close_machine.pyoil`: a function inside the state machine, as in the sketch | `action def close` inside the state definition | accepted | **error**: `self` missing; needs `@staticmethod` (D-10) |

Proposal: the method of the part. It is ordinary Python, and the machine then only says *when* something happens.

## What accepted does not mean
The pilot accepted two versions whose meaning was wrong; both were found by reading, not by a check. They rest on the agent's reading of SysML v2 and need a SysML reader.
1. **Start values.** `= 0` and `default = 0` bind a value; a value that a step changes needs `:= 0`, an initial value. Today's translator writes `= ` (`attribute limit : Real = 30.0;`), which was fine while nothing could change. With effects it must know which attributes a step changes.
2. **Preconditions.** `assert constraint` in the body of an action holds for the whole action, but "close" itself makes the rule false. It is now a first step of its own (`action needs`). When events come (step 2), it may belong into the condition of the transition instead.

## Who catches which mistake
| Mistake | Caught by |
|---|---|
| `status = 42` | mypy; the pilot accepts it |
| The two lines of "close" swapped | mypy (`None` has no `status`) |
| `assert ... is not None` left out | mypy |
| `for`, `while`, a call, a local variable, `len(...)`, `@effect` left out | the prototype, with file and line |

So the type check has to be part of the rules: without it two of these mistakes reach the SysML unnoticed.

## Not done
No events, timers, lists or unsafe steps; no docstrings; no check that a name in a step exists (the pilot does that); nothing is proven about the rules. Mypy ran with a stand-in for `effect`, which the language library does not have.
