# Prototype test runs, 2026-11-19

Hardware HW-owner (Linux 6.18, Python 3.12.15, podman 5.7.1 rootless), branch `goal/mvp.core` at bfc2961, pilot release 2026-09.1. Declaration: `prototype-tests.yaml` (staged draft, not yet installed). Scratch files lived in the session scratchpad.

| Test | Command and observed result | Outcome |
|---|---|---|
| PRT-01 | `refcheck fetch` fetched release 2026-09.1; `refcheck check "Flashlight Example.sysml"`: ACCEPTED, exit 0. A broken file (`attribute x : ;`): REJECTED, `ERROR line 3 column 17: no viable alternative at input ';'`, exit 1 | pass |
| PRT-02 | `translate examples/thermostat.pyoil` exit 0 (two warnings: prose not verified); second run `cmp` identical; `refcheck check` on the output: ACCEPTED, exit 0 | pass |
| PRT-03 | `./dev test`: 322 passed, 8 deselected; `./dev lint`: all checks passed; `./dev types`: no issues in 24 files | pass |
| PRT-04 | `pytest -q tests/acceptance/reader tests/unit`: 75 passed. The marker-file tests (no model code runs) are in that set. Round 03 `expr_spike.py` not re-run | pass |
| PRT-05 | `refcheck check prototype/rounds/01/snake_expected.sysml`: ACCEPTED, exit 0. Output form only; the reader side is slice 4 | pass |
| PRT-06 | `translate` of a model with an unsupported construct (line 4, column 5) and an undefined type (line 5, column 8): both reported with file, line, column and name in one run, exit 1, no output file | pass |

Limits: PRT-04 and PRT-06 test the reader through the acceptance and unit suites and one hand-written broken model; the pilot version and the run count are single runs, so uncertainty is not stated. Timing was not part of any test.

## Slice 4 additions (2026-11-19)

| Test | Result | Evidence |
|---|---|---|
| PRT-07 pilot accepts the SysML of the Flashlight structure half | pass | `python -m snakeoil.refcheck check flash_structure.sysml` (scratchpad, hand-written: attribute defs, port defs with `out`, nested part usages, conjugated ports `~`, `interface ... connect ... to ...;`): `ACCEPTED`, pilot release 2026-09.1 |
| PRT-08 the Python forms pass strict mypy and ruff | pass | spike file with a stub vocabulary (`Attribute`, `PortDef`, `Port`, `Out`, `type Conjugate[P] = P`, `connect(...)`) and the lamp forms: `mypy --strict`: no issues; `ruff check`: all checks passed. `~P` in an annotation is rejected by mypy (reason for `Conjugate[P]`) |

Fingerprints and the entries of `prototype-results.yaml` are added with `req_prototype_tests.py --fingerprint --update` after the owner installs the declaration (PRT-07, PRT-08 are in the staged `prototype-tests.yaml`).

## Slice 5 addition (2026-11-27)

| Test | Result | Evidence |
|---|---|---|
| PRT-09 the pilot accepts the def-plus-usage SysML of the whole Flashlight example | pass | `PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check specs/snakeoil/prototype/runs/prt-09-flashlight-def-usage.sysml`: `ACCEPTED`, pilot release 2026-09.1. The file is the expected output for the Flashlight port: `action def IlluminateRegion` with nested actions, untyped `in onOffCmd;`, two succession flows, `action illuminateRegion : IlluminateRegion;`, performs with bindings in three parts, `perform` in the interface body. First spike 2026-11-25 (an `action def` alone is rejected: `Couldn't resolve reference to Feature 'illuminateRegion'`); the text of `examples/lamp_actions.pyoil` was accepted 2026-11-27 |

The declaration of PRT-09 is staged (`prototype-tests-prt09.yaml` in the scratchpad `stage/`) for the owner, because `prototype-tests.yaml` is protected and not yet installed. The entry in `prototype-results.yaml` and its fingerprint follow after the install (`req_prototype_tests.py --fingerprint --update --ids PRT-09`).

## Re-runs and new tests, 2026-11-27 (HW-owner, `goal/mvp`)

| Test | Result | Evidence |
|---|---|---|
| PRT-07 (command made repeatable) | pass | `refcheck check tests/helpers/golden/lamp_structure.sysml`: ACCEPTED (pilot 2026-09.1) |
| PRT-08 | pass | copy of `examples/lamp_structure.pyoil` as .py: `mypy --strict`: no issues; `ruff check`: all checks passed |
| PRT-10 the Python forms of the actions pass strict mypy and ruff | pass | copy of `examples/lamp_actions.pyoil`: `mypy --strict`: no issues; `ruff check`: all checks passed (with `# noqa: F821` on the bindings, D-8) |
| PRT-11 reader and writer give the golden text for the action look-alike | pass | `translate examples/lamp_actions.pyoil \| cmp - tests/helpers/golden/lamp_actions.sysml`: identical |

The declaration of PRT-01..08, 10 and 11 is a reconstruction proposed in `proposed-prototype-tests-prt01-08.yaml` (the original was never installed). 

### Re-run of the stale tests PRT-01 to PRT-04 and PRT-06 (2026-11-27)

| Test | Result | Evidence |
|---|---|---|
| PRT-01 | pass | pilot check of the pinned Flashlight example from `third_party/`: ACCEPTED; a broken file (`attribute x : ;` at line 2): REJECTED, `ERROR line 2 column 17: no viable alternative at input ';'`, exit 1. **`refcheck fetch` was not repeated**: it timed out (`urlopen error [Errno 110]`, existing files unchanged); the example and pilot were already present |
| PRT-02 | pass | `translate examples/thermostat.pyoil` exit 0 (two prose warnings), second run `cmp` identical, `refcheck check`: ACCEPTED |
| PRT-03 | pass | `./dev test`: 423 passed, 12 deselected; `./dev lint`: all checks passed; `./dev types`: no issues in 27 source files |
| PRT-04 | pass | `pytest -q tests/acceptance/reader tests/unit`: 143 passed |
| PRT-06 | pass | a model with `while True:` in a part (line 5) and `attribute[Missing]` (line 7): both reported with file, line, column and name, exit 1, no output file. The command is manual (no fixture file is kept) |
