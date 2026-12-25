# Verification report 6: G-BEHAVIOR.DEMAND, review of T-61, T-62, A-80 and T-63

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Reviewed:** the commits after `4363c55` (report 5): `1e48ba3` (T-61), `53a0b91` (T-62), `5398510` and `6dc64f3` (A-80), `50b05bd` (T-63)
**Date:** 2026-12-25   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Before it:** `verification-report-g-behavior-demand-5.md` (V-21 to V-26). Reports 1 to 5 stay unchanged; what they closed was not checked again.

## Verdict
**Proposal: Not verified**, because of V-27 and V-31. V-27: a fix of this round broke `limits(recursion=N)` for the models that need it most. V-31: the overlay loses requirement functions without a message; this is older than these commits.

**Corrected on 2026-12-25, after the first commit of this report (`e147637`):** V-31 added. The first version showed the overlay's results for V-27 as "written" and did not notice that the requirement was missing in them.

- V-21 to V-26 are closed.
- All 15 stages pass in a clean checkout. They do not notice V-27.
- Protected material changed only through A-80, which maldun signed.
- New: V-31 (high), V-27 (medium), V-28 to V-30 (low).

Proposed by: Claude Opus 5.6, 2026-12-25

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-26

## New findings
| # | Finding | Requirement | From | Destination | Severity |
|---|---|---|---|---|---|
| V-27 | With an expression of about 985 terms or more, `limits(recursion=N)` in the file has no effect; the overlay refuses such a model altogether | REQ-TRN-010, REQ-SYN-064 | T-61, T-62 | Phase 3: failing tests first | Medium |
| V-28 | In three rare forms, `limits` is still taken for the wrong thing | REQ-DGN-030 | T-61 | Phase 3, or accept | Low |
| V-29 | Six rules of the new module have no test that notices when they are missing | REQ-DGN-030 | T-61 | Phase 3: unit tests | Low |
| V-30 | The texts of REQ-DGN-026 and REQ-RQR-061 ask for a warning that the code leaves out beside an error | REQ-DGN-026, REQ-RQR-061 | T-59, A-80 question 5 | Phase 2: maldun decides | Low |
| V-31 | The overlay leaves out a requirement written as a function: exit 0, no message | not settled: T-73 checks whether an approved text covers it | older than these commits | Phase 3: an error, before the merge; support later in G-OVERLAY | High |

### V-27: the limit in the file comes too late
```python
import snakeoil as so
from snakeoil import *
so.limits(recursion=50000)

class Clock(Part):
    limit: attribute[float]

@requirement(id="R1")
def r(c: Clock) -> bool:
    return c.limit > 1.0 + 1.0 + 1.0      # and so on, 1000 terms
```
| Case | `4363c55` | `1e48ba3` (T-61) | `53a0b91` (T-62) | `50b05bd` |
|---|---|---|---|---|
| translate the model above, 990 terms | written | exit 2 | exit 2 | exit 2 |
| overlay, 990 or 1200 terms, without `limits` | written, but without R1 (V-31) | written, but without R1 | exit 2 | exit 2 |
| overlay, 1200 terms, with `limits(recursion=50000)` | written, but without R1 (V-31) | written, but without R1 | exit 2 | exit 2 |

- **Cause:** the translator must find the call of `limits` before it can raise the recursion limit. Until T-61 that search (`ast.walk`) needed no recursion. The new walk in `limits_calls.py` calls itself for each level of an expression, so it runs into the limit of 1000 first. The overlay does the same walk since T-62.
- **What the author sees:** "change the limit with --recursion-limit N or limits(recursion=N)", although the file has that call. The option still works. The overlay has no such option, so there is no way around it there.
- **Border:** 980 terms pass and 985 fail. The code of an `@unsafe` function counts too (1500 terms, same result).
- **Why no test noticed:** the tests of `limits(recursion=N)` use 400 local names, which are deep only after they are replaced. The sum of 1000 terms in the test of A-80 stands in an imported file without `limits`.
- **Not affected:** a deep imported file, if the translated file has the call; it is then read with the higher limit.
- **Way to fix, a proposal:** a walk that keeps its own list of what is still to visit, as `reader/demand.py` does for the count of parts. Catching the error and carrying on is not enough: a call of `limits` could be missed.

### V-28: three rare forms
| Form | Python | Here |
|---|---|---|
| `[limits for limits in limits(max_parts=0)]` | the inner call is the library's | not seen; the warning that the statement is ignored |
| `def h(x=lambda limits: 1): return limits(max_parts=0)` | the library's | not seen; the warning that `h` has no mark |
| `def h[limits](x): return limits(3)` | the type parameter | refused as a wrong call |

No setting is lost without a message. Accepting them is reasonable.

### V-29: rules without a test
I put 20 small mistakes into the new code, one at a time, and ran the three test files for the limits. 13 were noticed. One of the other seven changes nothing: the special case for `nonlocal` is not needed. The six that remain:
- `global` in a function
- decorators, default values and annotations of a function are searched
- decorators and bases of a class are searched
- the value of an assignment counts before its target (`limits = limits(max_parts=0)`)
- names bound by `match` patterns
- an import of the same name from another module ends the meaning

The code is right in all six places. A test named "global" exists, but it passes without the rule.

### V-30: the open question of A-80
`warn_new_values` gives no warning beside an error of the same version. maldun decided that on 2026-12-25, but A-80 changed only the texts of REQ-DGN-017 and REQ-RQR-050 and asked about these two (question 5). Until they change, the code does less than the approved text asks for. Probed: `longets = 5.0` alone gives the warning; beside a wrong value in the same version there is only the error.

