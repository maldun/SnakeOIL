# Validation tests: G-CONNECT.VALUE (commit 1059987)

**Goal:** G-CONNECT.VALUE: a person states in the model that two values are equal, that a new value equals an existing one, or that values are related by a formula; a closed, reusable part hands its own port on to a part inside, and its ports can be connected wherever it is used.
**Exit criterion:** OC-1 to OC-5 for variants 1 to 3 and OC-6 to OC-8 of `goal.md`, and VAL-005 of `test-spec.md`.
**Deployed version:** `1059987` on `main`, current-state deployment, no release (`../../deployment/current-state.md`). Results are feedback on that state, not release validation evidence.
**User documentation:** the README sections "Connecting values and ports" and "Relations and formulas"; examples `examples/irrigation.pyoil` and `examples/relations.pyoil`.
**Suggested testers:** maldun (validator of VAL-005, postponed by maldun on 2026-12-26 until more examples are seen and the syntax feels familiar); a Python programmer of the group who has not written SysML.

These are suggestions; run them when it suits you. The goal is closed without waiting for them, so VAL-005 stays open until then. A bug or a failed test becomes a feedback item and a new goal.
Observe without helping, write down what happens, keep the model files and messages (recordings only with consent, pseudonymized) and try things that are not listed.

Setup, once, in a checkout of `main`: `./dev venv`, `./dev image`, `tools/link_examples.sh`, `export PYTHONPATH=src`, `mkdir -p out`. Translate with `.venv/bin/python -m snakeoil translate NAME.pyoil -o out/NAME.sysml`; check with `.venv/bin/python -m snakeoil.refcheck check out/NAME.sysml`.

## User tests
Tests 1 to 3 together are VAL-005. Use the README and the two examples; for test 3 only the messages.

| # | Task (a goal, not click instructions) | Criterion | Expected result | Result (filled by the tester) |
|---|---|---|---|---|
| 1 | Write a model of a system you know, not one of the examples, in which: two values are always equal; a part shows a value of another part; a value follows from others by a formula; a relation must always hold; a closed part that you define once hands its own port on to a part inside; that part is used twice, and you connect to a port of only one of the two | VAL-005, OC-1, OC-2, OC-3, OC-6, OC-7 | It translates without a message. Reading the SysML, you find each statement as you meant it: `bind ... = ...;`, `attribute ... = ...;`, the formula, `assert constraint { ... }`, the `bind` inside the closed part, and one `interface ... connect` that ends at exactly the one use | |
| 2 | Let the pilot check the result | VAL-005, OC-6 | ACCEPTED, without an error or a warning | |
| 3 | Make two mistakes on purpose, one at a time, for example a port that does not exist in a `connect`, then a text value set equal to a number. Correct each from the message alone | VAL-005, OC-4 | File, line, column and reason each time, nothing is written, and the message is enough without the documentation | |
| 4 | Copy your model to a `.py` file, check it with `ruff` and `mypy --strict`, and run it with Python | OC-5 | No finding and no error; running it does nothing visible | |
| 5 | Take one public SysML v2 example that binds values or hands a port on (for example from the OMG release under `third_party/omg-examples/`), write it in the language and compare the two | OC-8 | The translation states the same as the original; the differences are only those listed in `docs/deviations.md` | |

Tests 1 to 4 were tried by the agent on 2026-12-28 with a heating system (a boiler, a thermometer and the same radiator used twice): the model translated without a message, the pilot accepted it, the two mistakes (`kitchen_heater.outlet`, a `str` bound to a `float`) stopped with file, line, column and reason and wrote nothing, and `ruff`, `mypy --strict` and Python reported nothing. That shows the tests can be done; it is no validation result.

## Provisional requirements to settle (M37)
None: no requirement of the project is marked `Provisional:`.

## Assumptions to check
| ASM | Statement | Test # | Result |
|---|---|---|---|
| ASM-001 | Python 3.12, podman (rootless) and network access for the installation are available | setup | |

## Re-validation of previous feedback items
None for this goal.

## Numeric agreement (margins fixed in Plan)
None.

## Quality in use (ISO/IEC 25019, context of use from quality.md)
| Dimension | What to observe | Test # | Contexts not covered |
|---|---|---|---|
| Effectiveness | the statements come out as meant, with the README and without help | 1, 2 | Windows and macOS; models split into files |
| Freedom from risk | no statement is dropped or changed in silence; a wrong one is refused | 1, 3 | models for the overlay |
| Satisfaction | would you write the connections of your next model this way? | after all tests | |

## Exploratory part
- Is it clear when to write `motor.speed` and when `Motor.speed`? (`Class.name` works only if one member has that class.)
- Did you want a deeper path (`a.b.c`) as an end of `bind` or `connect`? Not supported yet.
- Did a unit mismatch go unnoticed in a relation? Units are not checked.
- What is missing? Known and planned: passing a value from one part to another and linking values (G-CONNECT.LINK).
