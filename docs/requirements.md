# Writing requirements in SnakeOIL

A requirement says what a part must satisfy. You write it in ordinary Python, and the translator
reads the text without running it:

```bash
export PYTHONPATH=src
python -m snakeoil translate model.pyoil -o model.sysml
```

Every demand is about one **subject**: the part that the parameter is annotated with.

## Short form: a function

One marked function with one parameter. The docstring is the prose.

```python
from snakeoil import Part, attribute, requirement


class Clock(Part):
    limit: attribute[float]


@requirement(id="R1")
def limit_is_positive(c: Clock) -> bool:
    """The limit is above zero."""
    return c.limit > 0.0
```

The result is a `requirement def <'R1'> limit_is_positive` with `subject c : Clock;` and one
`require constraint { c.limit > 0.0 }`. The translator warns that prose is not verified.

## Long form: a class

A class holds the same demand in a method `constraint(self, c: Clock)`. Use it when the
requirement has values of its own or stricter versions.

```python
from snakeoil import Part, always, attribute, implies, requirement


class Clock(Part):
    elapsed: attribute[float]
    ringing: attribute[bool]


@requirement(id="R4")
class RingsSoon:
    longest = 60.0

    def constraint(self, c: Clock) -> bool:
        return always(implies(c.ringing, c.elapsed <= self.longest))


@requirement(id="R5")
class RingsAtOnce(RingsSoon):
    """For the bedroom."""

    longest = 5.0
```

* `longest = 60.0` becomes `attribute longest : Real default = 60.0;`, and `self.longest` reaches it.
  A value is a literal or a constant expression such as `24 * 60 * 60`. A text is allowed too.
* `class RingsAtOnce(RingsSoon)` is a **version**: it becomes `requirement def ... :> RingsSoon`
  with `attribute :>> longest default = 5.0;`.
* `always(...)` stands around a whole demand; the result carries the comment `// always`.
  `implies(a, b)` is `a implies b`.

A class may also name its subject with `subject = Clock` and give the constraint as a lambda or a
`@staticmethod`.

Rules for a version:

* it has its own `@requirement(id=...)`, and its requirement is written above it;
* it has one base, the same subject, and no `constraint` of its own;
* a value keeps the type it has in the base (a whole number is accepted for a float);
* a new value that no base has gives a warning, because no constraint uses it.

## Several demands and cases

A constraint may hold `assert` statements. It then ends with `return True`. Each `assert` becomes
its own `require constraint`, together with its case.

```python
from snakeoil import Part, attribute, requirement


class Clock(Part):
    elapsed: attribute[float]
    limit: attribute[float]
    ringing: attribute[bool]


@requirement(id="R3")
def rings_in_time(c: Clock) -> bool:
    late: bool = c.elapsed > c.limit
    assert c.elapsed >= 0.0
    if late:
        assert c.ringing
    else:
        assert not c.ringing
    return True
```

This gives three blocks: `c.elapsed >= 0.0`, `c.elapsed > c.limit implies c.ringing` and
`not (c.elapsed > c.limit) implies not c.ringing`.

What a constraint may contain:

* local names at the start, each assigned once (`late` above; the expression stands in its place);
* `assert`, `if` / `elif` / `else` and `pass`, then `return True`; or a single `return <expression>`;
* comparisons, chains (`0.0 < c.limit <= 10.0`), `and`, `or`, `not`, `+ - * /`,
  `b if a else c`, `implies` and `always`;
* paths of attributes of the subject, `self.value` and literals. No other calls and no loops.

## Mistakes the translator reports

Each message names the file, line and column. Nothing is written after an error.

| You wrote | Message |
|---|---|
| only `return True` | `the constraint demands nothing` |
| `assert`s without the final return | `the constraint of 'name' must end with 'return True'` |
| `self.longst` for `self.longest` | `unknown value 'self.longst' of the requirement` |
| `assert x, "text"` | `unsupported assert with a message` |
| a loop or an assignment after the first demand | `unsupported statement in a constraint` |
| `abs(c.limit)` | `unsupported call in a constraint: only implies and always` |

A local name that nothing uses, and a demand that is the written `False`, give a warning.

A wrong name of an attribute of the part (`c.limt`) is found by the usual tools before you
translate:

```bash
MYPYPATH=src mypy --strict --scripts-are-modules model.pyoil
# model.pyoil:10: error: "Clock" has no attribute "limt"; maybe "limit"?
```

## Helper functions

A function at the top level without a mark is left out, and the translator says so. Mark it
`@unsafe` to state that you keep unchecked code on purpose. It still warns, and it still runs as
ordinary Python.

```python
from snakeoil import Part, attribute, unsafe


class Clock(Part):
    limit: attribute[float]


@unsafe
def third(x: float) -> float:
    return x / 3.0


def half(x: float) -> float:
    return x / 2.0
```

```text
warning: unsafe code remains: 'third' is not checked [third]
warning: 'half' has no mark and is left out [half]
```

A constraint cannot call either of them.

## Limits for large models

| Limit | In the file | On the command line | Default |
|---|---|---|---|
| parts of one written-out constraint | `limits(max_parts=N)` | `--max-parts N` | 10000 |
| recursion depth of Python (at least 1000) | `limits(recursion=N)` | `--recursion-limit N` | that of Python |

Each use of a local name counts again in the parts of a constraint. The command line option takes
precedence over the file. `limits` is called once, at the top level, above the first definition:

```python
from snakeoil import Part, attribute, limits, requirement

limits(max_parts=20000, recursion=5000)


class Clock(Part):
    limit: attribute[float]


@requirement(id="R1")
def band(c: Clock) -> bool:
    return c.limit > 0.0 and c.limit < 10.0
```

With imported files, each file's `max_parts` counts for that file; `recursion` counts only in the
file you translate.

## Parts and requirements built by code: the overlay

The translator reads the text only. If a model builds parts or requirement classes by running code
(see `examples/overlay_sensors/`), the overlay runs it once and writes a plain model beside it,
which you then translate:

```bash
python -P -m snakeoil.overlay examples/overlay_sensors/sensors.pyoil
python -m snakeoil translate examples/overlay_sensors/sensors.pure.pyoil
```

It needs Linux and the program `bwrap`: the code runs in a box without network and with a
read-only file system. Without a box nothing runs. Options: `--seed N`, `--strict`, `--pdb`,
`-o OUT.pure.pyoil`. Exit codes: 0 written (or already plain), 1 refused, 2 bad call or file
error. It does not overwrite a file that it did not make, or one that you edited.

### What the overlay refuses

In a model for the overlay, write requirements as classes with `subject = Part` and the
`constraint` as a lambda or a `@staticmethod`. The overlay reports an error and writes nothing
for:

* a requirement written as a function;
* a requirement with a method `constraint(self, ...)`, and a version of it;
* a requirement class inside a class that is not copied;
* a version without `@requirement(id=...)`.

The translator reads the first two without the overlay.

### What the overlay still loses: check the result

In these cases a requirement can be **missing** from the plain model although the overlay ends with
exit code 0. Compare the requirements in the result with the ones you expect.

* A requirement class whose `@requirement` you forgot. No message at all. The translator,
  without the overlay, reports `'Low' has no base class`.
* A class below `Requirement` inside a class without a base.
* A class made in a helper that a copied statement runs, or with `type(...)` in a helper of an
  imported file.
* A requirement function of an imported file that your file calls to mark, or a `requirement(...)`
  of your file applied to something imported.

A call of `limits` through `exec`, `eval` or a thread is also dropped without a message.

These gaps are recorded for the goal G-OVERLAY.
