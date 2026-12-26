# Notes: user interfaces in pyoil

2026-12-27, written by the agent from the chat with maldun. No requirements yet. Example that translates today: `button.pyoil`; the form maldun wants: `button_wished.pyoil`.

## Direction (maldun, 2026-12-27)
- pyoil shall help to implement a system, not only describe it.
- User interfaces are written with other tools and languages, but pyoil describes them, **including how they look**. A button at position x with a color and a text is a part with requirements, a state machine and testable properties.
- Two ways to get there:
  1. Another tool builds the interface and exports the fitting `.pyoil` file.
  2. Python's packages: import a tested and implemented `Button` module, and make a new version whose requirements take position, text and function as parameters.
- Requirements may have **tolerances**. They are given to coding agents, which may then move within these limits.
- Tolerances are written as **inequalities** with a lower and an upper limit, not as a middle value and a distance. The limits are values of the button, set by its constructor, and the requirement is a method of the button (`button_wished.pyoil`).
- What `__init__` may do is not fixed now. All classes a model derives from get one base class, `PyOILObject`, which is an ordinary class at first. When problems show up, restrictions are added there and the overlay catches what is forbidden.

The agent first proposed to leave the look out of pyoil; maldun disagreed, and the agent took it back.

## What works today
Tried with `button.pyoil` (one file; the pilot, mypy --strict and ruff accept it):

- the button as a part with place, size, text and a color of its own type
- its states, with guards on `enabled` and `mouse_down`
- limits as values of the button, with a requirement `b.lower_x <= b.x <= b.upper_x`
- a button with limits of its own: `class SaveButton(Button)` with `lower_x: attribute[int] = 312`
- requirements with parameters, and a new version with other values: `class SaveLabelled(Labelled)` with `label = "Save"`
- relations between two buttons: `d.discard.x >= d.cancel.x + d.cancel.width + self.gap`

So tolerances and relations can be said today; only the short form is missing.

## What is missing
| # | Gap | Where |
|---|---|---|
| 1 | Requirements and state machines cannot be imported from another file. This stops the module idea. | G-IMPORT |
| 2 | A requirement cannot be assigned to one certain button | FB-07 |
| 3 | A constraint cannot look inside the color | FB-08 |
| 4 | A value given anew in a subclass is not written as a redefinition, and the base value not as `default` | FB-04 |
| 5 | Nothing says which code implements a module and which test has passed | G-IMPORT, OC-6 |
| 6 | A constraint cannot use the inherited `x` of `SaveButton` | A-87 |
| 7 | A requirement as a method, `__init__`, `Button(lower_x=100)` | the section below |
| 8 | Events with data ("Save with hour = 7"; SysML `item def`, `accept`) | later; the button does not need them |

## The form of maldun: core or overlay?
Tried on 2026-12-27 with `button_wished.pyoil`:

- **Python and mypy --strict:** accept it. The requirement is its own test: set the real place and call it (`save.x = 200`, then `save.place_x()` is `False`).
- **Core and overlay:** both refuse `__init__`, the method and `save = Button(...)` today.
- **Pilot:** accepts a requirement inside a `part def`, and values redefined at a usage.

Proposal of the agent:
1. **Requirement as a method: core.** SysML has a place for it. An imported button would then bring its requirements along (gap 1), and each button has its own limits, so `satisfy` (gap 2) is needed less often.
2. **`__init__` and `Button(lower_x=100, upper_x=116)`: overlay.** SysML has no constructor, but the overlay runs the model and can read the values that result. It writes a plain class: `class SaveButton(Button)` with `lower_x: attribute[int] = 100`. It can write such classes today if a function of the model builds them (tried).
3. **First in the core: FB-04** with `default`, or the values of the base class cannot be replaced in SysML.

Order: A-87, FB-04, the requirement as a method, then the constructor in the overlay.

## One base class for all: `PyOILObject` (maldun, 2026-12-27)
Tried in a throwaway copy: `class PyOILObject` without content, and the 8 base classes of a model (`Part`, `Attribute`, `PortDef`, `Action`, `Requirement`, `Derivation`, `State`, `StateMachine`) derived from it. All 1,981 tests without the pilot and `mypy --strict` pass, so nothing breaks.

A rule works too: with `__init_subclass__` in the base class, a class whose `__init__` takes `**values` was refused when it was defined, with a message of our own.

To keep in mind:
- **The core does not run a model.** Rules in the base class are seen by the overlay and by plain Python, not by the core compiler. The core refuses `__init__` in any case.
- **Requirements with a decorator** (`@requirement(id=...)` on a class or a function) have no base class. The decorator would have to apply the same rules.
- **`Part` has an `__init__` already:** it takes nested parts by name (`System(sub1=Subsystem1())`). An own `__init__` that does not call `super().__init__()` skips that. The base class could do this step in `__new__`, so that nobody has to think of it.

## How it could be used (proposal of the agent)
The tool builds, pyoil specifies, a comparison checks:

- **Export:** a small program reads the file of the interface tool (for example of Qt Designer) and writes `.pyoil`. The language does not change.
- **Check:** a test reads place, text and color from the running program and compares them with the requirements, tolerances included.
- **For a coding agent:** the requirements are the limits it works in. Relations ("right of", "same line") leave more freedom than fixed places; both can stand together.

## Open questions
1. Must a requirement as a method have an `id`? Proposal of the agent: yes in the core, because traces depend on it; the overlay could suggest `Button.place_x`.
2. Units: pixels, or a share of the window? A tolerance means something else for each.
3. When is a color "near enough": for each channel, or as a contrast (at least 4.5)? A contrast needs a formula with powers.
4. Which module says "tested": the test's result in a file next to it, or a mark in the model?

## Proposal for the next step
Take the `Button` module as the guiding example when G-IMPORT is planned (gaps 1, 2 and 5).
