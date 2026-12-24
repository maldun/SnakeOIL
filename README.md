# SnakeOIL - Snake Outcome and Intent Language

SnakeOIL is an agent friendly meta language based on SysML v2 and Python. You write a model in a
Python dialect (files ending in `.pyoil`), and SnakeOIL translates it into SysML v2 textual notation.

A model file is valid Python, so editors, `ruff` and `mypy` understand it. The translator reads the
file **without executing it**. A construct it has no place for is reported as an error with file,
line and column, not left out of the result.

**Status:** version 0.1.0, not released yet. The language still changes.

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
formal checks. Where the dialect is written differently from the OMG SysML v2 examples is listed in
[docs/deviations.md](docs/deviations.md).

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

## License

Copyright (C) 2026 Stefan Reiterer

SnakeOIL is free software: you can redistribute it and modify it under the terms of the
Mozilla Public License, version 2.0. See `LICENSE`.

Examples of the OMG SysML v2 release are downloaded into `third_party/` by script, are not
part of this repository and stay under their own license (EPL-2.0).
