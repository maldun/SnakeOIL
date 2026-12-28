# Validation tests: G-BEHAVIOR.DEMAND (commit 4dce32a)

**Goal:** G-BEHAVIOR.DEMAND: a programmer states what a requirement demands in ordinary Python, in a short form for simple demands and a longer one for demands with values, cases and stricter versions.
**Exit criterion:** OC-1 to OC-7 of `goal.md`. No VAL criterion was set in Plan; these tests use the outcome criteria.
**Deployed version:** `4dce32a` on `goal/behavior`, current-state deployment, no release (`../../deployment/current-state.md`). Results are feedback on that commit, not release validation evidence.
**User documentation:** `docs/requirements.md` on `goal/behavior.demand` (`4e3433b`).
**Suggested testers:** maldun; a Python programmer of the group who has not written SysML.

These are suggestions; run them when it suits you. The goal is closed without waiting for them. A bug or a failed test opens a new goal.
Observe without helping, write down what happens, keep the model files and messages (recordings only with consent, pseudonymized) and try things that are not listed.

Setup, once, in a checkout of `goal/behavior.demand`: `./dev venv`, `./dev image`, `export PYTHONPATH=src`. Translate with `.venv/bin/python -m snakeoil translate model.pyoil -o model.sysml`; check with `.venv/bin/python -m snakeoil.refcheck check model.sysml`. Use only the user guide.

## User tests
| # | Task (a goal, not click instructions) | Criterion | Expected result | Result (filled by the tester) |
|---|---|---|---|---|
| 1 | Take a part of your own and one simple demand on it ("the limit is above zero"). State it once as briefly as possible and once in the long form, each with an explanation | OC-1 | Both results have the same subject, explanation and condition; only name and id differ | |
| 2 | State a demand with at least three conditions, two of which hold only in a certain case | OC-2 | Each condition is its own `require constraint`; a conditional one reads `case implies condition` | |
| 3 | State a requirement with a limit of its own, then a stricter version of it, and have the result checked | OC-3 | The second is written `:>` the first with `attribute :>>` and the new limit; the pilot says ACCEPTED | |
| 4 | Make these mistakes one at a time: demand nothing; leave out the ending after `assert`s; misspell a value of the requirement | OC-4 | Each time file, line and reason; no output file is written; you can fix it from the message alone | |
| 5 | Misspell the name of an attribute of the part and find it without the translator | OC-5 | `mypy` as in the guide (or your editor) names the line and the wrong name | |
| 6 | Add a helper function without a mark, then mark it as unchecked | OC-7 | First a warning with name and place saying it is left out; then a warning that unchecked code remains; the function is in neither result | |
| 7 | Translate a model you wrote before this goal and compare with its earlier result | OC-6 | No difference. Checked by the agent on 2026-12-26 for the example files present at `plan-baseline-behavior.demand`: identical | |

## Provisional requirements to settle (M37)
None: no requirement of the project is marked `Provisional:`.

## Assumptions to check
| ASM | Statement | Test # | Result |
|---|---|---|---|
| ASM-001 | Python 3.12, podman (rootless) and network access for the installation are available | setup | |

## Re-validation of previous feedback items
None.

## Numeric agreement (margins fixed in Plan)
None.

## Quality in use (ISO/IEC 25019, context of use from quality.md)
| Dimension | Measure and target (from quality.md) | Test # | Contexts not covered |
|---|---|---|---|
| Effectiveness | programmers who write a small model from the documentation and get valid SysML without help; target to be set by maldun | 1 to 3 | Windows and macOS; models over a few hundred classes; concurrent use |
| Efficiency | no bound; the author does not wait noticeably | 1 to 3 | |
| Satisfaction | "I would write my next model in SnakeOIL" (5-point), median at least 4 (proposal) | after all tests | |
| Freedom from risk | no translation that looks valid and is not: the pilot accepts every result | 1 to 3, 7 | models for the overlay, see the exploratory part |
| Context coverage | requirements on parts; rules about a machine and formal checks are not part of this goal | all | |

## Open deferrals (M26)
| TD | What a tester should look at | Decision (schedule / extend with reason / drop with reason) |
|---|---|---|
| Secrets scan and security scanners (P-13) | nothing | extend: deferred to G-CONCEPT.DIST (maldun, 2026-12-24) |

## Exploratory part
- What is missing? What would you use this for?
- Build parts or requirements by code and run the overlay. Do all requirements arrive in the plain model? The known gaps are listed at the end of the guide and belong to G-OVERLAY; anything else is a new finding.
- Which demand could you not express at all?
