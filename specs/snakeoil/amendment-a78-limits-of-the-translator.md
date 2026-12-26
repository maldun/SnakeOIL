# Amendment A-78: limits of the translator and their options (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand-4.md`, V-18. Until this amendment is signed, the approved texts stay in force and nothing below is applied.

Decided by maldun in the chat: V-18 is sent back, not accepted (2026-12-24). A clear message at Python's recursion limit, and a parameter to change the limit, because it depends on the machine; the settings also in the language, as `so.limits`, next to the flags (2026-12-25).

## Please decide
Signing accepts the proposals. To change one, write it here or say so before you sign.

| # | Question | Proposal |
|---|---|---|
| 1 | Which limits can be set? | Both: the size of a constraint (`--max-parts N`, `limits(max_parts=N)`) and the nesting (`--recursion-limit N`, `limits(recursion=N)`) |
| 2 | The size without an option | 10000 parts for each requirement; exactly 10000 is still allowed |
| 3 | What is a part? | A value, an attribute path or an operator of the written-out constraint, counted again for every use of a local name |
| 4 | Too large: error or warning? | An error at the line of the constraint, exit 1, nothing written. After a warning the translator would still hang |
| 5 | The lowest recursion limit | 1000, the default of Python; less only breaks models |
| 6 | Option and file say different things | The option wins, in both directions |
| 7 | `recursion` in an imported file | No effect, no message |

## Three limits, three causes
| Limit | Example | Today | Proposed |
|---|---|---|---|
| Size (V-18) | `a1 = a0 + a0`, `a2 = a1 + a1`, ... 23 names: about 8 million parts, only about 23 levels deep | seems to hang | error, names both ways to change the limit |
| Nesting, recursion limit of Python | `a1 = a0 + 1.0`, `a2 = a1 + 1.0`, ... 400 names: 801 parts, 400 levels deep | "the model is too large or too deeply nested", exit 2 | names the limit and both ways to change it, exit 2 |
| Nesting, parser of Python | a sum of 200000 terms | the same words, exit 2 | names the parser, and no option: none raises it |

The size does not depend on the recursion limit: 20 doubling names gave the same 5.8 MB in 1.7 s with a recursion limit of 100, 1000 and 20000. So it needs a limit of its own.

## The call in the file
```python
import snakeoil as so

so.limits(max_parts=20000, recursion=5000)
```
- **Where:** once in a file, at the top level, above the first definition; one or both settings, plain whole numbers. Anything else is an error.
- **Which one counts:** the option, else the file, else the default. The option can also lower what a file says.
- **Imported files:** `max_parts` counts only for the file it stands in. `recursion` counts only in the file that is translated, since Python has one limit for the whole run; in an imported file it has no effect and gives no message.
- **What it does:** it is read, never run. Nothing is written into the SysML.
- **Risk:** a model can raise its own limit and make the translator slow again. Accepted with "trusted sources only" (threat model); `--max-parts` can lower it for a run.

## Requirements
New group "Limits of the translator"; REQ-LIB-040 goes to "Demand vocabulary" of the library.

| ID | Proposed text |
|---|---|
| REQ-DGN-029, Constraint that is too large | If a written-out constraint has more parts than the part limit, then the SnakeOILSystem shall report an error naming the requirement, the limit, how to change it and the line of the constraint. |
| REQ-DGN-030, Wrong call of limits | If a call of `snakeoil.limits` stands in another place, stands twice or has anything but allowed whole numbers, then the SnakeOILSystem shall report an error naming `limits` and the line. |
| REQ-SYN-064, Limits in the file | The SnakeOILSystem shall accept one call of `snakeoil.limits` with `max_parts`, `recursion` or both in a file, above its first definition, and write nothing for it. |
| REQ-TRN-009, Part limit | The SnakeOILSystem shall take the part limit of a file from the option `--max-parts N` (N at least 1), else from `limits(max_parts=N)` in that file, else 10000. |
| REQ-TRN-010, Recursion limit | The SnakeOILSystem shall translate with the recursion limit of the option `--recursion-limit N` (N at least 1000), else of `limits(recursion=N)` in the named file, else of Python. |
| REQ-TRN-011, Recursion limit reached | If a translation reaches the recursion limit of Python, then the SnakeOILSystem shall name the file, the limit and how to change it, and end with exit code 2. |
| REQ-TRN-012, Limit of the parser | If the parser of Python cannot read a model because it is nested too deeply, then the SnakeOILSystem shall name the file and the parser, and end with exit code 2. |
| REQ-TRN-013, Bad limit | If an option for a limit is given twice or without an allowed whole number, then the SnakeOILSystem shall print the usage and end with exit code 2. |
| REQ-LIB-040, Limits in the library | The LanguageLib shall provide a function `limits` with the optional keyword arguments `max_parts` and `recursion`, both whole numbers. |
| REQ-RQR-064, Constraint that is too large (reader) | If a written-out constraint has more parts than the part limit, then the RequirementReader shall report an error naming the requirement, the limit, how to change it and the line of the constraint. |

REQ-RQR-064 is open, the others are fixed. A chain of `and` or of `or` is one operator; the condition of an `if` counts for each assert in it. The rationales are in `staging/a78/install.py`.

The limits decide only what is refused, never what is written. So a model gives the same text on every machine (NFR-2).

