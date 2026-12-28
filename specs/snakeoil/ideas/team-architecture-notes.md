# Notes: a lead plans the architecture, teams fill in the parts

Status: wanted by maldun (2026-12-25), **not planned yet**: no goal, no requirement, no amendment.

## What maldun wants
A team lead writes a `.pyoil` file of the whole system: only the parts, their names and the top-level system requirements. Each part is then worked out by a team in a file of its own, with its own requirements. The lead collects the results without changing the architecture afterwards.

Everything stays in `.pyoil`. Linking parts to Python code is not the topic.

## What works today
Teams inherit from the lead's part; a product file puts their parts in place.

```python
# architecture.pyoil, the lead: names, interfaces, system requirements
from snakeoil import Part, attribute, requirement


class SpeedController(Part):
    speed: attribute[float]


class Vehicle(Part):
    speed_controller: SpeedController


@requirement(id="SYS-1")
def speed_limit(c: SpeedController) -> bool:
    return c.speed < 50.0
```
```python
# control.pyoil, a team
from snakeoil import attribute, requirement
from architecture import SpeedController


class PID(SpeedController):
    gain: attribute[float]


@requirement(id="CTL-1")
def gain_limit(c: PID) -> bool:
    return c.gain > 0.0
```
```python
# product.pyoil, the lead: collects the results
from snakeoil import redefines
from architecture import Vehicle
from control import PID


class Product(Vehicle):
    controller: PID = redefines(Vehicle.speed_controller)
```
Result: `part def PID :> SpeedController` and `part controller : PID redefines speed_controller;`.

- Teams import only from `architecture`, only `product` imports from the teams. So there is no import cycle.
- One call on `product.pyoil` with `-o` writes one SysML file for each model file.

## Gaps
Tried with the translator of `50b05bd` (2026-12-25), with two teams. The pilot was not run on the results.

| # | Gap | Today |
|---|---|---|
| 1 | A team cannot refer to a requirement of the lead | `from architecture import speed_limit`: error "has no name 'speed_limit'". Only parts, attribute and port definitions and unit types can be imported |
| 2 | A part that no team has delivered | translated, no message |
| 3 | A part put in place that does not inherit from the lead's part (`class PID(Part)`) | translated, no message |
| 4 | The same requirement ID in two files | translated, no message |

Gap 1 matters most: without it, `CTL-1` cannot be derived from `SYS-1` across files, and the lead cannot trace system requirements down to the teams.

## Proposals of the agent
- Gap 1: requirements can be imported like parts. A new subgoal of G-IMPORT.
- Gaps 2 to 4: one completeness check on the product file: which parts are open, which do not fit, which IDs clash.

## Considered and dropped
- A member `implementation = "..."`, a decorator `@implemented_by`, a call `bind(...)`: they point to code outside the model, which is not the need.
- `@implements(SpeedController)`: inheritance says the same, and is standard SysML v2.
- `bind` is planned for ports at the boundary of a part (notes on closed subsystems, 2026-12-25).

## Open questions
1. May a team add ports or attributes to the lead's part? Inheritance allows it.
2. Is an open part an error, or a line in a report? While the teams work, open parts are normal.
3. Must requirement IDs be unique over all files, or does each file have a prefix of its own?

## Appendix: the variants for linking a part to code outside the model
Sketches from the discussion of 2026-12-25, none of them exists. Kept in case that a part has to be linked to ordinary Python code later; for parts in `.pyoil` the way above is enough.

**A: a member in the class**
```python
class SpeedController(Part):
    speed: attribute[float]
    implementation = "pid_lib.control:PID"
```
Everything in one place. But it looks like a property of the part, its name can clash with a real attribute, and the architecture changes with the implementation.

**B: a decorator**
```python
@implemented_by("pid_lib.control:PID")
class SpeedController(Part):
    speed: attribute[float]
```
Separate from the properties, in the style of `@requirement(...)`. But the architecture changes with the implementation, and a part has only one. Dropped by maldun: if the code exists already, it can be imported.

**C: a file of its own**
```python
# product.pyoil
from architecture import SpeedController

implemented_by(SpeedController, "pid_lib.control:PID")
```
The architecture stays unchanged, several links side by side are possible (a mock, own code, a library), and it works for code that nobody can change. But the architecture does not show what is linked. First called `bind`; that word is planned for ports and means something else in SysML v2.

**D: the code points to the architecture**
```python
# control.pyoil, written after the architecture
from architecture import SpeedController

@implements(SpeedController)
class PID: ...
```
The form of maldun, with a real import instead of a string: a wrong name is noticed at once, and the architecture knows nothing of the code. It does not work for code that nobody can change, unless a class is written around it.

| | Architecture unchanged | Several per part | Code that cannot be changed | Seen in the architecture |
|---|---|---|---|---|
| A | no | no | yes | yes, but like a property |
| B | no | no | yes | yes |
| C | yes | yes | yes | no |
| D | yes | yes | only with a class around it | no |

Today an imported class without a base class such as `Part` is refused ("'PID' has no base class"), so C and D need new code in the translator.
