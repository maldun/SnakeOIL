# Validation tests: G-IMPORT.PAIR (commit 53a4566)

**Goal:** G-IMPORT.PAIR: a programmer writes two model files in one folder, one using the other; translated, the pair gives a correct result that the reference tooling accepts together, and every wrong import is reported with file, line and reason.
**Exit criterion:** OC-1 to OC-3 and OC-5 of `goal.md`, and VAL-006 of `test-spec.md`.
**Deployed version:** `53a4566` on `goal/import.pair`, current-state deployment, no release (`../../deployment/current-state.md`). The code is that of `6b1ec35`, merged into `goal/connect.value`. Results are feedback on that state, not release validation evidence.
**User documentation:** `docs/imports.md`.
**Suggested testers:** maldun (validator of VAL-006); a Python programmer of the group who has not written SysML.

These are suggestions; run them when it suits you. The goal is closed without waiting for them, so VAL-006 is open until then. A bug or a failed test becomes a feedback item and a new goal.
Observe without helping, write down what happens, keep the model files and messages (recordings only with consent, pseudonymized) and try things that are not listed.

Setup, once, in a checkout of the branch: `./dev venv`, `./dev image`, `export PYTHONPATH=src`, `mkdir -p out`. Translate with `.venv/bin/python -m snakeoil translate NAME.pyoil -o out/NAME.sysml`; check a pair with `.venv/bin/python -m snakeoil.refcheck check --together out/ONE.sysml out/OTHER.sysml`.

## User tests
Tests 1 to 4 together are VAL-006. For tests 1 to 3 use the guide; for test 4 only the messages.

| # | Task (a goal, not click instructions) | Criterion | Expected result | Result (filled by the tester) |
|---|---|---|---|---|
| 1 | Write a model of your own in two files, not one of the examples: one file has a part and a unit type, the other uses both. Translate the one that uses them | VAL-006, OC-1 | Two results. The second names the first file as the origin of both definitions and does not repeat them; you can say from the results alone where each definition comes from | |
| 2 | Let the pilot check both results together | VAL-006, OC-1 | ACCEPTED for each file | |
| 3 | Change a definition in the imported file (for example, add an attribute) and translate the other file again | VAL-006, OC-1 | The result of the imported file shows the change; the other one is the same as before | |
| 4 | Make two mistakes on purpose, one at a time: a wrong name in the import, then a missing file. Correct each from the message alone | VAL-006, OC-2 | File, line and reason each time, nothing is written, and the message is enough without the documentation | |
| 5 | Use two files that each have a class of the same name in a third file | OC-5 | Each use means the definition of its own file; importing both names into one file is refused with a reason | |

Tests 1 to 4 were tried by the agent on 2026-12-28 with a garden and a pump, and the results were as expected. That shows the tests can be done; it is no validation result.

## Provisional requirements to settle (M37)
None: no requirement of the project is marked `Provisional:`.

## Assumptions to check
| ASM | Statement | Test # | Result |
|---|---|---|---|
| ASM-001 | Python 3.12, podman (rootless) and network access for the installation are available | setup | |

## Re-validation of previous feedback items
| FB | What to look at | Test # | Result |
|---|---|---|---|
| FB-01 | parts of the same name from two files are no longer mixed up | 5 | |

## Numeric agreement (margins fixed in Plan)
None.

## Quality in use (ISO/IEC 25019, context of use from quality.md)
| Dimension | What to observe | Test # | Contexts not covered |
|---|---|---|---|
| Effectiveness | the split succeeds with the guide and without help | 1 to 3 | Windows and macOS; many files; folders and packages |
| Freedom from risk | no pair that looks valid is rejected by the pilot | 2, 5 | models for the overlay |
| Satisfaction | would you split your next model this way? | after all tests | |

## Exploratory part
- A requirement id such as `engine` is easy to choose and may collide with an import. Is the message clear? (from Verify, F-2)
- Which file did you want to import and could not? Known and planned: `import *`, `as`, folders, relative imports, and importing requirements or actions.
- What is missing? What would you split into files first?
