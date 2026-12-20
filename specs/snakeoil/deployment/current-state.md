# Current-state deployment: SnakeOIL (goal G-MVP)

Not a release: no tag. Refreshed after every green task merge.

- **Commit:** `goal/mvp` at `2367428` (2026-12-20); the last change of `src/` and `tools/` is `57455cb` (2026-12-20); the commits since then change documents only. Not merged into `main` (382 commits ahead); 65 commits are not pushed to `origin/goal/mvp`.
- **Stages passed** (local run in a clean clone at `e945edb`, 2026-12-20; no CI): all 11 of `stages.yaml`, the pilot steps and `node-borders` included: unit 455, acceptance 715, integration 21 (1191 fast checks), large 33 + 13 + 18 + 6. `src/` and `tools/` are unchanged since that run; the fast suite passes again at `d4a5914` (1191).
- **Real run on it** (2026-12-20): all 14 files of `examples/` translate with exit code 0; the real pilot (release 2026-09.1) says ACCEPTED for `examples/thermostat.pyio` (two prose warnings) and for `examples/snake_game.pyio` (ten warnings: requirements without a constraint).
- **Built:** slices 1 to 9 (T-01 to T-51) and the amendments A-01 to A-43 (`implementation-log.md`), among them the Snake game model, the check for hidden names with a table of the pilot library, `tools/model_compare.py`, the architecture model with its node tree and the shared code in `src/snakeoil/support/`.
- **How to reach it:** check out the commit and follow "Try it"; there is no server and no artifact.
- **Verification:** the whole goal, fourth time: `verification-report-g-mvp-4.md` (tree `c71080b`, signed by maldun): **verified with accepted deviations**, on the conditions B-1 and B-2 (both maldun's). 0 Blocker, 0 High, 9 Medium, 11 Low. The verifier repeated all 11 stages in a clean clone with a venv from the lock file (1191 fast checks, 33 + 13 + 18 + 6 large) and found the translation of all 14 examples and 10 OMG ports byte-identical before and after the refactoring. History of the slice reports: `handover.md`.

## Known gaps
- Open for a person: protected checks changed without an approval record (B-1); no SysML-literate review of the OMG ports (B-2); the goal acceptances; the Medium findings of report 4 (lock file without hashes and downloads without checksums, evidence of REQ-REF-012 in unprotected tests, batch approval without log entry, goal records of CORPUS, code standard, behaviour without a requirement, release material, ports only in untracked `third_party/`).
- `goal_check`: one error (GL1, G-MVP and G-SNAKE are both open). All requirements and test requirements are Approved.
- No CI, so `merge_gate.py` cannot pass.
- Carried over from 2026-12-13 and not checked again (the amendments A-24 to A-36 fixed a part of the translator items):
  - The translator exits 0 and writes a file for: a requirement id equal to a part definition name, the same method name for an entry and an exit action, a wrongly typed default, a non-boolean constraint (the pilot only warns), a guard that returns a string (no warning at all).
  - Statements in the body of a `@port` method are not read.
- The architecture model mirrors the node tree since A-37 and the node borders of the code are closed (`node_boundary_check`: 0 errors); the code rules of the newer workflow standard are to be checked by the verifier.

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
- Since A-28: the whole Snake game (`examples/snake_game.pyio`), the output in the order of the model file (A-30), errors for names that hide an element used in a body (A-34 to A-36, with a table of the pilot library), and `tools/model_compare.py` (do two SysML files mean the same).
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
