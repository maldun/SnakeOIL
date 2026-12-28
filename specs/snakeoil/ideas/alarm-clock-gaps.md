# Notes: gaps in the language found with the alarm clock (for G-BEHAVIOR.SELF, OC-4)

2026-12-22, written by the agent from the chat with maldun about `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil`. maldun chose several forms on purpose, after `pomodoro-sketch.pyoil`, to find gaps. No requirements yet; the goals named below are proposals.

## Decided by maldun
- The mark stays `@effect`, also for a method such as `set` that no event calls. Meaning (wording of the agent): it says *that* a step changes data; `@on` and `@after` say *when*. SysML uses "effect" only for what happens on a transition, so the documentation has to state this.
- Getters: yes, as `@property` with a single `return`: a value calculated from others.
- Setters: no, not for now. An assignment could then change several things unseen; they can be added later without breaking models.
- Limits on a value are stated as a rule, `always(...)`, which holds for every change.

- Rules about a machine stand **in the model**, not in a file beside it (gap 11). Draft forms: `prototype/proof/alarm_clock_with_rules.pyoil`.
- Two forms of a requirement: a **function** with `@so.requirement(id="...")` for simple ones, a **class** for more complex ones, with `def constraint(self, u: Usage) -> bool`: `self` is the requirement with its own values, `u` is what it is about. First idea of maldun: `class MyReq(subject_class)` with `self` as the subject; not taken, because it says "is a clock", because an own value hides one of the subject without a message, and because the base class is needed for stricter versions.
- "If a, then b" in a requirement (2026-12-22): the proper alternatives to `implies(a, b)` are `if a: assert b` followed by `return True` outside the `if`, and `b if a else True`. The author writes `return True`; the decorator does not supply it and does not change what the function returns, because that could have side effects in the long run.
- "Always" is understood in a requirement (2026-12-22), for `assert` and for a plain `return condition`; `always(...)` stays possible (REQ-LIB-011: it only returns its argument). Sentences that are not always true need another form: "sooner or later" (`leads_to`), "at the start" (no form yet), "it is possible that" (an example run). Written as a plain rule by mistake they come out too strict, so the provers refute them; they are not accepted silently.
- `close` cancels a running countdown (maldun, 2026-12-22). REQ-AC-008 therefore allows Alarm or Idle after CountDown.
- The alarm clock is no longer a blind test (`goals/G-BEHAVIOR.SELF/goal.md`).

## Something is lost without a message (most urgent)
- **An example run disappears.** A function at the top level such as `one_use` is dropped: exit code 0, no warning, nothing in the SysML. Tried with a small part and a run, in the core (`goal/behavior` and `prototype/overlay`) and in the overlay (round 06). It contradicts NFR-3. The silence was decided on 2026-11-24 (REQ-SRD-027), before there were example runs. Regression test: `tests/unit/test_example_runs.py` (red). Fix proposed in `amendment-a66-example-runs.md`: an error until runs have a meaning (RUNS).

