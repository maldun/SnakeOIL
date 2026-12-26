# Amendment A-81: only a top-level call sets limits, and no warning beside an error in a version (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand-6.md`, V-27, V-28, V-30. V-31 (the overlay loses requirement functions) is not part of it: T-73. Until this amendment is signed, the approved texts stay in force and nothing below is applied.

The number: A-79 and the tasks T-64 to T-71 are used on `goal/connect.value`, so this is A-81 and its fix task is T-72 (checked over all refs, 2026-12-25).

Decided by maldun in the chat (2026-12-25): all proposals of the first draft, with three changes. The overlay warns only of a left-out call of `limits` that never ran, not of every left-out statement (5). A rule that is too deep in the overlay keeps its message and exit code 2 (7). T-72 tests a monitoring tool number that is already taken, also with `--pdb` (3).

## Please decide
Signing accepts the proposals. To change one, write it here or say so before you sign. 1, 2, 4, 6, 8 and 9 are as agreed in the chat; 3, 5 and 7 carry your changes, with the details that came out of trying them.

| # | Question | Proposal |
|---|---|---|
| 1 | What is a setting? | A statement at the top level of the file that is nothing but a call of `snakeoil.limits` ("top-level call"). `x = so.limits(...)` and `so.limits(...) or 1` are none; a warning says that the statement is ignored |
| 2 | A top-level call below the first definition | Stays an error |
| 3 | How does the overlay notice a call in building code, and what if the tool number is taken? | It watches the function `snakeoil.limits` itself with `sys.monitoring`. It takes the first free tool number of 4, 3, 5, 2, 1, 0. None free: it refuses and writes nothing. A model that itself asks for the number held fails at its line, as for any error of its code (see "Tool numbers") |
| 4 | What does the overlay refuse? | A call of the named file that ran in building code, or in a rule where it was computed away. The message stays `'limits' inside building code would be lost: write it at the top level` |
| 5 | Overlay: a call that never ran and is not copied | The warning `m.pyoil:10: warning: this call of 'limits' never ran and is not in the plain model`, at the line of the call. No other left-out code is named |
| 6 | V-27 in the overlay | Before the run it takes the recursion limit of the file's top-level call, read as the translator reads it. A wrong call is left to the check of the plain model |
| 7 | A rule that is too deep in the overlay, without a limit | Keeps today's message "the model is too large or too deeply nested" and exit code 2. Only the reading of a rule counts: an endless recursion of the model's own code stays a `RuleError`, as today |
| 8 | `limits_calls.py` | Stays as a small module (names at the top level only), see "The code" |
| 9 | REQ-SYN-064 | Say "top-level call". REQ-TRN-010 keeps its text: V-27 is a fault of the code |

## Requirements
| ID | Change | Proposed text |
|---|---|---|
| REQ-SYN-064 | reword | The SnakeOILSystem shall accept one top-level call of `snakeoil.limits` with `max_parts`, `recursion` or both in a file, above its first definition, and write nothing for it. |
| REQ-DGN-030 | relax | If a top-level call of `snakeoil.limits` is a second one, follows a definition, repeats a setting or has anything but allowed whole numbers, then the SnakeOILSystem shall report an error naming `limits` and the line. |
| REQ-DGN-026 | relax | If an error-free version gives a value that no requirement it derives from has, then the SnakeOILSystem shall warn that no constraint uses the value, naming the value and its line. |
| REQ-RQR-061 | relax (open) | If an error-free version gives a value that no requirement it derives from has, then the RequirementReader shall report a warning that no constraint uses the value, naming the value and its line. |

The rationales are in `staging/a81/install.py`.

The name of the function stays `limits`. An author's own top-level `limits` is still not refused (V-21).

## A call elsewhere: what the author sees
No such call may be ignored without a message. Probed with a trial of the simpler rule (not kept). "Today" is `e147637`: every place below gives the error of `limits` in the translator.

