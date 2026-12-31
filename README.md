# SnakeOIL - Snake Outcome and Intent Language

SnakeOIL is an agent friendly meta language based on SysML v2 and Python. You write a model in a
Python dialect (files ending in `.pyoil`), and SnakeOIL translates it into SysML v2 textual notation.

## Motivation

The idea was inspired by the following comic:

[![CommitStrip: A very comprehensive and precise spec](https://www.commitstrip.com/wp-content/uploads/2016/08/Strip-Les-specs-cest-du-code-650-finalenglish.jpg)](https://www.commitstrip.com/en/2016/08/25/a-very-comprehensive-and-precise-spec/)

*[A very comprehensive and precise spec](https://www.commitstrip.com/en/2016/08/25/a-very-comprehensive-and-precise-spec/), © CommitStrip*

A prompt in natural language is a rather vague way to communicate ideas. A more solid way would be a
form of code that describes the intent and the outcome of the desired system, lets the AI help with
fleshing everything out, and ultimately yields a precise specification. I originally wanted to do it
with SysML v2 because it already had a lot going for it. However, the languages of the OMG are often
designed with machine readability in mind, for use with tools. Furthermore, being used to Python and
YAML, where indentation replaced curly braces as the way of describing code logic, I also didn't like
the C-like brace syntax anymore.

Nevertheless, now with AI tools making coding easy, I started to write my own Python dialect to write
SysML more easily. At some point I realized I could actually do more than just provide a translation
layer for the already rich SysML v2 standard, and actually put my own take on the emerging paradigm of
spec-driven development in the new AI age. Working with coding assistance for some time now has
convinced me that, whatever comes next, coding has definitely changed. Yet, I didn't want to forfeit
coding, as it is simply the more efficient way to describe what I actually want. Some tinkering around
with the first prototype also showed me that it helped me to better formulate the ideas I want to
describe to a coding assistant, instead of letting the machine take care of every aspect and make
decisions I regret in hindsight.

On the other hand, I felt that we have now moved one abstraction layer higher, as classical coding did
when transitioning from low-level to high-level languages. However, AI agents don't work like
compilers. They are very smart but not deterministic, and the outcome can change drastically depending
on the model. Thus, it became even more important to describe what a system should ultimately look and
work like, but in a more abstract way, to relegate the coding work.

This also motivated the verification guidance that is baked into the language, like theorem proving and
checking of requirements. Yet, it is also not baked too deeply into the language. This should be a
standard that goes in line with SysML v2, not a ready-to-use solution off the shelf. I may include some
basic skills and coding assistance based on open models and open tools as a proof of concept, and for
users to develop their own processes and criteria suitable for their work. Hence, this standard is
mostly technologically neutral.

Since my background is technomathematics (a fancy term for a combination of mathematics, engineering,
software development and optimization), simulations and co-simulations are a main driver of the design.
Hence, a lot of thought went into the mathematical correctness of the algorithms and other aspects that
go beyond classical software development.

This brings me to yet another hidden motivation: I learned that smaller models can perform well if
instructions are clear and self-verification is possible. The standard should reflect this as well. It
is yet to be shown, but my hope is also to enable coding agents based on open models to gain better
performance out of this.

The most important motivation, however, is a tool that is a joy to work with. A lot of my design
decisions come down to me trying to actually work with it, adjusting it to what feels right, and making
the workflow actually flow.

I hope that this small project will give an idea of what programming could look like in the future.

## Vision

SnakeOIL is meant to become the layer between an idea and the code that an agent writes. You state
what the system is, what it does and what must hold. Tools check that statement before any code
exists, and a coding agent builds the program from it, in whatever programming language fits.

```text
idea ──> model (.pyoil) ──> checks ──> SysML v2 ──> coding agent ──> program
```

| Aim | State |
|---|---|
| **Describe**: parts, requirements and state machines in Python syntax, translated into standard SysML v2 | works |
| **Connect**: say which values are equal, related, passed on or only linked | partly works |
| **Behave**: say what a step changes, which events occur and how time passes | first part built, not released |
| **Reuse**: split a model into files and packages, later draw proven parts from a library | two files in one folder work, packages are being explored |
| **Generate**: build repetitive models with ordinary Python, also from data files | prototype |
| **Check**: find contradictions between requirements, prove properties of state machines and algorithms | first experiments |
| **Build**: agents build the same program from the model alone, without further questions | not started |

The whole idea stands or falls with the last row, and it is not shown yet. Planned experiments test
it: two agents that know nothing of each other build one model, weak models build from a SnakeOIL model
and from an ordinary prompt in a blind comparison, and one game is built with and without SnakeOIL
while the time is measured.

SnakeOIL prescribes no workflow and no AI model. It stays a language, and what you build around it is
yours.

**[The roadmap](docs/roadmap.md)** shows what is coming, with previews of the planned syntax.

## How it works

A model file is valid Python, so editors, `ruff` and `mypy` understand it. The translator reads the
file **without executing it**. A construct it has no place for is reported as an error with file,
line and column, not left out of the result.

**Status:** version 0.2.1, an early version. The language still changes. Everything from here on
works today unless it says otherwise; what is planned is in [the roadmap](docs/roadmap.md).

## An example

```python
"""A lamp with one requirement."""

from snakeoil import Part, attribute, requirement


class Lamp(Part):
    """A dimmable lamp."""

    level: attribute[float] = 0.5


@requirement(id="REQ-L-001")
class LevelInRange:
    subject = Lamp

    @staticmethod
    def constraint(lamp: Lamp) -> bool:
        return lamp.level <= 1.0
```

The result, written to `lamp.sysml`:

```sysml
package lamp {
    doc /* A lamp with one requirement. */
    private import ScalarValues::*;

    part def Lamp {
        doc /* A dimmable lamp. */
        attribute level : Real = 0.5;
    }

    requirement def <'REQ-L-001'> LevelInRange {
        subject lamp : Lamp;
        require constraint {
            lamp.level <= 1.0
        }
    }
}
```

## Getting started

You need Python 3.12. The translator runs from the source folder:

```bash
PYTHONPATH=src python3.12 -m snakeoil translate examples/thermostat.pyoil -o thermostat.sysml
```

Without `-o` the SysML text goes to standard output. The text of a requirement's docstring is
copied into the model as documentation, with a warning that it is not verified.

For the development tools (`ruff`, `mypy`, `pytest`) create the virtual environment with pinned
versions:

```bash
./dev venv
```

## What can be modelled

| Area | Forms | Example in `examples/` |
|---|---|---|
| Structure | parts, attributes, ports, unit types, typed and conjugated ports, interfaces, specialization, multiplicity, subsetting, redefinition | `lamp_structure.pyoil`, `corpus_parts.pyoil` |
| Requirements | documentation, a subset of constraints, derivation and `satisfy` | `thermostat.pyoil`, `corpus_derivation.pyoil` |
| Actions | definitions, usages, parameters, succession flows, performs | `lamp_actions.pyoil` |
| State machines | entry and exit actions, guarded transitions | `snake.pyoil`, `snake_game.pyoil` |
| Packages | library imports, public imports, aliases, comments, visibility | `corpus_packages.pyoil`, `corpus_comments.pyoil` |

Not covered yet: actions with bodies, `do`, accept triggers, composite and parallel states, and
formal checks. [The roadmap](docs/roadmap.md) shows what is planned. Where the dialect is written
differently from the OMG SysML v2 examples is listed in [docs/deviations.md](docs/deviations.md).

## Checking the result

The SysML text can be checked with the OMG pilot implementation, which runs in a container
(`podman` or `docker`, network for the first build):

```bash
./dev image
PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check thermostat.sysml
```

`python tools/model_compare.py a.sysml b.sysml` tells whether two SysML files mean the same.

## Editor

For Emacs, `tools/emacs/snakeoil-mode.el` opens `.pyoil` files in a mode derived from
`python-mode`. `C-c C-v` checks the file with `ruff` and `mypy`.

```elisp
(load "/path/to/SnakeOIL/tools/emacs/snakeoil-mode.el")
```

## Development

```bash
./dev test     # tests (in the container; DEV_MODE=local runs the tools directly)
./dev lint
./dev types
```

The project is built specification first: requirements, architecture and tests are in `specs/`, and
the list of changes is in [CHANGELOG.md](CHANGELOG.md). How AI was used and who checked the result
is described in [docs/ai-use.md](docs/ai-use.md). To cite SnakeOIL, see `CITATION.cff`.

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
* [Differences from the OMG examples](docs/deviations.md)
* [Roadmap: what is planned, with previews](docs/roadmap.md)
* [How AI was used](docs/ai-use.md)
* [Related work: a comparison](docs/related-work.md)
* [Bibliography](docs/bibliography.md)

## License

Copyright (C) 2026 Stefan Reiterer

SnakeOIL is free software: you can redistribute it and modify it under the terms of the
Mozilla Public License, version 2.0. See `LICENSE`.

The ports of OMG SysML v2 examples in `omg-examples/` are adaptations of EPL-2.0 models and
stay under the Eclipse Public License 2.0; see `omg-examples/LICENSE` and
`omg-examples/NOTICE.md`. Run `tools/link_examples.sh` once after cloning: the checks read
them from `third_party/omg-ports/`.

The OMG SysML v2 release and the pilot implementation are downloaded into `third_party/` by
script, are not part of this repository and stay under their own license (EPL-2.0).

## Disclaimer

As you can guess, this project is written with AI assistance. However, we should not stop thinking for
ourselves. I am well aware that most of the single ideas here have been done before in some form, and
many of mine didn't come out of thin air. What I believe is new is the combination, which grew out of
my own use cases in simulation. In my research, at the time of writing, I found no fully comparable
project; see the [comparison](docs/related-work.md). The easier things become, the more important it
is to come up with new ways of doing things. I included a detailed history of what was decided and
when. The copyright status of AI-assisted work is not fully settled. As far as I understand European
copyright, it protects a person's own intellectual creation, not ideas as such. The history therefore
documents my part in the creation process.

However, we all stand on the shoulders of giants. Hence, I will try to include the sources of the work
I build on (see the [bibliography](docs/bibliography.md)). AI is trained on a lot of existing work, so
the natural thing is to ask it to make notes of where concepts and ideas originally come from, and to
check them.

I also make this language standard free as a learning experience and for teaching purposes. I
personally think that, since AI was largely built on other people's work, its output should be open, to
give back to the public. Hence, an open source license.
