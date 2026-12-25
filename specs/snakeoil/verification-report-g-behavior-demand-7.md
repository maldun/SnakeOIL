# Verification report 7: G-BEHAVIOR.DEMAND, review of A-81, T-72, A-82, T-73 and T-74

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Reviewed:** the commits after `50b05bd` (report 6): `6f24048` (A-81), `510b2b5` (T-72), `331d533` (A-82), `68362e9` (T-73), `662794e` (T-74). `2b9a35a` and `707ecd9` only add an idea note; `e147637` and `b965533` are report 6 itself
**Date:** 2026-12-25   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Before it:** `verification-report-g-behavior-demand-6.md` (V-27 to V-31). Reports 1 to 6 stay unchanged; what they closed was not checked again.

## Verdict
**Proposal: Verified with accepted deviations**, if maldun accepts the deviations below. If V-32 or V-33 is not accepted, the verdict is **Not verified**, and the way back is one small task.

- V-27 to V-31 are fixed or answered.
- All 15 stages pass in a clean checkout, and the SysML parse has 0 errors. This is a local run, not CI.
- Protected material changed only through A-81 and A-82. Both carry maldun's signature.
- New: V-32 and V-33 (medium), V-34 to V-37 (low).
- V-32 and V-33: the overlay still loses requirements in rarer forms than V-31, with exit code 0. Both are older than these commits. V-32 is against the text of REQ-DGN-041, which is a "Must".
- Why not "Not verified": each task does what it promises, no lost requirement is new, and the forms of V-32 are unusual. V-33 is an easier mistake to make, but no approved text covers it.

Proposed by: Claude Opus 5.6, 2026-12-25

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-26

## New findings
| # | Finding | Requirement | From | Destination | Severity |
|---|---|---|---|---|---|
| V-32 | The overlay still loses a requirement class in three forms: exit 0, and no message names it | REQ-DGN-041 | older; left open by T-73 | Phase 3, or accept and G-OVERLAY | Medium |
| V-33 | A requirement class (not a version) without its decorator is left out: exit 0, no message | none; T-74 covers versions only | older | Phase 2: maldun decides whether REQ-DGN-041 covers it | Medium |
| V-34 | A rule that is too deep is refused without the name and line of the requirement | REQ-DGN-041 against A-81, decision 7 | A-82 | Phase 2: an exception in the text, or Phase 3 | Low |
| V-35 | A call of `limits` through `exec`, `eval` or a thread is lost without a message in the overlay | A-81, decisions 4 and 5 | older; not reached by T-72 | Accept, or Phase 3 | Low |
| V-36 | The overlay is slow with long chains of versions, because of one line that is not needed | none | T-74 | Phase 3 with the next change | Low |
| V-37 | Some rules of the new code have no test that notices when they are missing | REQ-DGN-030, REQ-DGN-041 | T-72, T-73 | Phase 3: unit tests | Low |

### V-32: three forms that are still lost
| Form | Overlay | Translator |
|---|---|---|
| a. `class Quiet(Requirement)` inside a class without a base class | exit 0, "wrote ...", no message at all | error: the outer class has no base class |
| b. a decorated class made in a helper that a copied statement runs, such as `satisfy(make(), by=Clock)`, with no building code after it | exit 0; only the warning that the `satisfy` statement is ignored | error: must be at the top level |
| c. a decorated class that a helper of an imported file makes with `type(...)`, also if it gets a name here (`Low = parts.make()`) | exit 0; only the warning that the helper has no mark | error: `parts` has no name `make` |

- **Cause, a:** T-73 notes a class inside a class only if it has the decorator. A class below `Requirement` (REQ-LIB-034) needs none.
- **Cause, b:** the search for classes without a name (`_nameless`) runs only after building code. With building code after the `satisfy`, the same model is refused.
- **Cause, c:** only classes whose module is the named file are looked at. This is near the two forms that maldun left to G-OVERLAY, but it is not in the log.
- a and b are inside the named file, so the text of REQ-DGN-041 covers them.
- **Beside it:** a part is lost in forms a and c too. No requirement covers that; G-OVERLAY.

### V-33: the forgotten decorator
```python
class Low:
    subject = Clock
    constraint = lambda c: c.limit > 0.0
```
The overlay writes the plain model without `Low`, with exit code 0 and no message, also when other requirements stand beside it. The translator says "'Low' has no base class". An author who builds with the overlay translates only the plain model, so nobody sees it. T-74 fixed the same mistake for a version ("a mistake that is easy to make"). If a version of `Low` follows, the model is refused.

