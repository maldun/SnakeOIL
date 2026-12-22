# Prototype PROOF: does the alarm clock work as specified?

Throwaway, written by the agent on 2026-12-22 at maldun's request, for G-BEHAVIOR and the later G-CHECK (`ideas/formal-checks-goal-notes.md`, layers 1 and 2). It shares no code with `src/`.

**Answer: yes, if `start` is not given a negative time.** Two tools say so independently: z3 proves it for every time, TLC finds no fault for whole seconds from 1 to 12.

| File | What it is |
|---|---|
| `alarm_clock_with_rules.pyoil` | maldun's model, plus seven rules in draft forms and `assert time > 0` in `start` (a guess). maldun's own file is not changed |
| `prove.py` | reads the model, asks z3 |
| `tla.py` | reads the same model, writes TLA+, asks TLC |
| `AlarmClock.tla` | the TLA+ that `tla.py` made; never edited by hand |
| `compare.py` | both tools on the model, 13 planted bugs and one harmless change |

Run from this folder: `python3 prove.py alarm_clock_with_rules.pyoil`, `python3 tla.py alarm_clock_with_rules.pyoil`, `python3 compare.py alarm_clock_with_rules.pyoil` (about 40 s). Needs `z3`; for TLA+ also Java and `third_party/tla/tla2tools.jar` (release v1.7.4 of github.com/tlaplus/tlaplus, SHA-256 `936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88`, computed after the download; the release page gives none to compare with).

## z3 and TLA+ compared
| | z3 | TLA+ with TLC |
|---|---|---|
| The model | all six rules it can read are proved, for every time | all seven rules hold, 465 situations, 1 to 12 s |
| "The alarm rings sooner or later" (REQ-AC-007) | cannot say it | holds; found broken in 2 of the bugs |
| 13 planted bugs | all noticed | all noticed |
| z3 proves a rule and TLC finds it broken | never | |
| z3 cannot prove a rule and TLC says it holds | once | |
| A failure is shown as | one step, which may start from a situation that never occurs | the way there from the beginning |
| Time taken | about 5 s | about 2 s |

The one difference is no contradiction. z3 looks at one step from any situation that the proved facts allow. In the bug "start forgets the time" the rule REQ-AC-005 stays true, because the time is then always 10, but no proved fact says so. So `prove.py` says "UNPROVED", not "refuted", and TLC tells whether a rule is really broken.

**Helper facts.** At first there were six such differences, and a true rule that stood alone was often unproved, because it leaned on facts nobody had written down. Now the prover guesses simple facts for every state (the value of each fixed choice, equal times, the end of the timer, what `start` demands), keeps those it can prove, and uses them. It names only their number.

**What follows:** z3 as the first check, because it covers every value; TLC for "sooner or later", and to explain what z3 cannot prove.

## What was found in the model
- **A negative time**: without the added `assert`, `start(-2)` is allowed; REQ-AC-005 and 006 break (both tools). The alarm then starts at once. 0 would do no harm.
- **Four open cases**: `close` in `Idle` and in `CountDown`, `start` in `CountDown` and in `Alarm`.

## Draft forms of rules (gap 11)
A requirement is a function, or a class with `def constraint(self, u: Usage)` that may have values of its own and stricter versions (both decided by maldun, gaps 14 and 15); `lambda` and `@staticmethod` work too. A function without decorator that only returns something can be shared by rules.

A rule says what it demands with `if` and `assert` and ends with `return True`, or with one `return condition`, where `b if a else True` is possible (gap 18). Both mean "always"; `so.always(...)` may be written but is not needed. `return True` has to be written; nothing supplies it. Short names, `from snakeoil import always as T` (gap 17), are read too. A rule with several asserts is reported by line: `REQ-AC-001:60`.

The words in a rule are drafts: `u.state`, `u.elapsed`, `u.last_step(Usage.start).time`, `so.at(Usage.sound, ...)`, `so.leads_to(..., ...)`, and `subject = Usage` (a machine; today only a part). In an `assert` that names a parameter the prototype sees a condition on the caller (else the step does not happen); in any other it sees something to be proved. maldun decided that rules stand in the model and the two forms of a requirement, not these words.

An event that a state does not mention gives a warning. `@so.on("start", CountDown, None)` with `pass` says that nothing happens there (gap 12, decided by maldun).

`if use.state is Usage.A: assert use.next_state is Usage.B` (or `in (Usage.B, Usage.C)`) says that A is left sooner or later, and only to B (gap 20, decided by maldun as the normal form; `leads_to` stays for the rest).

`if use.current_step is Usage.sound: assert ...` says the same as `return so.at(Usage.sound, ...)` (gap 19, decided by maldun; `==` is read too). `so.at(step, ...)` looks at the moment just **before** the step: in `so.at(Usage.start, ...)`, `u.last_step(Usage.start).time` is the time of the start before.

## What the result rests on
1. The seven rules were read by the agent from the texts of the model. maldun has not confirmed them.
2. The meaning of the language is not written down yet. Both tools assume the same: what a step does not mention stays the same; a timer starts when its state is entered; time cannot pass beyond the end of a timer; steps take no time; an event that a state does not name does not happen there. **A wrong assumption would be in both.**
3. Both read the model with the same reader (`read` in `prove.py`); a mistake there would be in both too.
4. In TLA+, `sound` and the passing of time are assumed not to be put off for ever (fairness).
5. The proof is about the model, not about a program built from it. A real clock is late by a little.