| Place of the call | Translator with the new rule | Overlay with the trial |
|---|---|---|
| top-level `if` (also `if False`, `TYPE_CHECKING`, `__main__`), `for`, `while`, `try`, `with`, `match` | warning: the statement is ignored | refused if it runs; else the warning of decision 5 |
| in an assignment, an argument, a tuple, `or`, `assert`, a comprehension at the top level | warning: the statement is ignored | refused; but `x = ...` is kept and only warned of |
| argument of `connect`, `satisfy`, `ref`, `flow` | warning: the statement is ignored | not probed |
| lambda at the top level | warning: the statement is ignored | warning of decision 5 |
| function without mark: body; default, annotation, decorator | warning: it has no mark and is left out | body: warning of decision 5, or refused if it ran; default, annotation: refused; decorator: Python's `TypeError` |
| `@unsafe` function | warning: unsafe code remains | warning of decision 5 |
| requirement function, constraint method: statement, expression, local name | error: unsupported statement or call in a constraint | function: written without the requirement (V-31), with the warning of decision 5; method: the overlay's own `RuleError` |
| requirement lambda | error: unsupported call in a constraint | today and with the trial without decision 4: written, the call computed away, no message. With it: refused |
| requirement class body, value, decorator argument, default | error of its own (unsupported statement; not a constant; no id; default) | class body: refused by the check of the plain model; the others not probed |
| part class: body, value, annotation, keyword, decorator, method; part usage | error of its own | body and method: refused by the check of the plain model; the others not probed |
| plain class | error: no base class | refused |
| base class | error: unsupported base class | Python's `TypeError` |
| `Enum`, action, state machine and port definition bodies | error of its own (for a state machine without subject, only that) | not probed |
| `comment`, `doc`, `public_import` argument | error: they take a text, or names | not probed |
| argument of `limits` itself | error of the outer call | not probed |
| any of these in an imported file | the same, naming that file | the same (top-level `if` and assignment probed) |

With decision 5 every place of the table that was probed in the overlay has a message.

## Overlay
- Today it searches the tree (`library_calls`) and refuses every call in building code, run or not.
- Replacing `snakeoil.limits` by a noting function during the run was tried and rejected: the names that `from snakeoil import *` bound keep the replacement, and the writer then says "the name 'limits' means something else here too".
- Watching the code of the function with `sys.monitoring` refuses the call in a loop, in a helper function and through a kept reference (the last one is lost without a message today), also with `--strict`, `--pdb` and `breakpoint()`. A call of an imported file is not counted: only the named file is rewritten.
- A call that a rule computes away is noticed because the rule is computed during the run; the overlay refuses when the statement's rule changed.

### The warning of a call that never ran (decision 5)
A statement that the plain model does not copy (building code, or a rule that was computed) is searched, without recursion (`ast.walk`), for a call written `limits(...)`, `so.limits(...)` or with another name that an import of the file gives the library's function. Scopes are not resolved, because it is only a warning. A call that ran was refused before.

| | Cases |
|---|---|
| Warned (probed) | a helper never called, a branch of the building loop that never runs, `False and so.limits(...)` in a rule, a lambda at the top level |
| False alarm | an author's own function or parameter called `limits` or `so` while the file also imports the library's name (probed: a parameter `so`) |
| No warning, rightly (probed) | left-out code without such a call; a method `o.limits(...)` |
| Miss | a call through a kept reference or `getattr` that never runs (probed: the reference); the function passed on by a module of the author; `so.vocabulary.limits`; `snakeoil.limits` after only `import snakeoil.lib...` (the last three from the code, not probed) |

### Tool numbers (decision 3)
Python has six numbers for `sys.monitoring`; 0, 1, 2 and 5 are meant for debuggers, coverage, profilers and optimizers.

| Case | Wanted | Probed with the trial |
|---|---|---|
| the preferred number is taken before the run | another free one; the call is still refused | in this process (a test); the child of the overlay is new, so nothing should hold a number there |
| no number is free | refused: "no monitoring tool of Python is free: calls of 'limits' cannot be watched"; nothing written, exit code 1 | in this process |
| the model asks for the number held | the model's error at its line, "tool 4 is already in use", exit code 1; with `--pdb` the debugger opens there | yes, with and without `--pdb`. Today such a model is written |
| `--pdb` and a refused call | as today: "no model code was running at this error" | yes |
| `--pdb` and `breakpoint()` in building code | the debugger works, the call after it is still refused | yes |

The third row is a new limit: a model cannot use the number that the overlay holds.

## V-27 and deep rules
| Case, sum in a requirement function | `e147637` | with the trial |
|---|---|---|
| translate, 990 to 1200 terms, with `limits(recursion=50000)` | exit 2 | written |
| overlay, the same, with and without building code | exit 2 | written, without the requirement (V-31) |
| the same as a lambda in a requirement class, 1000 and 3000 terms, translator and overlay | exit 2 | written |
| `@unsafe` function, 1500 terms, with the limit | exit 2 | written |

Without a limit in the file, in the overlay:

| Case | `e147637` | with the trial |
|---|---|---|
| lambda, sum of 1000 terms | exit 2, too large or too deeply nested | the same |
| method `constraint`, sum of 1000 terms | exit 2, the same message | exit 1, `RuleError` "needs exactly one parameter", as a short method today |
| requirement function (990 to 1200 terms) or `@unsafe` function (1500 terms) | exit 2, the same message | written without the function, like a short one (V-31). T-73 turns this into an error for a requirement |

So the message of decision 7 stays where a rule is read. A method or a function is not read by recursion any more, because only the search for `limits` did that.

The example of the report uses `from snakeoil import *` together with `so.limits`. With building code the overlay then ends with "PlainModelError: invalid syntax", the older fault that report 6 lists for G-OVERLAY. The tests avoid it.