### V-31: the overlay loses requirement functions
```python
@requirement(id="R1")
def r(c: Clock) -> bool:
    return c.limit > 1.0
```
| Form | Overlay, `43ceee7` and `50b05bd` | Translator |
|---|---|---|
| function, with or without building code | exit 0, "wrote ...", the plain model has no R1 | R1 written |
| class with a lambda | kept ("is plain already") | R2 written |
| class with a method `constraint` and a value; a version of it | refused: "the rule cannot be read back" | written |

A-71 says that the overlay needs extending for requirement functions, but nothing tells the author. Found by the agent that drafted A-81, confirmed here. Wanted: an error that names the requirement and its line, and nothing written.

## V-21 to V-26
| # | State | Evidence of this session |
|---|---|---|
| V-21 another `limits` | closed, except for V-28 | the 11 unit cases; 23 more models of my own |
| V-22 a setting twice | closed | error at the line of the call, also for an unknown setting twice |
| V-23 which file is too deep | closed | imports over one and two levels, a deep file on either side, a deep imported file with its own `limits`: the right file each time |
| V-24 exit 1 for two limits of the parser | closed | text changed by A-80; two cases |
| V-25 the highest value | closed | text changed by A-80; five cases |
| V-26 the condition of an `if` | closed | unit case; it fails with the mistake described in report 5 |

## The commits against their tasks
| Check | Result |
|---|---|
| New tests fail before their fix | yes. T-61: 11 of 30 fail on the source of `4363c55`, exactly the cases of V-21. T-62: 6 of 8 fail on `1e48ba3`. A-80: 2 of 14 fail on `6dc64f3`, the two of V-23. The rest are counter cases, as the log says |
| Protected material | one new file, `tests/acceptance/translate/test_translate_limits_a80.py`, in `6dc64f3`. Running `staging/a80/install.sh` on `5398510` gives exactly the content of `6dc64f3`; a second run changes nothing |
| Approval | A-80: `Status: Approved`, decided by Mal'Dun Finsterschreck, 2026-12-25. T-61 to T-63: approved or ordered in the chat, as `plan.md` says; their "Approved by" lines are empty |
| Removed or loosened tests, `skip`, `xfail`, new `noqa` | none |
| Tool configuration, lock file, `stages.yaml`, `tools/`, `examples/` | unchanged |
| Changes outside the tasks | none |
| Examples | all 19 files: same text, messages and exit codes as with `4363c55` |
| Speed | a part with 10000 attributes takes 2.0 s instead of 0.8 s, because each statement is searched for in the whole class body. No limit is broken; worth a look with V-27 |

## Open points in the log
| Point | Judgement |
|---|---|
| T-61: `from other import *` does not end the meaning | Accept. It errs towards an error, not towards silence |
| T-61: a binding under a top-level `if` or `try` ends the meaning | Accept. A warning says that the call is ignored |
| T-62: `comment`, `doc` and `public_import` are matched by name in the overlay | Accept here; older, belongs to G-OVERLAY |
| T-63: the plan entry was not shown before the code | Accept. maldun ordered the fix, and A-80 describes it |

## Seen beside the review, older than these commits
The overlay cannot write a model that has `from snakeoil import *` and also uses `so.<name>` for something of the library: it ends with "PlainModelError: invalid syntax". From the code, it writes `from snakeoil import *, comment`. It is the same on `43ceee7`, before A-78. It concerns `so.limits` too, the form used in REQ-SYN-064. Nothing is lost. It belongs to G-OVERLAY.

## Stages
Clean detached checkout of `50b05bd`, new Python 3.12 environment from `requirements-dev.lock` with hashes, `third_party/` linked. One step after another. My probes ran beside some of the steps. **Local run, not CI**, so no evidence for `merge_gate.py`.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 744, accept 932, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

Specification checks, compared with `4363c55`: SysML parse by the pilot 0 errors; `trace_check.py`, `goal_check.py`, `binding_check.py`, `test_doc_check.py` and `decomp_check.py` give the same output as before, the older findings included; the mirror has no findings; `req_lint.py` on `requirements.md` has one hint less.

## Before the merge
| Point | State |
|---|---|
| V-27, V-31 | fix |
| V-28 to V-30 | accept below, or the way back |
| Verdict of report 5, and "Accepted by" for the two deviations in report 2 | wait for maldun |
| `goal.md` phase table, CI run | open |
| P-8, P-14 | open, do not block the merge |

### Accepted deviations
| Deviation | Reason proposed | Accepted by | Date |
|---|---|---|---|
| V-28, three rare forms | nothing is lost without a message | Mal'Dun Finsterschreck | 2026-12-26 |
| V-29, missing tests | the code is right | Mal'Dun Finsterschreck | 2026-12-26 |
| V-30, texts of two requirements | decided in the chat; only the texts are behind | Mal'Dun Finsterschreck | 2026-12-26 |

## Way back
1. V-27: one small fix task, failing tests first: a sum of 1000 terms with `limits(recursion=N)` in the same file, for the translator and for the overlay. V-28 and V-29 fit into it, since the same module is rewritten.
2. V-31: a small task of its own, failing test first.
3. V-30: an amendment of two texts, if maldun agrees.
4. All stages again, and a review of those commits only.

## Not checked
CI run; the deferred scans (report 2); the pilot on the probes; the handover, which still says that this review is next.
