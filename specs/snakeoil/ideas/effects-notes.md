# Notes: events with values and effects of transitions

2026-12-28, written by the agent on maldun's request. No requirements yet. Units such as `seconds`, which the example
below also uses, are checked and planned in another session.

## Wish
A transition should be able to react to an event that brings values, have a guard on them, and change attributes of its
subject. maldun's alarm clock (project SnakeOILSalesmanSkill, `concept/alarm_clock/alarm_clock_2.pyoil`) wants to write:

```python
@so.on("start", Idle, CountDown)
@so.effect
def start(ac: AlarmClock, time: so.seconds) -> None:
    """
    Starts the countdown with the set time. If the time is not greater than 0,
    the clock stays idle and the user sees a hint.
    """
    assert time > 0
    ac.clock = Status.OPEN
    ac.run_time = time
```

## What is there already (checked 2026-12-28)
| Looked at | Found |
|---|---|
| `src/` of all local branches | no `on`, `effect` or `seconds` |
| `@transition(source, target, trigger=lambda s: ...)` | the method is the guard: one `return` of a condition on the subject; `trigger` is a second condition on the subject, joined with `and`. No event, no values, no effect |
| `@on_entry`, `@on_exit` | bodies kept as unparsed text and written as a comment; they cannot see an event |
| `slice6-design.md` | "accept triggers and effects" left out on purpose |
| `formal-checks-goal-notes.md` | layer 1 "effects": assignments to attribute paths, `if`/`else`, inlined calls, `choose(...)`, ranges; then `always(p)` can be proved as an inductive invariant |

SysML v2 has all of it (training `25. Transitions/Transition Actions.sysml`, `Local Clock Example.sysml`,
`Change and Time Triggers.sysml`):

```
accept VehicleOnSignal
    if operatingVehicle.brakePedalDepressed
    do send new ControllerStartSignal() to controller
    then on;
accept request : Request via requestPort then responding;   // the event names its value
entry assign vehicle.maintenanceTime := vehicle.maintenanceTime + vehicle.maintenanceInterval;
```

## Proposal (form agreed by maldun, 2026-12-28; the rest is the agent's)
One decorator; the body is the effect; the guard is a separate condition, not an `assert`:

```python
@on("start", Idle, CountDown, when=lambda ac, time: time > 0)
def start(ac: AlarmClock, time: seconds) -> None:
    """Starts the countdown with the set time."""
    ac.clock = Status.OPEN
    ac.run_time = time


@on("start", Idle, Idle, when=lambda ac, time: time <= 0)
def start_without_time(ac: AlarmClock, time: seconds) -> None:
    """The clock stays idle and the user sees a hint."""
    ac.hint = True
```

- **Event.** The first argument names the event; the parameters after the subject are its values. In SysML an
  `attribute def` (or `item def`) per event with those values, and `accept start : Start`.
  Open: may the event come through a port (`via`), and is the name then that of a port feature?
- **Guard.** `when=` sees the subject and the values of the event: `if ...` in SysML. An `assert` would say that the caller
  is wrong when the time is 0; the docstring says the clock stays idle, which is behaviour, so a second transition.
- **Effect.** The body, in the subset of layer 1: assignments to attribute paths of the subject, `if`/`else`, calls of other
  actions. In SysML `do action { assign ...; }` or `do assign ...` (to be tried with the pilot). Anything else is an error
  that names the statement, as for the guards today.
- **No `@effect`.** It would only repeat what `-> None` and a body other than `return <condition>` already say.
- **And `@transition`?** It stays as it is (a guard method, no event). Whether it should later be written as
  `@on(None, A, B, when=...)` is open.

## Questions before requirements
1. Events: names as strings, or classes (`class Start(Event): time: seconds`), which can be checked and reused?
2. May an entry or exit action then be layer 1 too, so that it is translated rather than kept as a comment?
3. Several transitions on the same event from one state: must their guards exclude each other (checked with Z3, as
   `formal-checks-goal-notes.md` suggests for overlapping guards)?
