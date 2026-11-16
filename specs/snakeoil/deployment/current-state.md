# Current-state deployment: SnakeOIL (slice 1 and 2)

Not a release: no tag. Refreshed after every green task merge.

- **State:** branch `goal/mvp.core`, slices 1 and 2 implemented (T-01 to T-12); not verified yet for slice 2
- **Date:** 2026-11-16

## Try it
```bash
./dev venv                 # once: Python 3.12 virtual environment in .venv
./dev image                # once: build the development image (JDK 21, Python 3.12)
export PYTHONPATH=src
.venv/bin/python -m snakeoil translate examples/thermostat_structure.pyio -o /tmp/out.sysml
.venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml        # the real OMG pilot says ACCEPTED or REJECTED
```
Without `-o` the SysML text goes to standard output. Problems go to standard error as `file:line:column: kind: message [name]`. Exit codes of `translate`: 0 no error, 1 the model has an error (nothing written), 2 the translator failed (missing or unreadable file, bad call). The first pilot check downloads the pinned kernel (126 MB).

Write your own model like `examples/thermostat_structure.pyio`: parts (`class X(Part)`), attributes (`attribute[T]`), ports (`Port[In, T]` or a `@port` function), unit types (`class Celsius(float)`).

## What it covers and what not (see prototype/status.md)
- Covered: slice 1 (container recipe, `./dev`, reference check) and slice 2 (vocabulary, diagnostics, structure reader and writer, translate command).
- Not yet: requirements with formal parts and prose (slice 3), state machines and guards (slice 4), the OMG example corpus (G-MVP exit criterion), formal checks.
- Real runs on 2026-11-16: the example translates and the real pilot accepts the result; a faulty model gives two messages and exit code 1.
