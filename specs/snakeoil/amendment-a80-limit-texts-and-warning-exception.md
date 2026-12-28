# Amendment A-80: texts of the limits, and no warning beside an error (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand-5.md`, V-23, V-24, V-25; the point of T-59 on REQ-DGN-017 and REQ-RQR-050; V-22 (fixed in T-62). Until this amendment is signed, the approved texts stay in force and nothing below is applied.

Decided by maldun in the chat: the warnings of REQ-RQR-050 and REQ-RQR-061 are not given beside an error of the same requirement (2026-12-25, `handover.md`); draft this amendment with the exception and the setting twice (2026-12-25).

## Please decide
Signing accepts the proposals. To change one, write it here or say so before you sign.

| # | Question | Proposal |
|---|---|---|
| 1 | V-23: which file does the message name? | The file that is being read or written. For an imported file the message also says that `limits(recursion=N)` belongs in the translated file. Needs code |
| 2 | V-24: more than 200 nested parentheses or 100 levels of indentation | Correct the text, keep the code: the syntax error with its line (exit 1) is the better message |
| 3 | V-25: the highest value of both limits | 2147483647, as the code has it; Python takes no larger recursion limit |
| 4 | What is an error-free requirement? | Reading it found no error. A name clash of two definitions is found later, when writing, and keeps the warning |
| 5 | REQ-DGN-026 and REQ-RQR-061 (new value in a version) follow the same rule in the code since T-59. Their texts too? | Not in this amendment; you named only REQ-DGN-017 and REQ-RQR-050. Say so and they are added |

## Requirements
| ID | Change | Proposed text |
|---|---|---|
| REQ-DGN-017 | relax | If a constraint of an error-free requirement has the constant False as a possible result, then the SnakeOILSystem shall warn that the requirement fails in this case, naming the requirement and the line. |
| REQ-RQR-050 | relax (open) | If a constraint of an error-free requirement has the constant False as a possible result, then the RequirementReader shall report a warning naming the requirement and the line. |
| REQ-DGN-030 | tighten | If a call of `snakeoil.limits` stands in another place, stands twice, gives a setting twice or has anything but allowed whole numbers, then the SnakeOILSystem shall report an error naming `limits` and the line. |
| REQ-TRN-009 | tighten | The SnakeOILSystem shall take the part limit of a file from the option `--max-parts N` (N from 1 to 2147483647), else from `limits(max_parts=N)` in that file, else 10000. |
| REQ-TRN-010 | tighten | The SnakeOILSystem shall translate with the recursion limit of the option `--recursion-limit N` (N from 1000 to 2147483647), else of `limits(recursion=N)` in the named file, else of Python. |
| REQ-TRN-011 | tighten | If a translation reaches the recursion limit of Python, then the SnakeOILSystem shall name the file it is reading or writing, the limit and how to change it, and end with exit code 2. |
| REQ-TRN-012 | relax | If the parser of Python refuses a model as nested too deeply without a syntax error, then the SnakeOILSystem shall name the file and the parser, and end with exit code 2. |

REQ-TRN-013 keeps its text; its "allowed whole number" is that of REQ-TRN-009 and 010. The rationales are in `staging/a80/install.py`.

Messages for V-23 (only the second is new):
```
cannot read m.pyoil: it is nested too deeply for the recursion limit of Python (1000); change the limit with --recursion-limit N or limits(recursion=N)
cannot read parts.pyoil: it is nested too deeply for the recursion limit of Python (1000); change the limit with --recursion-limit N or limits(recursion=N) in m.pyoil
```

## Probed on `53a0b91`
| Case | Today |
|---|---|
| 400 names that each add 1, or a sum of 1000 terms, in an imported file | exit 2, names `m.pyoil` (V-23) |
| 200 nested parentheses; 201 | written; `m.pyoil:11:226: error: too many nested parentheses [syntax]`, exit 1 |
| 99 levels of indentation; 100 | written; `error: too many levels of indentation [syntax]`, exit 1 |
| written `False` beside a name clash of two definitions | the warning and the error |

The numbers 200 and 100 are those of Python 3.12. They are in the rationale, not in the text.

## Checks
No new check ID. TC-DGN-017, TC-DGN-030 and TC-TRN-020 to 022 get more cases, in one new protected file, `tests/acceptance/translate/test_translate_limits_a80.py` (14 cases). No existing test changes; TR-DEM-002 and 003 already apply to these IDs.

| Check | Added |
|---|---|
| TC-DGN-017 | a written `False` beside an error of the same requirement: the error alone; counter case: an error of another requirement keeps the warning |
| TC-DGN-030 | a setting twice; a value of 2147483648 |
| TC-TRN-020 | the deep constraint in an imported file, found while writing (400 names) and while loading (a sum of 1000 terms); counter case: in the named file, which imports another |
| TC-TRN-021 | counter case: 201 parentheses and 100 levels of indentation are syntax errors, exit 1 |
| TC-TRN-022 | the highest value of both options is accepted, one more is the usage |

Only the two cases of an imported file (V-23) are red; the other 12 describe what the code does already (TR-DEM-003: see "Tried").

## Tried
All on throwaway clones of `53a0b91`, with the amendment marked as signed there only.

- The install script runs; a second run changes nothing.
- Today's code: the two cases of V-23 fail, the other 12 pass.
- On `b63f62e` 10 of the 14 cases fail. The other 4 fail on a planted change: the two "above the highest value" cases without the upper bound, the two syntax error cases if every refusal of the parser is reported as nesting.
- With a trial fix for V-23 (not kept) the new cases and those of A-78 pass, and all 1697 tests outside the slow markers and `pilot` pass.
- `ruff format`, `ruff check` and `mypy --strict` accept the new file.
- On the installed clone the SysML parse by the pilot has 0 errors. The error counts of `trace_check.py`, `goal_check.py` and `test_doc_check.py` and the errors and warnings of `req_lint.py` (on the two changed requirement files) are as before.
- Not run: the pilot test stages.

## On applying
`bash specs/snakeoil/staging/a80/install.sh` from the root of the worktree. It writes the requirement texts, the test cases in `test-spec.md`, the new test file, the change lines in the binding map, the model mirror, the review log and a log entry. It commits nothing. The new checks of V-23 are red until the fix task.

## Not changed
- `decomposition.yaml`, `test-requirements.md`, `stages.yaml`, the examples.
- The overlay keeps its own message at the recursion limit.
- V-21, V-22 and V-26 are fixed in T-61 and T-62.
- The deviations table of report 5 and its signature: yours.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-25
