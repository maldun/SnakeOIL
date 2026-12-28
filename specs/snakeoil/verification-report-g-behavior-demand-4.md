# Verification report 4: G-BEHAVIOR.DEMAND, review of T-57, A-77 and T-58

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Reviewed:** the commits after `1cf04f3`: `af11eef` (T-57), `58704a4` (auto-save files), `70137cb` (A-77), `36e6b2d` (T-58); `77f0d49` and `17dfe1b` change the handover only
**Date:** 2026-12-24   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Before it:** `verification-report-g-behavior-demand-3.md` (V-17). Reports 1 to 3 stay unchanged; what they closed was not checked again.

## Verdict
**Proposal: Verified with accepted deviations**, if maldun accepts V-18 to V-20 below. Without that it is Not verified, and they go to the way back at the end.

- V-17 is closed. No probe lost a requirement with exit 0 and no message.
- V-15 and V-16 work as A-77 describes, except in the cases of V-19 and V-20.
- All 15 stages pass in a clean checkout. Protected material changed only through A-77.
- V-18 is the one to think about: a constraint of about 25 short lines can keep the translator busy without a visible end. It is older than these commits.

Proposed by: Claude Opus 5.6, 2026-12-24

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-25

## New findings
| # | Finding | Requirement | From | Destination | Severity |
|---|---|---|---|---|---|
| V-18 | Local names that use the name before them more than once make the result grow exponentially; the translator seems to hang | NFR-3, REQ-SYN-049 | older than `1cf04f3`, but of this goal | Phase 2: maldun decides on a limit | Medium |
| V-19 | An unused local name gets no warning if an annotation or the decorator contains the same name | REQ-DGN-028, REQ-RQR-063 | T-58 | Phase 3 | Low |
| V-20 | The warning of an unused name also appears beside some errors of the same requirement | A-77, decision 4; T-58, item 1 | T-58 | Phase 3 | Low |

### V-18: the result doubles with every line
```python
@requirement(id="R1")
def chk(c: Clock) -> bool:
    a0 = c.limit
    a1 = a0 + a0
    a2 = a1 + a1
    ...
    return a22 > 1.0
```
Each name is replaced by its whole expression, as REQ-SYN-049 says, so every use is written out again.

| Lines of this form | Time | Size of the result |
|---|---|---|
| 14 | 0.1 s | 0.2 MB |
| 18 | 1.0 s | 2.9 MB |
| 20 | 3.6 s | 11.5 MB |
| 22 | stopped after 12 s | – |

With three uses per line (`a1 = a0 if a0 > 1.0 else a0 + 1.0`) 12 lines are enough for 5 s and 10.6 MB. It is not an endless loop like V-13, and a constraint like this is unusual, hence Medium. A possible repair: an error when the expression of a constraint gets larger than a fixed limit. No requirement states a limit, so it needs an amendment.

### V-19: names in annotations count as read
`BodyReader.locals` (`reader/demand.py`) collects every name in the function, also those in annotations and in the decorator. These are not reads of the local name. No warning, exit 0, for example with:

| Local name | Why it counts as read |
|---|---|
| `bool = c.limit > 9.0` | `-> bool` |
| `Clock = ...` | `c: Clock` |
| `requirement = ...` (requirement function) | `@requirement(...)` |
| `late: late = ...`, or `other: late = ...` below it | the annotation of a local name |

`always = ...` and `implies = ...` are missed too when the mark of that name is called. There the name is really read in Python, so this is no fault of the check. Nobody is likely to choose these names by chance.

### V-20: warning beside an error
A-77 says: only the error, if the requirement also has one. The code keeps to that only for errors that stop the reading. For these the author gets both, with exit 1:
- another decorator (`@final`), or a further argument of `@requirement`, on a class or a function
- a class keyword, or an unsupported statement in the class

The warning is true, and nothing is written, so it does no harm. REQ-RQR-061 (new value in a version) behaves the same way; A-77 names it as the model. The unit test covers only an error that stops the reading.

## V-15, V-16 and V-17
| # | State | Probes of this session |
|---|---|---|
| V-17 dropped requirement | closed | 23 definitions above (every kind of V-17, also a requirement function, type alias, unsafe function, nested part, class inside an `if`) x 22 forms below; imported names, 9 cases. 42 inputs that were lost without an error on `1cf04f3` are errors now |
| V-15 unused local name | closed, except V-19 and V-20 | 22 inputs: 14 as expected, 8 without a warning (six are V-19, two are `always` and `implies`) |
| V-16 type parameters | closed | `[T]`, `[*Ts]`, `[**P]`, `[T: Clock]`: one error each. A `constraint` method was an error before |

