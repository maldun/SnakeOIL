# Prototype test runs, 2026-11-19

Hardware HW-owner (Linux 6.18, Python 3.12.15, podman 5.7.1 rootless), branch `goal/mvp.core` at bfc2961, pilot release 2026-09.1. Declaration: `prototype-tests.yaml` (staged draft, not yet installed). Scratch files lived in the session scratchpad.

| Test | Command and observed result | Outcome |
|---|---|---|
| PRT-01 | `refcheck fetch` fetched release 2026-09.1; `refcheck check "Flashlight Example.sysml"`: ACCEPTED, exit 0. A broken file (`attribute x : ;`): REJECTED, `ERROR line 3 column 17: no viable alternative at input ';'`, exit 1 | pass |
| PRT-02 | `translate examples/thermostat.pyio` exit 0 (two warnings: prose not verified); second run `cmp` identical; `refcheck check` on the output: ACCEPTED, exit 0 | pass |
| PRT-03 | `./dev test`: 322 passed, 8 deselected; `./dev lint`: all checks passed; `./dev types`: no issues in 24 files | pass |
| PRT-04 | `pytest -q tests/acceptance/reader tests/unit`: 75 passed. The marker-file tests (no model code runs) are in that set. Round 03 `expr_spike.py` not re-run | pass |
| PRT-05 | `refcheck check prototype/rounds/01/snake_expected.sysml`: ACCEPTED, exit 0. Output form only; the reader side is slice 4 | pass |
| PRT-06 | `translate` of a model with an unsupported construct (line 4, column 5) and an undefined type (line 5, column 8): both reported with file, line, column and name in one run, exit 1, no output file | pass |

Limits: PRT-04 and PRT-06 test the reader through the acceptance and unit suites and one hand-written broken model; the pilot version and the run count are single runs, so uncertainty is not stated. Timing was not part of any test.