## V-28 and V-29
- V-28: none of the three forms is an error of `limits` with the new rule. The type parameter form gives the warning that `h` has no mark.
- V-29: four of the six rules go away with their code (`global`; decorators, defaults and annotations of functions; decorators and bases of classes; value before target). Two stay (names of `match`; an import from another module) and get unit tests.

## The code
- `limits_calls.py`: `library_calls` and the walk through scopes (`_Walk`, `_declared`, `_in_order`) go. It keeps the meanings of the imported names, one pass over the top-level statements (`settings_calls`) and the cautious search of decision 5. In the trial 103 non-empty lines.
- `file_limits.py`: unchanged but for the new name.
- `overlay/run.py`: no import of `limits_calls`; the watch of decision 3, the refusal of decision 4, the limit of decision 6, the deep rule of decision 7. `overlay/plain.py`: the warning of decision 5. `overlay/constants.py`: the tool numbers.
- The trial code was not finished to the code standard: `settings_calls` has complexity 9 (limit 8).

## Tests
### New, protected: `tests/acceptance/translate/test_translate_limits_a81.py` (8 cases)
| Case | `e147637` |
|---|---|
| TC-DGN-030: a call in an `if`, in an assignment, in a function, in a part, in a rule: one message of the place, none of `limits`, and no limit of 1 part | red (5) |
| TC-TRN-020: a sum of 1000 terms with `limits(recursion=20000)` in the same file (V-27, translator) | red |
| TC-DGN-026: a new value beside a wrong value in the same version: the error alone (V-30) | green: the code does it since T-59 |
| TC-DGN-026: counter case, an error of another requirement keeps the warning | green |

### New unit tests, drafts in `staging/a81/drafts/test_limits_a81.py` (16 cases, for T-72)
| Case | `e147637` |
|---|---|
| overlay: a sum of 1000 terms with the limit in the file and building code (V-27) | red |
| overlay: a call that a rule computes away is refused | red |
| overlay: the warning of a call that never ran (helper, branch of the loop, short circuit) | red (3) |
| overlay: a model that takes all tool numbers, plain and with `--pdb` | red (2) |
| no tool number free | red |
| overlay: other left-out code gives no warning | green |
| overlay: a too deep rule keeps its message and exit code 2 | green |
| the preferred tool number is taken: the call is still refused | green |
| what ends the meaning of the name: another module, under an `if`, a loop, a match, a handler | green (5); they hold V-29 |

On `e147637` 8 of them are red and 8 green; with the 8 protected cases 14 of 24 are red. With the trial all 24 are green.

### Existing tests that change
| Test | Cases | What happens |
|---|---|---|
| protected, `test_translate_limits_a78.py`, `test_tc_dgn_030_a_wrong_call_of_limits` | "inside an if", "inside a class" | fail with the new rule; the install script removes them, the new file has them as counter cases |
| unit, `test_limits.py`, `test_every_wrong_call_of_the_library_stays_an_error` | "in a function", "module in a function", "in a lambda", "in a class body", "method beside a class name", "global", "imported again, in a function" | fail; T-72 removes them |
| unit, `test_another_limits_is_no_wrong_call` | all but "own beside the import" (10) | stay green and check nothing any more: the call stands inside a function or class. T-72 removes them |

With the trial, of the 1721 tests outside the slow markers and `pilot` (the 24 new ones included) only the 9 cases of the first two rows fail. The pilot tests were not run.

## Seen beside, not part of this amendment
- V-31: the overlay writes a model without its requirement functions, with exit code 0 and no message, also without any `limits`. T-73, before the merge.
- `from snakeoil import *` with `so.<name>` in the overlay: report 6.

## Tried
All on throwaway clones of `e147637`.

- The install script refuses the unsigned amendment. On a clone where it is marked as signed it runs, and a second run says "already installed" and changes nothing.
- On the installed clone: the 6 red cases fail and the other 1697 tests outside the slow markers and `pilot` pass; `ruff format`, `ruff check` and `mypy --strict` accept the tests; the output of `trace_check.py`, `goal_check.py`, `test_doc_check.py` and `binding_check.py` and the counts of `req_lint.py` on the two changed requirement files are as before.
- Not run: the pilot test stages and the SysML parse by the pilot (`sysml_check.py`).
- The trial code gives the same text, messages and exit codes for all 19 files of `examples/` with the translator. The overlay was not run on them.

## On applying
`bash specs/snakeoil/staging/a81/install.sh` from the root of the worktree. It writes the requirement texts, the test cases in `test-spec.md`, the new test file, the removal of the two cases, the change lines in the binding map, the model mirror, the review log and a log entry. It commits nothing. The six red cases stay red until T-72.

## Not changed
- `decomposition.yaml`, `test-requirements.md`, `stages.yaml`, the examples.
- The deviations table of report 6 and its signature: yours.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-25
