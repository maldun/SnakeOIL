# SnakeOIL - Snake Outcome and Intent Language
A agent friendly Meta Language based on SysML V2 and Python

## Connecting values and ports

A part class can say that two values or ports are the same, or connect the ports of its parts.
`examples/irrigation.pyoil` uses every form; the statements are:

| In a part class | SysML v2 |
|---|---|
| `bind(motor.speed, gearbox.input_speed)` | `bind motor.speed = gearbox.input_speed;` |
| `shown_speed: attribute[float] = motor.speed` | `attribute shown_speed : Real = motor.speed;` |
| `bind(reader, inner.pipe)`, `reader` a port of the class itself | `bind reader = inner.pipe;` |
| `check = connect(Planner.out_code, verifier.reader)` | `interface check connect Planner.out_code to verifier.reader;` |

- A member or own port that is named this way has a value of its own class: `motor: Motor = Motor()`, `reader: Conjugate[P] = P()`.
- `Motor.speed` names the member of class `Motor` if the class has exactly one such member.
- Both ends of a `bind` are values or both are ports, with types that fit and, for ports, the same definition and direction.
- `connect` joins two partners: two ports of one definition need `Conjugate[...]` on exactly one of them, else it is an error. Ports of different definitions are a warning and the interface is written.
- A type or port definition is the one of its file: two files that each define `Speed` define two types.
- A port written `Port[...]` or `@port` has a definition of its own: `bind(a.r, b.r)` works for the same port of the same class only, and an own port of this kind cannot be an end (type it by a `PortDef`).
- The member named may be inherited, also in a constraint or a guard (`assert a.mass < 1.0`). Of several members with one name it is the one Python finds, whatever its kind. A class that inherits one name from two classes of which neither derives from the other gets a warning, because SysML keeps both: declare the name in the class itself.
- Not yet: deeper paths (`a.b.c`) as an end of `bind` or `connect`.

## Relations and formulas

`examples/relations.pyoil` uses every form:

| In a part class | SysML v2 |
|---|---|
| `geared = assert_constraint(lambda g: g.gearbox.input_speed == g.ratio * g.motor.speed)` | `assert constraint geared { gearbox.input_speed == ratio * motor.speed }` |
| `assert_constraint(lambda g: g.ratio > 0.0)` | `assert constraint { ratio > 0.0 }` |
| a method with `self` under `@assert_constraint`, with `assert` and `if` | `assert constraint limited { ratio > 1.0 implies motor.speed < 10.0 }` |
| `total: attribute[float] = Expression(lambda g: g.chassis + g.motor.speed)` | `attribute total : Real = chassis + motor.speed;` |

- A formula may name the members a part has or inherits, also through its parts (`g.motor.speed`).
- A relation and a condition are truth values, arithmetic takes numbers, and a value has the kind of its attribute; only number, text and truth value are told apart. Units are not checked.
- A relation that is always true is an error, one that can never hold a warning. The docstring of the longer form is written as `doc`.
- `Expression` is only the value of an attribute. Both names stand in a part class of the top level.

## Declaring a member again

A class may declare an attribute, a part or a port of its general class again. As in Python the new
member replaces the old one, and the SysML text says so:

| In `class BrightLamp(Lamp)` | SysML v2 |
|---|---|
| `power: attribute[int] = 100` over `power: attribute[int] = 60` | `attribute :>> power : Integer default = 100;` |
| `m: attribute[float] = 3.0`, inherited from two unrelated classes `A` and `B` | `attribute :>> A::m, B::m : Real default = 3.0;` |

- A plain value is always written `default =`, so that a class below may state another one.
- The new member is of the same kind, and its type is the old one or derived from it: `int` for `float`, a unit type for its base, a part class for its general class. A port has the same port definition, conjugated or not. Anything else is an error.
- A port written `Port[...]` or `@port` has a definition of its own and cannot be declared again: type it by a `PortDef`.
- An attribute with a formula or the value of a part (`= motor.speed`) cannot be replaced: that value holds always.
- A relation with the name of an inherited one gets a warning: Python drops the old one, SysML keeps it, so both hold.
- Nested part classes and interfaces declared again are written as they are, without `:>>`.

## Documentation

* [Writing requirements](docs/requirements.md)
* [Splitting a model into files](docs/imports.md)

## License

Copyright (C) 2026 Stefan Reiterer

SnakeOIL is free software: you can redistribute it and modify it under the terms of the
Mozilla Public License, version 2.0. See `LICENSE`.

Examples of the OMG SysML v2 release are downloaded into `third_party/` by script, are not
part of this repository and stay under their own license (EPL-2.0).
