# Current-state deployment: SnakeOIL (slices 1 to 6)

Not a release: no tag. Refreshed after every green task merge.

- **State:** branch `goal/mvp`, slices 1 to 7 implemented (T-01 to T-38) and amendments A-01 to A-17; slices 1 to 4 verified independently, slice 5 verified with findings (`verification-report-slice5.md`, verified commit 6697b96; F-1 to F-5 fixed after it, F-6 and F-8 open for the owner); slice 6 (Snake, states) verified with findings (`verification-report-slice6.md`, F-1 to F-3, F-5, F-7 fixed); slice 7 (structure forms) implemented 2026-11-29 and verified with findings (`verification-report-slice7.md`, F-1 to F-3 fixed, F-4 to F-6 and F-8 to F-12 open)
- **Date:** 2026-11-28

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
- Covered: slice 7 (structure forms: attribute definition members, `Ref`, `Many`, `abstract`, bases for specialization, `subsets("name")`, `redefines(Class.member)`; the four `examples/corpus_*.pyio`, OMG training 02 to 05, deviation D-11), slice 6 (state machines: `StateMachine`, `State`, `on_entry`, `on_exit`, `transition`, each method under `@staticmethod`; the Snake model `examples/snake.pyio`), slice 5 (Flashlight actions: `Action`, `Param`, `flow`, `perform`, action usages as `x = X()`, performs in parts and `connect(..., perform=...)`; the full Flashlight example), slice 4 (structure half of Flashlight: attribute and port definitions, typed and conjugated ports, nested parts, interfaces; deviations in `docs/deviations.md`), slice 1 (container recipe, `./dev`, reference check), slice 2 (vocabulary, diagnostics, structure reader and writer, translate command) and slice 3 (requirements with prose and constraints).
- Not yet: actions with bodies, `do`, accept triggers, composite and parallel states in state machines, the OMG example corpus (G-MVP exit criterion), formal checks.
- Real runs on 2026-11-19: the example `examples/thermostat.pyio` translates and the real pilot accepts the result; a faulty model gives two messages and exit code 1.
- Real runs on 2026-11-24: `examples/lamp_structure.pyio` and the Flashlight structure port (`third_party/omg-ports/`, untracked) translate and the real pilot accepts both.
- Real runs on 2026-11-27: `examples/lamp_actions.pyio` translates to the golden text and the full Flashlight port (`third_party/omg-ports/flashlight.pyio`, untracked) translates; the real pilot accepts the translation of the port (identical to the text of prototype test PRT-09).
- Real runs on 2026-11-29: the four corpus examples translate to the golden texts `tests/helpers/golden/corpus_*.sysml` and the real pilot accepts them (SMOKE-TRN-005, PRT-13 to PRT-17); the 17 large checks pass; ruff and strict mypy are clean. Slice 7 is implemented, not verified yet.
- Real runs on 2026-11-28: `examples/snake.pyio` translates to the golden text `tests/helpers/golden/snake.sysml` and the real pilot accepts it (SMOKE-TRN-004, PRT-12). 465 fast tests and 13 large checks pass; ruff and strict mypy are clean.
