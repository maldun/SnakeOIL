# Notes: gaps in the language found with the alarm clock (for G-BEHAVIOR.SELF, OC-4)

2026-12-22, written by the agent from the chat with maldun about `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil`. maldun chose several forms on purpose, after `pomodoro-sketch.pyoil`, to find gaps. No requirements yet; the goals named below are proposals.

## Decided by maldun
- The mark stays `@effect`, also for a method such as `set` that no event calls. Meaning (wording of the agent): it says *that* a step changes data; `@on` and `@after` say *when*. SysML uses "effect" only for what happens on a transition, so the documentation has to state this.

## Something is lost without a message (most urgent)
- **An example run disappears.** A function at the top level such as `one_use` is dropped: exit code 0, no warning, nothing in the SysML. Tried with a small part and a run, in the core (`goal/behavior` and `prototype/overlay`) and in the overlay (round 06). It contradicts NFR-3. Needed first: a failing regression test, then an error until runs have a meaning (RUNS).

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

Names through a module (`so.Part`, FR-23) are no gap: the overlay prototype turns them into plain names.

### To gap 9: getters and setters
- Idea of maldun: getters and setters for attributes, as in Python.
- Proposal of the agent: getters yes (one `return`, no change, nobody assigns to it). Setters not for now: an assignment could then change several things unseen, and `always(...)` already covers checking a value. **Open: maldun has not decided.**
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