### V-34: "too large or too deeply nested"
A lambda with a sum of 1000 terms, without `limits` in the file: exit code 2, nothing written, and the message names only the file. A-81 (decision 7) keeps this message on purpose. A-82 was signed after it and asks for the name and the line, without an exception. So the two texts do not agree. Nothing is lost. Either the text gets the exception, or the message gets the name: `_read` in `overlay/run.py` knows it.

### V-35: calls that the watch does not see
`exec("so.limits(max_parts=1)")`, the same with `eval` in a helper, and `Thread(target=so.limits, ...)`: written with exit code 0, no message. The watch counts a call only if the code directly above it is in the model's file. `map` and `functools.partial` are seen. The same models were written without a message on `50b05bd`.

### V-36: chains of versions
| Versions in a chain | `68362e9` | `662794e` | without the line |
|---|---|---|---|
| 100 | 0.4 s | 0.7 s | 0.4 s |
| 200 | 0.7 s | 3.2 s | not run |
| 400 | 1.1 s | 20.9 s | 1.3 s |

After every statement `_note_derived` follows all versions below every requirement again. Each decorated version is in the list anyway. Without the line `pending += below` the 50 tests of A-82, T-73 and T-74 still pass. 300 versions of one base are not slower.

### V-37: rules without a test
I put 40 small mistakes into copies of the new code, one at a time, and ran the tests of the limits and of A-82. 19 were noticed. 12 of the other 21 also ran against the other overlay tests and the integration tests; none was noticed. Six of the 21 change no result that I could find. Worth a test:
- a call of `limits` by an imported file is not counted (A-81 says so)
- a wrong `limits` leaves the overlay with its proper message, not a traceback
- a requirement function behind `functools.partial` or `functools.wraps`; the line of one that has another decorator
- the name of the requirement in "is no function written in a file" and "its source cannot be found"
- in `limits_calls.py`: `del limits`, `case [*limits]`, `case {**limits}`, a target in a comprehension, names inside a function or a lambda, `import snakeoil.lib...` beside `import snakeoil`, an import that does not stand at the top level

I probed the overlay rules and most of the `limits_calls.py` rules by hand: the code is right.

## V-27 to V-31
| # | State | Evidence of this session |
|---|---|---|
| V-27 the limit comes too late | fixed | translator with 990 and 3000 terms, `@unsafe` function with 1500, overlay with 980 to 3000: written with the limit in the file (8000 terms are still too deep for the overlay, with a message); `50b05bd` ends with exit 2 at 990. The speed is back: 10000 attributes take 0.6 s instead of 1.9 s |
| V-28 three rare forms | answered by A-81 | none gives an error of `limits`; each has a warning of its place |
| V-29 rules without a test | answered | four rules are gone; the other two have tests, which fail without the rule. New gaps: V-37 |
| V-30 two texts | fixed by A-81 | the texts of REQ-DGN-026 and REQ-RQR-061 have the exception; probed alone and beside an error |
| V-31 lost requirement functions | fixed | refused with name and line in all 14 forms of the unit test and 10 of my own (a callable object is named '?'). The method `constraint` and its version name the requirement too. What is still lost: V-32 |

## The commits against their tasks
| Check | Result |
|---|---|
| New tests fail before their fix | yes. A-81 and T-72: 14 of 25 fail on `707ecd9`. A-82: 4 of 6 fail on `331d533`. T-73: 22 of 25 fail on `331d533`. T-74: 14 of its 19 cases fail on `68362e9`. The rest are counter cases, as the log says. The case that T-72 added passes on `707ecd9`; the log says it guards a fault of the first design |
| Protected material | `6f24048`: one new test file, two cases removed from `test_translate_limits_a78.py`. `331d533`: one new test file, REQ-DGN-041 in `decomposition.yaml`, TC-DGN-041 in two rows of `test-requirements.md`. No other commit touches any |
| Install scripts | run on a clone of the state before each commit: every protected file and every requirement text is exactly that of the commit; only plan, log and handover differ. A second run says "already installed" |
| Approval | A-81 and A-82: `Status: Approved`, decided by Mal'Dun Finsterschreck, 2026-12-25. T-72 to T-74: ordered in the chat, as `plan.md` says; their "Approved by" lines are empty |
| Removed tests | only those that A-81 lists: 2 protected cases, 17 unit cases |
| `skip`, `xfail`, new `noqa` | none |
| Tool configuration, lock file, `stages.yaml`, `tools/`, `examples/` | unchanged |
| Changes outside the tasks | none; `overlay/emit.py` in T-73 is explained in the log |
| Examples | all 19 files: same SysML text, messages, exit codes and plain models as with `50b05bd`, translator and overlay |
| Models refused wrongly | none found. Stricter than the translator, as the log says: a version built by `type(...)`; also a requirement function in a model without building code (A-82) |