In all, 576 inputs went through both the old and the new code, and 20 more through the new code. No input went from an error to exit 0.

**Lost, but with a message.** A requirement function inside `if`, `try` or `with` gives the warning "not part of the model and is ignored" and exit 0; inside an unsafe function, "is not checked". A requirement class in an unsafe function is an error. This is older and nothing vanishes silently.

## The commits against their tasks
| Check | Result |
|---|---|
| New tests fail before their fix | yes, 44 cases. T-57: 34 unit cases fail on the source of `1cf04f3`. T-58: 5 unit and 5 acceptance cases fail on the source of `70137cb`, where the T-57 cases pass. The sixth unit case and the five counter cases of TC-DGN-028 pass before too, as they must |
| Protected material | changed in `70137cb` only: `decomposition.yaml` (one ID), `test-requirements.md` (TR-DEM-002, 003), two files in `tests/acceptance`. Replaying `staging/a77/install.sh` on the commit before gives the same content; the only differences are `plan.md` and `handover.md`, which the script does not write |
| Approval of A-77 | `Status: Approved`, decided by Mal'Dun Finsterschreck, 2026-12-24 |
| Removed or loosened tests, `skip`, `xfail` | none |
| Tool configuration, lock file, `tools/`, `examples/`, agent configuration | unchanged; `make_sbom.py --check`: up to date |
| Changes outside the tasks | none in `src/`. `58704a4` removes the committed auto-save file and ignores `#*#` |
| Examples | 18 of 19 translated: same text, messages and exit codes as with `1cf04f3`. The sensors example goes through the overlay and was not compared; its tests pass |

## Open points in the log
| Point | Judgement |
|---|---|
| T-57: the unfitting error at a part above `X(X)` stays | Accept. The right error now stands beside it, and the exit code is right. Removing it is worth a line in a later task, not a task of its own |
| T-57: in the pair `A(X)`, `X(A)` only `A` gets an error | Accept. After the repair of `A` the next run reports what is left |
| T-58: a name read only by an unused name gets no warning | Accept. It is decision 2 of A-77 |

**For maldun, no finding.** `if c.limit > 9.0: pass` gives exit 0 and no message, and the comparison is not in the result. In Python it demands nothing either. It is close to V-15 (`late` read only by such an `if` gets no warning), so a warning could be considered later.

## Stages
Clean detached checkout of `17dfe1b`, new Python 3.12 environment from `requirements-dev.lock` with hashes, `third_party/` linked. **Local run, not CI**, so no evidence for `merge_gate.py`.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 671, accept 868, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

Specification checks, compared with `1cf04f3`: SysML parse by the pilot 0 errors; mirror 0 errors; traceability and test documentation unchanged. New entries, all paperwork:
- `goal_check.py`: 12 more GL5 entries for the two new requirements, the kind it already reports about 2100 times.
- The groups "Demand mistakes" and "Demand problems" have 11 requirements each; the limit is 10.
- TR-DEM-002 and TR-DEM-003 count as changed since their review: the install script recorded the requirements and checks, not these two.

## Before the merge
| Point | State |
|---|---|
| V-18, V-19, V-20 | accept below, or the way back |
| Signatures in report 2: the two accepted deviations | wait for maldun |
| `goal.md` phase table, CI run | open |
| P-8, P-14 | open, do not block the merge |

### Accepted deviations
| Deviation | Reason proposed | Accepted by | Date |
|---|---|---|---|
| V-18, growth of the result | unusual input, nothing is lost; a limit needs an amendment | Mal'Dun Finsterschreck | 2026-12-26 |
| V-19, missed warning | only with names nobody is likely to choose | Mal'Dun Finsterschreck | 2026-12-26 |
| V-20, warning beside an error | the warning is true, nothing is written | Mal'Dun Finsterschreck | 2026-12-26 |

## Way back, if they are not accepted
1. V-19 and V-20: one small task, failing tests first. V-19: leave annotations and decorators out of the names that are read. V-20: no warning if the requirement has an error; decide whether REQ-RQR-050 (written `False`) and 061 follow.
2. V-18: an amendment with the limit and its message, then a fix task.
3. All stages again, and a review of those commits only.

## Not checked
CI run; the deferred scans (report 2); mutation testing; the pilot on the probes; the sensors example against the old code; models written with the overlay.
