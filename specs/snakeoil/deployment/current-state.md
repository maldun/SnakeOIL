# Current-state deployment: SnakeOIL (goal G-MVP)

Not a release: no tag. Refreshed after every green task merge.

- **Commit:** `0750c55` on `goal/mvp`, 2026-12-13 16:44. Not merged into `main`; pushed to `origin/goal/mvp`.
- **Stages passed on it** (local run, no CI): all 10 of `stages.yaml`, the pilot steps included: unit 334, acceptance 677, integration 21, large 18 + 13 + 18 + 1.
- **Real run on it:** `examples/thermostat.pyio` translates (two prose warnings, exit code 0) and the real pilot says ACCEPTED.
- **Built:** slices 1 to 9 (T-01 to T-51), amendments A-01 to A-27, and the fixes of A-26 parts 8 to 13 and of the third verification (H-1, H-2, M-1, M-2, `trigger=None`).
- **How to reach it:** check out the commit and follow "Try it"; there is no server and no artifact.
- **Verification:** `verification-report-g-mvp-3.md` (verified `856526a`) proposes **Not verified**; the verdict is maldun's and is not given. The fixes after it are not verified by a second session. History of the slice reports: `handover.md`.

## Known gaps (from `verification-report-g-mvp-3.md`)
- Open blockers, both for a person: protected checks changed without an approval record (B-1); no SysML-literate review of the OMG ports (B-2).
- Goal records are incomplete (`goal_check` errors, CORPUS not agreed) and many requirements are still `Draft`.
- No CI, so `merge_gate.py` cannot pass.
- The translator exits 0 and writes a file for: a requirement id equal to a part definition name, the same method name for an entry and an exit action, a wrongly typed default, a non-boolean constraint (the pilot only warns), a guard that returns a string (no warning at all).
- Statements in the body of a `@port` method are not read.
- `architecture.sysml` does not mirror the node tree; the code rules of the updated workflow are not met.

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
- Covered: slice 8 (package forms of OMG training 01: library imports `from snakeoil.lib.isq import TorqueValue` and `from snakeoil.lib import isq`, `public_import(...)`, aliases `Car = Automobile`, `comment(...)` named or unnamed and `about=...`, docstrings as `doc`, `@private` / `@public`; the three `examples/corpus_packages.pyio`, `corpus_comments.pyio`, `corpus_documentation.pyio`; deviation D-13 proposed), slice 7 (structure forms: attribute definition members, `Ref`, `Many`, `abstract`, bases for specialization, `subsets("name")`, `redefines(Class.member)`; the four `examples/corpus_*.pyio`, OMG training 02 to 05, deviation D-11), slice 6 (state machines: `StateMachine`, `State`, `on_entry`, `on_exit`, `transition`, each method under `@staticmethod`; the Snake model `examples/snake.pyio`), slice 5 (Flashlight actions: `Action`, `Param`, `flow`, `perform`, action usages as `x = X()`, performs in parts and `connect(..., perform=...)`; the full Flashlight example), slice 4 (structure half of Flashlight: attribute and port definitions, typed and conjugated ports, nested parts, interfaces; deviations in `docs/deviations.md`), slice 1 (container recipe, `./dev`, reference check), slice 2 (vocabulary, diagnostics, structure reader and writer, translate command) and slice 3 (requirements with prose and constraints).
- Covered: slice 9 (requirement derivation, `RequirementDerivationExample`): `class R(Requirement)`, `class D(Derivation)` with `Original[R]` / `Derived[R]`, module-level part usages `x = T(a=A())`, `@usage` contexts with `ref`, `satisfy(R, by="a.b")` and derivation calls, written as `requirement def`, `#derivation connection def`, `part x : T { ... }`, `ref :>>`, `satisfy requirement`, `#derivation connection : D { end r ::> x; }` and `private import RequirementDerivation::*;`; the example `examples/corpus_derivation.pyio` translates and the real pilot accepts it (T-44 to T-48, verified with findings, `verification-report-slice9.md`).
- Since T-50: a construct the language does not read (an unknown decorator such as `@final`, a class keyword, an extra member of a requirement, machine or state, a method without its mark) is an error at its line; before, it was dropped without a message.
- Since A-24 to A-27 and the fixes of 2026-12-13, also errors: type parameters, a base named twice, assignment targets that are not plain names, arguments and signatures of the marks and their methods that have no place in the model (table in `docs/deviations.md`); defaults and values of ports; an integer beyond -2147483647 to 2147483647; extra parameters of a `trigger=` lambda. `trigger=None` means no trigger.
- The SysML text is UTF-8, to the file and to standard output, in every locale.
- Not yet: actions with bodies, `do`, accept triggers, composite and parallel states in state machines, constraints inside derivation-related requirement definitions, formal checks.
- Known limits: docstrings of every element are written as `doc` (A-21, T-43); an alias is no type name (reported as an error since T-42, by decision). Fixed by T-42: a wrong library member (`isq.Nope`) is an error at its line.
- Real runs on 2026-11-19: the example `examples/thermostat.pyio` translates and the real pilot accepts the result; a faulty model gives two messages and exit code 1.
- Real runs on 2026-11-24: `examples/lamp_structure.pyio` and the Flashlight structure port (`third_party/omg-ports/`, untracked) translate and the real pilot accepts both.
- Real runs on 2026-11-27: `examples/lamp_actions.pyio` translates to the golden text and the full Flashlight port (`third_party/omg-ports/flashlight.pyio`, untracked) translates; the real pilot accepts the translation of the port (identical to the text of prototype test PRT-09).
- Real runs on 2026-11-29: the four corpus examples translate to the golden texts `tests/helpers/golden/corpus_*.sysml` and the real pilot accepts them (SMOKE-TRN-005, PRT-13 to PRT-17); the 17 large checks pass; ruff and strict mypy are clean. Slice 7 is implemented, not verified yet.
- Real runs on 2026-11-28: `examples/snake.pyio` translates to the golden text `tests/helpers/golden/snake.sysml` and the real pilot accepts it (SMOKE-TRN-004, PRT-12). 465 fast tests and 13 large checks pass; ruff and strict mypy are clean.
- Real runs on 2026-11-30 (slice 8 verification): 578 fast tests and 20 large checks pass; all 12 examples translate to their goldens and the real pilot accepts all 12 translations and all 13 goldens; strict mypy clean on `src` and on the examples.
