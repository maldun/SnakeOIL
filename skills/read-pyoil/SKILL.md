---
name: read-pyoil
description: Read and understand SnakeOIL model files (.pyoil) - what each form means, what is checked and what is only prose, what the model leaves open, and how it maps to SysML v2. Use when a task contains a .pyoil file, for example to explain it, answer questions about it, review it, write or change one, or build a program from it.
---

# Reading `.pyoil` files

SnakeOIL is a Python dialect for models. A `.pyoil` file is valid Python, but it is **not a program**: it says what a
system is and what must hold. The translator reads its text and writes SysML v2; it never runs it.

State of the language: 2026-12-24 (version 0.1.0 and what the main examples use). Section 7 lists newer forms.

## 1. Read it differently from Python
| You see | Do not think | It means |
|---|---|---|
| `class Heater(Part)` | a class to instantiate | a kind of part |
| `limit: attribute[float] = 30.0` | a variable | a property with a default value |
| `sensor: Sensor` in a part | a type hint | every such part **contains** a Sensor |
| a method with `@transition` | code that is called | the condition for changing from one state to another |
| `subject = Thermostat` | an assignment | what the requirement is about |
| a docstring | a comment | part of the model, but **prose: nobody checks it** |
| `raise NotImplementedError` or `...` | something unfinished | no body belongs here |

## 2. A complete example
```python
"""A water tank with a pump."""

from typing import Literal

from snakeoil import (
    In, Many, Out, Part, Port, State, StateMachine,
    always, attribute, implies, on_entry, requirement, transition,
)


class Litres(float):
    """A volume in litres."""


class Valve(Part):
    """Lets water out."""

    open: Port[In, bool]


class Pump(Part):
    """Fills the tank."""

    running: attribute[bool] = False
    power: attribute[float]


class Tank(Part):
    """Holds water."""

    pump: Pump
    valves: Many[Valve, Literal[2]]
    level: attribute[float] = 0.0
    capacity: attribute[Litres]
    full: Port[Out, bool]


class Filling(StateMachine):
    """How the tank is filled."""

    subject = Tank

    class Waiting(State):
        initial = True

    class Pumping(State):
        @on_entry
        @staticmethod
        def switch_on(t: Tank) -> None: ...

    @transition(Waiting, Pumping)
    @staticmethod
    def too_low(t: Tank) -> bool:
        return t.level < t.capacity / 4

    @transition(Pumping, Waiting)
    @staticmethod
    def filled(t: Tank) -> bool:
        return t.level >= t.capacity


@requirement(id="TANK-1")
class NeverOverflows:
    """The tank never runs over."""

    subject = Tank
    constraint = lambda t: always(t.level <= t.capacity)


@requirement(id="TANK-2")
class PumpStopsWhenFull:
    subject = Tank

    @staticmethod
    def constraint(t: Tank) -> bool:
        return implies(t.level >= t.capacity, not t.pump.running)


@requirement(id="TANK-3")
class Quiet:
    """The pump is not heard in the next room."""

    subject = Tank
```

Read out loud: a tank contains one pump and exactly two valves. Its level starts at 0; its capacity has **no value**, so the
model leaves it open. It waits first, pumps once the level is below a quarter of the capacity, and waits again when full.
TANK-1 and TANK-2 are exact. TANK-3 is a wish in words: nothing in the model says how to measure it.

## 3. The forms
**Structure**

| Form | Meaning | SysML v2 |
|---|---|---|
| `class X(Part)` | kind of part | `part def X` |
| `class Y(X)` | Y is a special X and has all it has | `part def Y :> X` |
| `x: attribute[T]`, `= value` | property, default value | `attribute x : T default = value` |
| `p: Other` | contains one | `part p : Other` |
| `p: Many[Other]`, `Many[Other, Literal[4]]`, `Many[Other, Literal[4], Literal[6]]` | any number, exactly 4, 4 to 6 | `[*]`, `[4]`, `[4..6]` |
| `p: Ref[Other]` | knows it, does not contain it | `ref part` |
| `= subsets("parts")` | is one of those in `parts` | `subsets` |
| `= redefines(Vehicle.eng)` | takes the place of the inherited one | `redefines` |
| `x: attribute[T]` again in `Y(X)`, where `X` has `x` | the same name declared again takes the place of the inherited one | `attribute :>> x : T` |
| the same, where a class in between renamed it (`h: F = redefines(G.e)`) | still takes the place of the one of `G` | `part :>> G::e : F`, with the package in front if `G` is in another file |
| `@abstract` | only its special kinds exist | `abstract` |
| `@private`, `@public` | visible outside the package or not | the same words |
| `class Celsius(float)` | a unit or value type of its own | `attribute def Celsius :> Real` |
| `car = Vehicle(brakes=Brakes())` outside a class | one concrete part with its parts | `part car : Vehicle { ... }` |
| `Car = Automobile` | second name | `alias` |