## Gaps
| # | Gap | State today | Proposed home |
|---|---|---|---|
| 1 | `Enum` as the type of an attribute | Core: "unsupported base class 'Enum'"; overlay: "undefined type 'Status'" | EFFECT (its prototype reads it) |
| 2 | `effect`, `on`, `after`, `seconds` | Not in the library | EFFECT, EVENT |
| 3 | A duration as type and value: `so.attribute[so.seconds] = so.seconds(10)`, `time: so.seconds` | Not settled; possible in Python if `seconds` is a class | EVENT |
| 4 | `@after(time, From, To)` as a decorator with an effect | The sketch shows `after` only without an effect | EVENT |
| 5 | The time of a timer changes while it runs | Not settled: old or new time? | EVENT |
| 6 | An event that goes out ("it rings") | No form; `on` is only for events that come in. Idea: `class Ring(so.Event)`, `so.send(Ring())` | EVENT |
| 7 | A step calls another `@effect` (`ac.set(time)`) | The EFFECT prototype refuses every call. Proposal: allowed, but not in a circle | EFFECT |
| 8 | In which states a method of the part may be called | Not settled; the sketch has the same question for `add` | EVENT |
| 9 | A value calculated from others (getter, `@property`) | Core refuses `@property` and also `a - b` as a default value. SysML has `attribute x = a - b;` | EFFECT |
| 10 | The language of example runs: `wait`, `state`, sending events, calling methods of the subject | Used in the sketch, defined nowhere | RUNS |
| 11 | A rule about the active state or the time passed ("in `Alarm` the alarm is on") | `always(...)` sees only the attributes of the subject. Found while proving the alarm clock (`prototype/proof/README.md`) | EVENT, later the formal checks |
| 12 | What an event does in a state that does not name it | Not silently (maldun, 2026-12-22): a **warning** for each event and state that the model does not mention. To say that nothing happens (idea of maldun: `None` and `pass`; form decided 2026-12-22): `@so.on("start", CountDown, None)` on a function with only `pass`, without `@so.effect`; several such lines may stand on one function. `None` means no step: the state stays and the time goes on. `@so.on("start", CountDown, CountDown)` is a step and starts the time again, which breaks REQ-AC-008. Works in the proof prototype | EVENT |
| 13 | A rule shared by several requirements: `def upper(x, bound): return so.always(x <= bound)`, then `constraint = lambda u: upper(u.elapsed, 5)` | Question of maldun. Core and overlay refuse the call. The proof prototype puts the text of the function in place of the call. Without `lambda`, `upper(Clock.elapsed, 5)` is worked out at once from the start values and only `True` is left | Overlay: it writes the finished rule into the plain model |
| 14 | A requirement as a function: `@so.requirement(id="...")` on `def never_both_on(u: Usage) -> bool:` with a text and one `return` | Decided, see above. Works in the proof prototype only. mypy finds a misspelt name in it, in a `lambda` it does not. The core has to tell it from an example run (REQ-SRD-127) | The requirement forms of the core |
| 15 | A requirement as a class with `def constraint(self, u: Usage) -> bool`, values of its own (`self.longest`) and stricter versions by inheritance | Decided, see above. Works in the proof prototype only; the core says "has no subject". In SysML the value has to be written `default =`: the pilot refuses a stricter version of a value written with `=` | The requirement forms of the core |
| 16 | Arrows on states for `implies`: `Usage.Idle >> (x)`, `Usage.Alarm << (x)` | **Dropped** 2026-12-22 in favour of gap 18: two traps with parentheses, and `>>` stays free for transitions | none |
| 17 | Short names chosen by the user: `from snakeoil import always as T` | Idea of maldun, agreed 2026-12-22. Core and overlay refuse the name today; the proof prototype takes it | Overlay: writes the full name into the plain model, as it does for `so.always` |
| 18 | "If a, then b" in plain Python instead of `implies(a, b)`: `if a: assert b` and then `return True` outside the `if`, or `b if a else True` in one line | Decided, see above. `else False` would mean `a and b` (both provers refute it). An assert that fails raises an error, the function never returns `False`; `python -O` switches asserts off. `at` and `leads_to` still need `return`. Works in the proof prototype | The requirement forms of the core, or the overlay (writes `always(implies(...))`) |
| 19 | A rule about the moment of a step: `if use.current_step is Usage.sound: assert use.elapsed >= use.last_step(Usage.start).time`, then `return True` | Idea of maldun (`use.at == Usage.sound`), because `so.at(Usage.sound)` and `so.last(...)` do not say which machine is meant; names decided by maldun 2026-12-22: `current_step` and `last_step` (explicit is better than implicit). Mirrors `use.state is Usage.Idle`. The step is about to happen, its effect is not yet there. The other way round (`if condition: assert use.current_step is ...`) is a different rule; the proof prototype refuses it. Trap: `use.sound` instead of `Usage.sound` is never true in Python and no type checker finds it. Works in the proof prototype, `so.at` too | The library gets `current_step` and `last_step` on `StateMachine`; else as gap 18 |
| 20 | "Sooner or later" in the same form as the other rules: `if use.state is Usage.CountDown: assert use.next_state in (Usage.Alarm, Usage.Idle)`, then `return True` | Idea of maldun (`so.next(use.state) == Usage.Alarm`); decided 2026-12-22 as the normal form, spelled `use.next_state`; `leads_to` stays for the cases where the way there does not matter. Says two things: the state is left some day, and only into the states named. Stricter than `leads_to`, which allows a detour through another state. Works in the proof prototype, only for `if use.state is ...` | The library gets `next_state` on `StateMachine`; else as gap 18 |

Names through a module (`so.Part`, FR-23) are no gap: the overlay prototype turns them into plain names.

### To gap 9: getters
- The idea of getters and setters came from maldun; decided above.
- Details proposed by the agent: a getter changes nothing and nobody assigns to it.
- For mypy `AlarmClock.remaining` on the class is a `property`, not a duration: `after(AlarmClock.remaining, ...)` needs care.

### To gap 10: what `wait` has to settle
| Question | Proposal of the agent |
|---|---|
| After `wait(5)` with a timer of 5 s, has it fired? | Yes |
| Several timers run out in one `wait` | All fire in order, the rest of the time is carried on |
| Real or simulated time | Simulated; a build then needs a clock that a test can move |
| `use.start(...)`, `use.set(...)` for editors and mypy | Open: `set` does not exist on `Usage`, and `start` expects an `AlarmClock`, not a `Usage` |

## Messages the language should give
Mistakes made while writing the model, by accident or on purpose:
- A text as the start value of a fixed choice (`Status = "inactive"`): an error, no silent conversion.
- A name without its module (`attribute` instead of `so.attribute`): Python's `NameError` is enough; guessing it would go against FR-1.
- An attribute that is set but never read (`run_time`, before `after` used it): a warning would have shown that the timer was not connected.
- A run that sends an event the machine does not have (`use.sound()`, now that `sound` starts by `after`): an error.

## How far this was checked
Tried: the translator, the overlay (round 06) and small test models. The machine and the run of the alarm clock were only read, because gap 2 stops every tool. Nothing here was tried with the pilot.
