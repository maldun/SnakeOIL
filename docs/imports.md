# Splitting a model into files

A model file can use definitions of another model file in the same folder, with Python's own
`import`. Each file gives a SysML package of its own.

## Two files

`engine.pyoil`:

```python
"""An engine that other models can use."""

from snakeoil import Part, attribute


class Kilowatt(float):
    """Power in kilowatts."""


class Engine(Part):
    power: attribute[Kilowatt]
```

`car.pyoil`:

```python
"""A car with an engine from another file."""

from engine import Engine, Kilowatt
from snakeoil import Part, attribute, requirement


class Car(Part):
    motor: Engine
    needed: attribute[Kilowatt]


@requirement(id="R1")
def strong_enough(c: Car) -> bool:
    return c.motor.power >= c.needed
```

Translate the car. The files it imports are translated with it:

```bash
export PYTHONPATH=src
mkdir -p out
python -m snakeoil translate car.pyoil -o out/car.sysml
```

`out` now holds `engine.sysml` and `car.sysml`. The car says where the engine comes from, and does
not repeat it:

```
package car {
    doc /* A car with an engine from another file. */
    private import ScalarValues::*;
    private import engine::Engine;
    private import engine::Kilowatt;

    part def Car {
        part motor : Engine;
        attribute needed : Kilowatt;
    }
```

* A result of an imported file has the name of that file and lies beside the one you name with `-o`.
  **A file of that name in the output folder is replaced.** The folder has to exist.
* Without `-o` only the result of the named file is printed; a note names the others.
* If any file has an error, nothing is written.
* The results do not depend on the folder the files lie in.

## Checking the results together

`car.sysml` cannot be understood without `engine.sysml`, so the OMG pilot gets both:

```bash
python -m snakeoil.refcheck check --together out/car.sysml out/engine.sysml
```

The order does not matter. Every file has its own verdict. `car.sysml` alone is rejected.

## What can be imported

* Classes derived from `Part`, attribute definitions (`Attribute`), port definitions (`PortDef`) and
  unit types such as `Kilowatt`. Actions, requirements and state machines cannot be imported.
* Only what stands at the top level of the file. A class inside another class is not public.
* Only files in the folder of the model you translate. Other folders are not searched.

A definition has to be imported to be named: as a type, a base class, a subject, a parameter or in
`redefines(Class.member)`. A path needs no import: `c.motor.power` works although `car.pyoil` may
not import the type of `power`.

Two files may each have a class `Engine`. Each file means its own, or the one it imports; one file
cannot import both.

## Messages

| Mistake | Message |
|---|---|
| The file does not exist | `the model file 'motor.pyoil' was not found in the folder of 'car.pyoil'` |
| The file has no such name | `the module 'engine' (engine.pyoil) has no name 'Motor'; it has: Engine` |
| The class stands inside another one | `'Valve' stands inside the class 'Engine'` |
| Two files import each other | `the files import each other in a cycle: car.pyoil (line 1) -> engine.pyoil (line 1) -> car.pyoil` |
| The file name is no Python name | `'my-engine' cannot be a module name: use letters, digits and underscores` |
| One name from two files | `'Engine' comes from both 'boats' and 'engine'` |
| An own class with an imported name | `'Engine' is already taken by the import of engine::Engine (line 1)` |
| A usage or class named like the module | `'engine' is also the name of an imported module` |
| A requirement with the id or name of an import or its module | `the id 'engine' is already taken by the import of engine::Engine (line 1)` |
| A name that is not imported | `'Engine' is in another file: import it to use its name` |

Each message starts with file, line and column. If the mistake is in an imported file, the message
also says which file imported it and in which line.

## What does not work yet

* `from engine import *`, `from engine import Engine as E`, imports from a folder
  (`from parts.engine import Engine`) and relative imports (`from .engine import Engine`) are an
  error that says "not supported yet".
* The core runs no Python, so it cannot use Python's own modules. `import os` is ignored with a
  warning; `import os.path` is an error. The overlay can use them, see
  [Parts and requirements built by code](requirements.md#parts-and-requirements-built-by-code-the-overlay).
* If the disk is full in the middle of writing, results that are already written stay.
