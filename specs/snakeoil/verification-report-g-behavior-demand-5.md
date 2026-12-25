# Verification report 5: G-BEHAVIOR.DEMAND, review of T-59, A-78 and T-60

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Reviewed:** the commits after `43ceee7` (report 4): `ab1f4cd` (T-59), `037b394` (A-78), `e997664` (T-60); `c534126`, `6f8c053` and `e58ef1f` change only the handover and the signatures of reports 2 and 4
**Date:** 2026-12-25   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Before it:** `verification-report-g-behavior-demand-4.md` (V-18 to V-20). Reports 1 to 4 stay unchanged; what they closed was not checked again.

## Verdict
**Proposal: Verified with accepted deviations**, if maldun accepts V-21 to V-26 below. Without that it is Not verified, and they go to the way back at the end.

- V-18, V-19 and V-20 are closed.
- All 15 stages pass in a clean checkout, with `smoke` on its own.
- Protected material changed only through A-78, which maldun signed.
- The six new findings are all low. None loses a requirement or lets the translator hang.

Proposed by: Claude Opus 5.6, 2026-12-25

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-26

## New findings
| # | Finding | Requirement | From | Destination | Severity |
|---|---|---|---|---|---|
| V-21 | A call of something else that is named `limits` is refused as a wrong call of `snakeoil.limits` | REQ-DGN-030 | T-60 | Phase 3 | Low |
| V-22 | A setting written twice in one call is accepted; the last one counts, even if the first is not allowed | REQ-DGN-030 | T-60 | Phase 3 | Low |
| V-23 | If an imported file is nested too deeply, the message names the translated file | REQ-TRN-011 | A-78, T-60 | Phase 2: say which file; then Phase 3 | Low |
| V-24 | More than 200 nested parentheses or 100 levels of indentation end with exit 1, not with exit 2 as the text says | REQ-TRN-012 | A-78 | Phase 2: correct the text | Low |
| V-25 | The highest value of both limits, 2147483647, stands in no requirement | REQ-TRN-009, 010, 013, REQ-DGN-030 | T-60 | Phase 2: add it to the text | Low |
| V-26 | No test covers that the condition of an `if` counts for the size | REQ-DGN-029, REQ-RQR-064 | A-78, T-60 | Phase 3: a unit test | Low |

### V-21: another `limits`
The check goes by the name alone, in the whole file. Both models were translated before T-60 and are errors now ("'limits' must stand at the top level, above the first definition"):
```python
from snakeoil import *

@unsafe
def limits(x): ...
@unsafe
def helper(x):
    return limits(x)          # the author's own function
```
```python
import snakeoil as so

def helper(so):
    return so.limits(3)       # `so` is the parameter
```
Nothing is lost and the line is right, but the message misleads. The first form matters more: with a star import, the author need not know that the library has a `limits`.

### V-22: a setting twice
`so.limits(max_parts=0, max_parts=20000)` gives exit 0 and the limit 20000. Python itself refuses such a file ("keyword argument repeated"), but only when it runs it. `@requirement(id="R1", id="R2")` is accepted too; that is older.

### V-23: which file is too deep
`m.pyoil` imports `parts.pyoil`, and a constraint in `parts.pyoil` is nested 400 deep. The message is "cannot read m.pyoil: it is nested too deeply ...". The author looks in the wrong file. The advice is still right, because `limits(recursion=N)` counts only in `m.pyoil`. The message for Python's parser does name the imported file.

### V-24: two more limits of the parser
Python reports these as syntax errors with a line, so the author gets for example `m.pyoil:9:212: error: too many nested parentheses [syntax]` and exit 1. That is more helpful than what REQ-TRN-012 asks for, and it is as before. So the text should change, not the code.

### V-25: the highest value
REQ-TRN-009 and 010 allow every N from 1 or 1000 upwards; the code refuses more than 2147483647. For the recursion limit that is needed, since Python takes no more. The log names it openly ("chosen here, not in A-78"), and two unit cases hold it.

### V-26: the condition of an `if`
A-78 says that the condition of an `if` counts for each assert in it, and the code does that. If the code counts only the assert (`self.grow(demanded)` in `BodyReader.assertion`), all 143 cases in the three test files for these changes stay green, and this model hangs again as in V-18:
```python
a1 = a0 + a0        # and so on up to a59
if a59 > 1.0:
    assert c.limit > 0.0
```

## V-18, V-19 and V-20
| # | State | Probes of this session |
|---|---|---|
| V-18 growth of the result | closed | 60 doubling names end at once with the error, in every form tried: sums, `and`, `implies`, `always(...)`, conditional expressions, the condition of an `if`, a written `False`. Six of these models ran into the 8 s limit of the probe on `43ceee7`. Also 1500 names, both deep and large |
| V-19 names in annotations | closed | the forms of report 4, through the new unit cases; two more of my own |
| V-20 warning beside an error | closed | 12 kinds of error inside a requirement, each with an unused name and with a written `False`: the error alone |