`float`, `int`, `bool`, `str` are Real, Integer, Boolean, String.

**Connections**

| Form | Meaning |
|---|---|
| `x: Port[In, T]`, `Port[Out, T]` | a value of type T comes in, goes out |
| `@port def status(self, setpoint: T) -> U` | a port with inputs (parameters) and an output (return type) |
| `class P(PortDef)` | a kind of port with several members |
| `Conjugate[P]` | the opposite side of P: in and out swapped |
| `link = connect(User.out_port, Lamp.in_port)` | the two ports belong together |

**What happens**

| Form | Meaning |
|---|---|
| `class A(Action)`, a class inside it | an activity and its steps |
| `x: Param[In, T]`, `Param[Out, T]`, `x: In` | input or output of a step; without a type if only `In` or `Out` |
| `flow(Turn.turned, Move.turned)` | the output of one step feeds the other, so this order holds |
| `perform(use.Press, ...)` in a part | this part carries out that step |
| `class M(StateMachine)` with `subject` | states of that part |
| `initial = True` | the state at the start |
| `@transition(A, B)` with `return ...` | from A to B when the condition holds; `trigger=` adds a further condition, joined with "and" |
| `@on_entry`, `@on_exit` | something is done on entering or leaving. Only its **name** is part of the model, a body becomes a comment |

**Requirements**

| Form | Meaning |
|---|---|
| `@requirement(id="R-1")` with `constraint` | exact demand on the `subject` |
| the same without `constraint` | demand in words only |
| `always(p)` | p holds at every moment |
| `implies(a, b)` | whenever a holds, b holds; says nothing if a does not |
| `class R(Requirement)`, `satisfy(R, by="car.brakes")` | a demand, and which part meets it |
| `Derivation` with `Original`, `Derived` | which demands follow from which |

A condition may use: attributes of the subject along a path (`t.pump.power`), numbers, texts, `True`/`False`, comparisons
(also `0 < x < 5`), `+ - * /`, `and or not`, `implies`, `always`. Everything else is refused, for example `**`, `%`, `//`,
`abs`, other calls, `is`, `in`, and constants of the file.

## 4. How sure is what you read?
Keep these apart in every answer:

| Level | Where | Say |
|---|---|---|
| Exact | attributes, parts, `constraint`, transition conditions | "the model states" |
| Prose | docstrings, requirements without `constraint`, names | "the description says" |
| Open | attribute without a value, `...`, requirement without a measure | "the model leaves open" |

- An exact demand is a demand, **not a proof** that it is met.
- If docstring and `constraint` differ, the `constraint` counts. Report the difference.
- Never fill a gap in silence. If you build something, list each gap and what you chose.
- An unnamed event, a missing transition or a missing error case is a gap too, not permission.

## 5. Order of reading
1. The docstring at the top, then the imports: `from engine import Engine` means that `engine.pyoil` in the same folder belongs to the model.
2. The part that contains the others; follow its members downwards.
3. The state machines: start, then each transition.
4. The actions: the order comes from `flow`, not from the order in the file.
5. The requirements: note id, subject and level of sureness.
6. What is missing.

## 6. Check instead of guessing
`python -m snakeoil translate MODEL.pyoil` prints the SysML v2 text, `-o OUT.sysml` writes it. Run it after every change.

| Message | Meaning |
|---|---|
| error, exit code 1 | file, line and reason; nothing is written |
| "the prose of requirement ... is not verified" | the docstring is only words |
| "... has no constraint" | the whole requirement is only words |
| "not part of the model and is ignored" | this line has no effect on the model |

A plain function at the top level has no effect: it is left out **without a message**, or refused ("example runs are not
supported yet") if a parameter is a part of the model. Do not rely on one.

If a model builds its parts with code (loops, `json`, `type(...)`), it needs a step before, which runs that code in a closed
box on Linux: `python -P -m snakeoil.overlay -o OUT.pure.pyoil MODEL.pyoil`. Read the resulting `.pure.pyoil`; never edit it.

## 7. Newer forms
You may meet them in drafts. Version 0.1.0 does not read them; if the translator refuses one, that is why.

| Form | Meaning |
|---|---|
| `@requirement(id=...)` on a function | short form; the parameter is the subject |
| `assert b` in a constraint, `if a:` around it | b is demanded, whenever a holds; `return True` at the end only closes the function |
| `b if a else c` | b where a holds, otherwise c |
| `longest = 60.0` in a requirement, used as `self.longest` | a value of the requirement; a derived requirement may change it |
| `@unsafe` on a function | code nobody checks |
| `class M(so.VerifiedSystem)` with `so.Input`, `so.Iteration`, `@so.theorem` | a calculation with claims that are proved; a sketch |
