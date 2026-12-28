# Notes: what of `alarm_clock.pyoil` the translator realizes today, and which goal owns the rest

2026-12-28, written by the agent (Sonnet). Status check of `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil` against `goal/redefine` @ `434df55`; it extends `alarm-clock-gaps.md` (2026-12-22, gap numbers refer to it) and changes none of its decisions. Goal statuses are those of the goal records today.

How it was checked: `python -m snakeoil translate` on the file (stops at the first error), then on copies with one blocker removed at a time, and on small models for each requirement form. Nothing was tried with the pilot. Where a goal owns a feature, that is the goal record or `draft-rule-forms.md` saying so; "none found" means no goal record names it.

| # | Feature in the file | Today (translator) | Gap | Goal that owns it (status) |
|---|---|---|---|---|
| 1 | `class Status(Enum)`, attributes of that type | error `unsupported base class 'Enum'`, then `undefined type 'Status'` | 1 | G-BEHAVIOR.EFFECT (Proposed), note 2026-12-22 |
| 2 | `so.seconds` as type and value (`so.seconds(10)`, `time: so.seconds`) | error `has no name 'seconds'` (the first error of the file) | 2, 3 | G-BEHAVIOR.EVENT (Proposed) is the proposed home in the gap list; its record does not name the unit. REPLAY (Agreed) uses "5 seconds" in its example |
| 3 | `@so.on("start", Idle, CountDown)`, stacked `on`, target `None` | error `has no name 'on'` | 2, 12 | G-BEHAVIOR.EVENT (Proposed): OC-1 (each choice is an element), OC-2 (an unnamed event says what happens) |
| 4 | `@so.after(AlarmClock.run_time, CountDown, Alarm)` | not in the library | 2, 4, 5 | G-BEHAVIOR.EVENT (Proposed): "each passing of time" in OC-1. Gap 5 (the time changes while it runs) is an open question there |
| 5 | `@so.effect` with assignments `ac.clock = ...` | not in the library | 2 | G-BEHAVIOR.EFFECT (Proposed): OC-1 to OC-3 |
| 6 | `assert time >= 0` as a precondition inside a step | not read; a guard takes one `return` only | none | none found. EFFECT OC-3 ("uses something that cannot be checked") is the nearest; the meaning of an `assert` in a step is not decided |
| 7 | Requirement with `subject = Usage` (a state machine) | error `undefined type 'Usage'`: subjects are parts (REQ-RQR-002) | 14, 15 | G-BEHAVIOR.EVENT (Proposed): group B of `draft-rule-forms.md` (12 draft requirements), "built within EVENT" |
| 8 | Requirement as a function `def f(use: Usage) -> bool` | error `needs exactly one parameter annotated with a part` | 14 | same: EVENT, group B. G-BEHAVIOR.DEMAND (Closed) built group A only, rules about parts |
| 9 | `use.state`, `use.subject`, `use.elapsed`, `use.current_step`, `use.last_step(...)`, `use.next_state` in rules | no such names in `src/` | 11, 19, 20 | G-BEHAVIOR.EVENT (Proposed), group B; `next_state` and `leads_to` also with G-CHECK (Agreed, FR-4 "partly") |
| 10 | `so.leads_to` (only in a comment, as the alternative form) | not in the library | 20 | G-CHECK (Agreed) with EVENT, as above |
| 11 | `one_use(use)` with `use.start(...)`, `use.wait(...)`, `assert use.state is ...` | error `'one_use' takes 'Usage' of the model: example runs are not supported yet`. A run without a type annotation stays silent (A-66, decision 2, "to look at again") | 10 | G-BEHAVIOR.REPLAY (Agreed): OC-1 to OC-5, incl. OC-4 (does a timer that ends exactly at the wait fire). G-BEHAVIOR split RUNS from it on 2026-12-22 |
| 12 | `from snakeoil import always as T` | accepted, no message (gap 17 said refused; I did not look at the written name) | 17 | none needed for the import; the overlay is G-OVERLAY.PLAIN |

Realized (translates today): `so.Part`, `so.attribute[float]` with default values, `StateMachine`, `State` with `initial = True`, `@so.transition(source, target)` guards, `so.requirement(id=...)` on a part, `so.always`, `so.implies`.

Consequence for the goals: until EFFECT and EVENT are built, nothing of the machine in the file translates, and one error per run hides the rest. Gap 10 and the rules of group B depend on EVENT; REPLAY (Agreed) is the only goal of this list that is further than Proposed besides G-CHECK, and it needs the steps of EVENT to check a run against.

Open for maldun: the goal that owns the duration type (row 2) and the `assert` in a step (row 6) is not written in any goal record.

Update 2026-12-28 (Explore of G-BEHAVIOR.EFFECT): row 6 is owned by EFFECT now. An `assert` at the start of a step is a precondition, decisions E-7 to E-9 in `goals/G-BEHAVIOR.EFFECT/goal.md`. Row 2 is still open.