Messages, as tried:
```
size.pyoil:12:1: error: the constraint of 'chk' is too large: written out it has more than 10000 parts, and each use of a local name counts again; change the limit with --max-parts N or limits(max_parts=N) [chk]
cannot read nested.pyoil: it is nested too deeply for the recursion limit of Python (1000); change the limit with --recursion-limit N or limits(recursion=N)
cannot read parser.pyoil: it is nested too deeply for the parser of Python
wrong.pyoil:4:1: error: 'limits' takes max_parts=N (at least 1) and recursion=N (at least 1000), each a plain whole number [limits]
```

## Why 10000
Measured on 2026-12-25 on maldun's machine, with throwaway scripts. "Pilot" is one check of the result, three at a time; about 6 to 8 s of it are its start.

| Constraint | Parts | Translate | Pilot |
|---|---|---|---|
| largest in `examples/` (`snake_game.pyoil`) | 15 | – | – |
| largest found elsewhere (prototype round 07, `clock.pyoil`) | 20 | – | – |
| 1000 asserts | 3000 | 0.1 s | 15 s |
| 12 names, each used twice by the next | 4097 | 0.1 s | 19 s |
| 13 such names | 8193 | 0.1 s | 29 s |
| 14 such names | 16385 | 0.1 s | not run |
| 18 such names | 262145 | 0.4 s | not run |

10000 is a judgement, no technical border: 500 times the largest constraint found, and the pilot needs about half a minute near it. Searched: `examples/`, `specs/`, `input/`, the OMG ports.

**Refused although it does not double:** an `if` with 70 branches or more, in the simplest form (one comparison and one assert each). Each branch repeats all conditions before it: 69 branches have 9935 parts, 100 have 20599.

**A high recursion limit:** no input crashed Python here. 5000 names of the second kind with the limit 100000 took 0.2 s, 50000 with 1000000 took 5.4 s; 200000 with 10000000 was stopped after 40 s.

## Checks
Two new protected files with 50 cases: `tests/acceptance/translate/test_translate_limits_a78.py` and `tests/acceptance/vocabulary/test_limits_a78.py`. No existing test changes.

| Check | Verifies | Given | Then |
|---|---|---|---|
| TC-DGN-029 | REQ-DGN-029, REQ-RQR-064 | 14 doubling names in a method and in a requirement function; asserts with 10001 parts; a lambda with 12 nested chained comparisons; 60 doubling names; counter cases: 8193 and exactly 10000 parts | one error at the constraint naming the requirement, 10000 and both ways to change it, exit 1, nothing written; the 60 names end within 20 s; no message for the counter cases |
| TC-DGN-030 | REQ-DGN-030 | 12 wrong calls: a second one, below a definition, inside an `if` or a class, `max_parts=0`, `recursion=999`, `True`, `2e4`, `10 * 2000`, an unknown or no keyword, no argument | one error at the line of the call that says what is wrong, exit 1, nothing written |
| TC-SYN-064 | REQ-SYN-064 | each setting alone, both, and the imported name `limits` | no message, the same result as without the call |
| TC-TRN-019 | REQ-TRN-009 | 16385 parts with the limits 16385 and 16384: as option, in the file, both; and in an imported file | the option goes before the file; only the limit of the file with the constraint counts |
| TC-TRN-020 | REQ-TRN-010, REQ-TRN-011 | 400 names that each add 1: without a limit of its own, as option, in the file, both | exit 2 naming file, limit and both ways to change it; with 20000 written; the old recursion limit is back afterwards |
| TC-TRN-021 | REQ-TRN-012 | a sum of 200000 terms; a number with 200000 signs | exit 2 naming file and parser, no option |
| TC-TRN-022 | REQ-TRN-013 | 7 bad calls, for example `--max-parts many`, `--recursion-limit 999`; counter case: the lowest values | the usage with both options, exit 2; the counter case is written |
| TC-LIB-040 | REQ-LIB-040 | right calls; `max_part=20000`, `recursion="5000"`, `20000` | strict mypy accepts the first and reports the others |

Counted by hand: `assert c.limit > 0.0` has 3 parts, with `not` 4. 3332 x 3 + 4 = 10000 and 3331 x 3 + 2 x 4 = 10001. 14 doubling names have 2^14 + 1 = 16385.

Not covered by a test: that `recursion` in an imported file has no effect. The trial behaves that way.

Tried on throwaway clones of the branch: the install script runs, and a second run changes nothing; the pilot reads the changed model without an error. Without the rules 48 of the 50 cases fail; the two that pass are the counter cases of TC-DGN-029. With a trial of the rules all 1634 fast tests pass, and all files in `examples/` give the same text and messages. The pilot tests were not run on the clones.

## On applying
`bash specs/snakeoil/staging/a78/install.sh` from the root of the worktree. It writes the requirement texts, the test cases, TR-DEM-002 and 003, the two new test files, the binding map, the model links and mirror, step 6 of `decomposition.yaml`, the review log and a log entry. It commits nothing. The new checks are red until the fix task.

## Not changed
- The output of the writer: each name is still replaced by its expression. Writing local names as names into SysML would remove the cause, but it changes the approved REQ-SYN-049 and the result; that would be an amendment of its own.
- The overlay (`python -m snakeoil.overlay`) keeps its own message at the recursion limit and gets no option. Its plain model has to keep the line `so.limits(...)`; the overlay has no requirements here, so the fix task does it with a unit test (two lists in `overlay/constants.py`).
- An unused local name is not in the result and does not count for the size.
- The guards of state machines have no size limit. A nested chained comparison can double there too; they have no local names.
- The exception for REQ-RQR-050 decided with T-59 (no warning beside an error). Its text can follow in a later amendment.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-25
