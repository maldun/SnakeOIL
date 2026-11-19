# Current-state deployment: SnakeOIL (slices 1 to 3, merged into goal/mvp)

Not a release: no tag. Refreshed after every green task merge.

- **State:** branch `goal/mvp` at the merge of `goal/mvp.core` (ff2ffc1), slices 1 to 3 implemented (T-01 to T-18) and amendments A-01 to A-07; all verified independently with findings (fixed or decided, see the verification reports)
- **Date:** 2026-11-19

## Try it
```bash
./dev venv                 # once: Python 3.12 virtual environment in .venv
./dev image                # once: build the development image (JDK 21, Python 3.12)
export PYTHONPATH=src
.venv/bin/python -m snakeoil translate examples/thermostat.pyio -o /tmp/out.sysml
.venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml        # the real OMG pilot says ACCEPTED or REJECTED
```
Without `-o` the SysML text goes to standard output. Problems go to standard error as `file:line:column: kind: message [name]`. Exit codes of `translate`: 0 no error, 1 the model has an error (nothing written), 2 the translator failed (missing or unreadable file, bad call). The first pilot check downloads the pinned kernel (126 MB).

Write your own model like `examples/thermostat.pyio`: parts (`class X(Part)`), attributes (`attribute[T]`), ports (`Port[In, T]` or a `@port` function), unit types (`class Celsius(float)`), and requirements (`@requirement(id=...)` classes with a docstring as prose, `subject = Part` and a `constraint` function or lambda built from comparisons, and/or/not, + - * /, `implies(a, b)` and `always(p)`). Prose gives a warning that it is not verified.

## What it covers and what not (see prototype/status.md)
- Covered: slice 1 (container recipe, `./dev`, reference check), slice 2 (vocabulary, diagnostics, structure reader and writer, translate command) and slice 3 (requirements with prose and constraints).
- Not yet: state machines and guards (slice 4), the OMG example corpus (G-MVP exit criterion), formal checks.
- Real runs on 2026-11-19: the example `examples/thermostat.pyio` translates and the real pilot accepts the result; a faulty model gives two messages and exit code 1.