**Limits as options and in the file.** About 45 inputs: every import form of `limits`, wrong places and values, imported files, 11 forms of the options, the overlay (6 models). They behave as A-78 says, except for V-21 and V-22. If `limits` is imported in a way the translator does not read (inside `if` or `try`, or from `snakeoil.vocabulary`), the call has no effect, but a warning says that the statement is ignored.

**High recursion limits.** Five deep models with the limit 2147483647, each in its own process with 4 GB of memory: none crashed; 30000 nested names took 3 s.

## The commits against their tasks
| Check | Result |
|---|---|
| New tests fail before their fix | yes. T-59: 23 of 24 cases fail on the source before it; the counter case passes, as it must. A-78: 48 of 50 fail on `037b394`; the two counter cases pass. T-60: all 11 unit cases fail on `037b394`, the 11th too, which the log had left open (the import of `parts` was replaced so that they could run) |
| Protected material | changed in `037b394` only: `decomposition.yaml` (eight IDs), `test-requirements.md` (TR-DEM-002, 003), two new files in `tests/acceptance`. Replaying `staging/a78/install.sh` on the commit before gives the same content; the only differences are `plan.md` and `handover.md`, which it does not write. A second run changes nothing |
| Approval | A-78: `Status: Approved`, decided by Mal'Dun Finsterschreck, 2026-12-25. T-59 and T-60: approved in the chat, as `plan.md` says |
| Removed or loosened tests, `skip`, `xfail` | none |
| Tool configuration, lock file, `stages.yaml`, `tools/`, `examples/` | unchanged |
| Changes outside the tasks | `overlay/build.py` puts the recursion limit back. It is not in the plan of T-60, but in the log, needed and tested |
| Examples | all 19 files: same text, messages and exit codes as with `43ceee7` |
| Do the tests notice mistakes? | 14 small mistakes put into the new code, 10 noticed. Of the other four, one is V-26, one is the lambda with exactly 10000 parts (no test; the code is right), and two change nothing that can be seen |

## Open points in the log
| Point | Judgement |
|---|---|
| T-59: the warning stays beside a name clash of two definitions | Accept. The writer finds the clash after the reader |
| T-59: "has no constraint" and "this string is ignored" beside an error | Accept. Not part of V-20 |
| T-59: the texts of REQ-DGN-017 and REQ-RQR-050 do not name the exception | Still open. A-78 left it out. It fits into the amendment for V-23 to V-25 |
| T-60: the pilot steps fail beside `smoke` | Accept for now. One after another all four pass here, as in the log. The cause stays unknown, so keep `smoke` on its own, in CI too |

## Stages
Clean detached checkout of `e997664`, new Python 3.12 environment from `requirements-dev.lock` with hashes, `third_party/` linked. One step after another, so `smoke` ran on its own. **Local run, not CI**, so no evidence for `merge_gate.py`.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 706, accept 918, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

Specification checks, compared with `43ceee7`: SysML parse by the pilot 0 errors; mirror 0 errors; traceability, decomposition and test documentation unchanged. New entries, all paperwork of kinds that were there before:
- `goal_check.py`: 60 more GL5 entries for the ten new requirements (2176 in all).
- `binding_check.py`: the new fixed requirements count as "not in the binding map" although A-78 wrote them there; the same holds for the older ones, for example REQ-DGN-028.

## Before the merge
| Point | State |
|---|---|
| V-21 to V-26 | accept below, or the way back |
| "Accepted by" for the two deviations in report 2 | wait for maldun |
| `goal.md` phase table, CI run | open |
| P-8, P-14 | open, do not block the merge. The user documentation (P-14) should name the two options and `limits` |

### Accepted deviations
| Deviation | Reason proposed | Accepted by | Date |
|---|---|---|---|
| V-21, another `limits` is refused | rare; an error, nothing is lost | Mal'Dun Finsterschreck | 2026-12-26 |
| V-22, a setting twice | rare; Python itself refuses the file | Mal'Dun Finsterschreck | 2026-12-26 |
| V-23, the named file in the message | the advice in it is right | Mal'Dun Finsterschreck | 2026-12-26 |
| V-24, exit 1 for two limits of the parser | the message is better than the one asked for | Mal'Dun Finsterschreck | 2026-12-26 |
| V-25, highest value not in the text | no model needs more | Mal'Dun Finsterschreck | 2026-12-26 |
| V-26, missing test | the code is right | Mal'Dun Finsterschreck | 2026-12-26 |

## Way back, if they are not accepted
1. V-21, V-22 and V-26: one small task, failing tests first (V-26: a test that fails with the mistake described above).
2. V-23, V-24, V-25 and the exception for REQ-RQR-050: one amendment of texts; V-23 also needs code.
3. All stages again, and a review of those commits only.

## Not checked
CI run; the deferred scans (report 2); the pilot on the probes; the guards of state machines, which have no size limit (A-78, "Not changed"); models written with the overlay beyond the six above.