## Open points in the log
| Point | Judgement |
|---|---|
| T-72: a model frees the overlay's monitoring number | Accept. Confirmed: a traceback of the overlay, exit code 2, nothing written. The log fears that a model which frees the number and takes it again hides a call; I probed one such model, and the call was still refused. Only a model that means to do it gets there |
| A-81, decision 7, against REQ-DGN-041 | A real contradiction between two signed texts, but harmless: V-34 |
| T-73: a function that an imported file marks when it is called; `requirement(...)` here on something of an imported file | Confirmed: exit 0, only the warning that the helper has no mark. Leaving them to G-OVERLAY is reasonable. REQ-DGN-041 has no exception for them, so they stand in the table of deviations. I know maldun's decision only from the handover |
| T-74: slow with many requirement classes | Accept here; older than A-81, confirmed: 100 classes take 5.6 s on `4363c55`, 6.1 s on `50b05bd` and 5.5 s now; 200 take 22 s on `50b05bd` and now. The syntax tree is walked again for each rule. The translator needs 0.1 s. G-OVERLAY should fix it: 200 requirements are not many |
| T-74: slow with chains of versions | New with T-74, and easy to avoid: V-36 |
| T-74: a version in code that never runs has no message | Accept. A-82 says that such code is no requirement of the model |

## Stages
Clean detached checkout of `662794e`, new Python 3.12 environment from `requirements-dev.lock` with hashes, `third_party/` linked. My probes ran beside many of the steps, and a pilot run of another session was active at the start. No step had to be repeated. **Local run, not CI**, so no evidence for `merge_gate.py`.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 788, accept 944, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

Specification checks, compared with `50b05bd`: SysML parse by the pilot 0 errors, 0 warnings; the mirror has no findings; `trace_check.py`, `test_doc_check.py` and `decomp_check.py` as before, the older findings included. New are what A-82 announces: six GL5 errors of `goal_check.py`, one warning of `binding_check.py` and one hint of `req_lint.py`, all for REQ-DGN-041.

## Before the merge
| Point | State |
|---|---|
| V-32 to V-37 | accept below, or the way back |
| Verdicts of reports 5 and 6, "Accepted by" in reports 2 and 6 | wait for maldun |
| "Approved by" of T-72 to T-74 in `plan.md` | wait for maldun |
| `goal.md` phase table, CI run | open |

### Accepted deviations
| Deviation | Reason proposed | Accepted by | Date |
|---|---|---|---|
| V-32, three forms of a lost class | unusual forms, older; G-OVERLAY | Mal'Dun Finsterschreck | 2026-12-26 |
| V-33, requirement class without its decorator | no approved text covers it, older; G-OVERLAY | Mal'Dun Finsterschreck | 2026-12-26 |
| The two forms of T-73 with an imported file | left to G-OVERLAY in the chat, says the handover | Mal'Dun Finsterschreck | 2026-12-26 |
| V-34, message of a rule that is too deep | nothing is lost; A-81 decided it | Mal'Dun Finsterschreck | 2026-12-26 |
| V-35, `limits` through `exec` or a thread | hardly anybody writes this | Mal'Dun Finsterschreck | 2026-12-26 |
| V-36, slow chains of versions | hundreds of versions in one chain are rare | Mal'Dun Finsterschreck | 2026-12-26 |
| V-37, missing tests | the code is right where probed | Mal'Dun Finsterschreck | 2026-12-26 |

## Way back
If maldun does not accept V-32 or V-33: one small task in `overlay/run.py`, failing tests first.
1. V-32 a: note a class below `Requirement` like a decorated one. V-32 b: search for classes without a name after every statement, or once at the end of the run (the search looks at all objects, so watch the time).
2. V-33: refuse, or at least warn of, a class that is not copied and has `subject` or `constraint`. This needs a word from maldun on REQ-DGN-041.
3. V-34, V-36 and V-37 fit into the same task.
4. All stages again, and a review of that commit only.

## Not checked
- CI run; the deferred scans (report 2); the pilot on my probes
- `--strict`, `--pdb` and `breakpoint()` beyond the existing tests
- the overlay with 1000 requirement classes; its behaviour on a machine without `bwrap`
- who typed the signatures: I see the text in the two files and the commits, not the act
- the idea note of `2b9a35a` and `707ecd9`
