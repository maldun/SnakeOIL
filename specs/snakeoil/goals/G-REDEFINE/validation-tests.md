# Validation tests: G-REDEFINE v0.2.1

**Goal:** G-REDEFINE: a subclass that declares a member of its general class again gets a result that says the new one replaces the old one, as Python does.
**Exit criterion:** OC-1 to OC-4 of `goal.md`. No VAL criterion of this goal is in `test-spec.md` yet; a proposal (VAL-007) is below, for maldun to decide.
**Deployed version:** `v0.2.1` (`23467d0`), kind release, on the development machine (`../../deployment/deployment-record-v0.2.1.md`).
**User documentation:** the README section "Declaring a member again". `docs/` has no guide for it.
**Suggested testers:** maldun; a Python programmer of the group who has not written SysML.

These are suggestions; run them when it suits you. Whether the goal is closed without waiting for them is maldun's decision (open question (b) in the handover). A bug or a failed test becomes a feedback item and a new goal.
Observe without helping, write down what happens, keep the model files and messages (recordings only with consent, pseudonymized) and try things that are not listed.

## Proposed VAL-007, not yet in test-spec.md, for maldun to decide
> **VAL-007 – A member declared again.** A person can write a class of their own that declares an inherited value, part or port again, and the result says that the new one replaces the old one; a member that cannot replace it is refused with a reason. Method: maldun writes a model that is not one of the examples (tests 1 to 4 below), reads the SysML and judges each declaration; then makes three mistakes on purpose and judges whether each message is enough to correct them without reading the documentation. Validator: maldun. Kind: descriptive.

`test-spec.md` gets the row only with maldun's approval and a sign line. Until then the tests refer to OC-1 to OC-4.

## Setup
Once, in a checkout of the tag `v0.2.1`, with the steps of the deployment record: `./dev venv`, `./dev image`, `tools/pilot_backup.sh restore`, `tools/link_examples.sh`. Then `export PYTHONPATH=src` and `mkdir -p out` in the folder of your models.
- Translate: `.venv/bin/python -m snakeoil translate NAME.pyoil -o out/NAME.sysml`.
- Pilot, one file: `.venv/bin/python -m snakeoil.refcheck check out/NAME.sysml`.
- Pilot, two files: `.venv/bin/python -m snakeoil.refcheck check --together out/ONE.sysml out/OTHER.sysml`.

The pilot prints `ACCEPTED`, and a line `WARNING ...` for each warning. OC-1 wants no warning.
Where the install lives is open question (c) of the handover: the agent's clone under `/tmp` is gone after a restart.

## Worked example (read this first)
A lamp has 60 watts; a bright lamp is a lamp with 100 watts. In Python the second `power` replaces the first.

```python
"""Worked example: a bright lamp declares the power of a lamp again."""

from snakeoil import Part, attribute


class Lamp(Part):
    """A lamp of 60 watts."""

    power: attribute[int] = 60


class BrightLamp(Lamp):
    """A lamp of 100 watts."""

    power: attribute[int] = 100
```

The translator writes:

```
part def Lamp {
    attribute power : Integer default = 60;
}

part def BrightLamp :> Lamp {
    attribute :>> power : Integer default = 100;
}
```

How to read it:
- `:> Lamp`: a bright lamp is a lamp.
- `default = 60`: 60 holds unless a more special class states another value.
- `:>> power`: this `power` replaces the inherited one. Without `:>>` the bright lamp would have two members named `power`.
- The pilot says `ACCEPTED` with no warning.

A part is written in the same way (`motor: StrongMotor` over `motor: Motor` gives `part :>> motor : StrongMotor;`), and so is a port typed by a `PortDef` (`port :>> link : ~CommandPort;`). What may and may not be declared again is listed in the README section.

## User tests
Write your own models; do not reuse the worked example.

| # | Task (a goal, not click instructions) | Criterion | Expected result | Result (filled by the tester) |
|---|---|---|---|---|
| 1 | Write a general class with a value, a part and a port, and a more special class that declares all three again (another value, a part class derived from the old one, the port conjugated or not). Translate it and let the pilot check it | OC-1 (proposed VAL-007) | Each of the three is written with `:>>` in the special class; the pilot says ACCEPTED with no warning | |
| 2 | Put a general class with a plain value in one file and translate it alone. Then, in a second file, write a class derived from it that states another value. Translate the second file and let the pilot check both together | OC-2 (proposed VAL-007) | The first result says that the value holds unless a more special class states another (`default =`), though the file knows no such class; the second result replaces it with `:>>`; ACCEPTED for each file | |
| 3 | In a general class, give one value a formula (`Expression(lambda g: ...)`, see the README section "Relations and formulas") and another the value of a member of a part (`= motor.speed`). Declare each again with a plain value in a more special class | OC-3 (proposed VAL-007) | Each is refused with file, line and the reason that the value holds always; nothing is written. Without the special class, the result of the general class still says the two are equal (`= ...`, no `default`) | |
| 4 | Make three mistakes on purpose, one at a time: declare an inherited value again as a part; declare an inherited part again with a class that is not derived from the old one; declare a port written `Port[...]` again. Correct each from the message alone | OC-4 (proposed VAL-007) | File, line and reason each time, and nothing is written; the message is enough to correct it without the documentation | |
| 5 | Take a model of your own from before `v0.2.0` in which a class declares a member again with another kind or a class not derived from the old one (it was accepted then, with a warning "Duplicate of inherited member name"). Translate it with `v0.2.1` and make it work again | OC-4 | Refused, as in test 4; a new member name, or a class derived from the old one, makes it translate, and the pilot accepts it | |

### Tried by the agent, no validation result
The agent tried tests 1 to 5 once on 2026-12-29 in its clone of `v0.2.1` (`/tmp/claude-1000/deploy-redefine/snakeoil-0.2.1`), with its own models in `/tmp/claude-1000/validate-redefine/` (a robot, a heater and a sauna heater, a room, a drive, a station). This shows the tests can be done; it is no validation result.

| # | What happened |
|---|---|
| 1 | As expected: `attribute :>> speed : Real default = 2.5;`, `part :>> motor : StrongMotor;`, `port :>> link : ~CommandPort;`; ACCEPTED, no warning. The same model with `v0.1.0` gave three warnings "Duplicate of inherited member name". |
| 2 | As expected: `attribute setpoint : Real default = 20.0;` alone; `attribute :>> setpoint : Real default = 80.0;` in the second file, with `private import heater::Heater;`; ACCEPTED for both. |
| 3 | As expected with `Expression`: "'Hall' declares 'area' again, but in 'Room' it has a formula, which holds always and cannot be replaced"; for the bound value: "... it has the value of 'motor.speed', which holds always ..."; exit 1, nothing written. Alone, `attribute area : Real = width * length;` and `attribute shown : Real = motor.speed;`, ACCEPTED. See note N-1. |
| 4 | Refused each time with file, line and reason, exit 1, nothing written. Another kind: "... declares 'pressure' as a part, but inherits it from 'Station' as an attribute: use another name". Type not derived: "... declares 'pump' again with the class 'Valve', which does not fit the one of 'Station' with the class 'Pump'". `Port[...]`: see note N-2. Corrected with a new name, and with a `PortDef`: ACCEPTED. |
| 5 | The two models of test 4 (kind, type) were accepted by `v0.1.0` with one warning each, and are refused by `v0.2.1`. With a new name (`valve: Valve`) the model translates and is ACCEPTED. `int` over `float` is accepted (`attribute :>> pressure : Integer default = 2;`). |

Notes for maldun (surprises, not fixed):
- **N-1.** A plain formula such as `area: attribute[float] = width * length` stops with "unsupported default value of 'area'". The message does not mention `Expression(lambda g: ...)`. A tester who does not know the README section "Relations and formulas" may not find the form. Not a defect of this goal, but it may make test 3 hard.
- **N-2.** The message for a `Port[...]` declared again reads "... declares 'alarm' again with a definition of its own (written with Port or @port), which does not fit the one of 'Station' with a definition of its own (written with Port or @port)". It does not say what to do instead (type it by a `PortDef`, as the README says). Whether it is enough is the tester's call in test 4.
- **N-3.** The message for a class that is not derived says what is wrong, not what to do (derive it from the old class, or use another name). The message for another kind does say "use another name".

## Provisional requirements to settle (M37)
None: no requirement of the project is marked `Provisional:` (checked with `grep -rn 'Provisional:' specs/snakeoil` on 2026-12-29).

## Assumptions to check
| ASM | Statement | Test # | Result |
|---|---|---|---|
| ASM-001 | Python 3.12, podman (rootless) and network access for the installation are available | setup | |

## Re-validation of previous feedback items
| FB | Test # | Expected | Result |
|---|---|---|---|
| FB-04 | 1, 2 | A member declared again in a subclass is written as a redefinition (`:>>`), and the base value as `default =`; no warning "Duplicate of inherited member name" | |

FB-04 is `Deployed`. It is set to Validated by a person only, after the tests.

## Numeric agreement (margins fixed in Plan)
None.

## Quality in use (ISO/IEC 25019, context of use from quality.md)
| Dimension | What to observe | Test # | Contexts not covered |
|---|---|---|---|
| Effectiveness | a member declared again gives the intended SysML with the README section and without help | 1 to 3 | Windows and macOS; models for the overlay |
| Efficiency | time to correct each mistake from the message alone | 4, 5 | |
| Freedom from risk | no text the pilot accepts says something else than the Python model (known exception: KI-01) | 1, 2, 5 | two classes of the same name from two files (KI-01) |
| Satisfaction | would you rely on declaring members again in your next model? | after all tests | |

## Known issues
KI-01 to KI-04 are in `../../known-issues.md`. A tester who hits one of them reports it under its number; it needs no new feedback item.
- KI-01: two classes of the same name from two files, below a class that renamed a member of one, give wrong output with exit code 0.
- KI-02: below a class that renamed a member (`redefines(Car.engine)`), a member declared again is now written `part :>> engine : F;` instead of `part :>> Car::engine, Truck::engine : F;`. Is the new text what you mean?

## Exploratory part
- A relation with the name of an inherited one gets a warning, and both hold. Is that what you expect from Python?
- A name of two unrelated general classes, declared again, replaces both (`attribute :>> A::m, B::m ...`). Is the text clear?
- What did you want to declare again and could not? Known: a `Port[...]` or `@port`; a formula; a bound value.
- What is missing? What would you use this for?
