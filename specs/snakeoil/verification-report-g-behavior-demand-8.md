# Verification report 8: G-BEHAVIOR.DEMAND, review of T-75

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Reviewed:** only `5d1ff79` (T-75, the fix of V-36), compared with `662794e`. `10f6d0c` only adds report 7
**Date:** 2026-12-25   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; wrote neither the code nor its test)
**Before it:** `verification-report-g-behavior-demand-7.md`. This report is an addition to it; report 7 stays unchanged, and its open deviations still need maldun's decision.

## Verdict
**Proposal: Verified with accepted deviations**, if maldun accepts V-38 to V-40 below.

- V-36 is fixed: a chain of 400 versions takes 1.4 s instead of 20.6 s.
- All 15 stages pass in a clean checkout. This is a local run, not CI.
- Three new findings, all low. None of them affects a model that anybody is likely to write.

Proposed by: Claude Opus 5.6, 2026-12-25

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-26

## New findings
| # | Finding | Requirement | From | Destination | Severity |
|---|---|---|---|---|---|
| V-38 | "No change of behavior" is not fully true for an imported requirement class whose metaclass cannot be hashed | none | T-75 | Accept, or Phase 3 with the next change | Low |
| V-39 | No test notices when classes without a mark are no longer followed | REQ-DGN-041 | T-74; T-75 changed this line | Phase 3: one unit test | Low |
| V-40 | Three small points of report 7 and the log are missing in the list of G-OVERLAY | none | T-75 | Plan of G-OVERLAY: add them to `goal.md` | Low |

### V-38: a metaclass that cannot be hashed
`marked = set(run.requirements)` hashes every marked class, also those of imported files. Before, only classes of the named file were hashed. A metaclass that defines `__eq__` without `__hash__`, or whose `__hash__` fails, now ends the overlay with a traceback:

| The imported file has such a class | `662794e` | `5d1ff79` |
|---|---|---|
| imported at the top level | exit 1, "unsupported class keyword of 'Long': metaclass=M" | exit 2, traceback, nothing written |
| imported inside a helper | exit 0, written | exit 2, traceback, nothing written |

In the named file such a class ended with a traceback before, too. Nothing is lost silently.

### V-39: the rule without a test
I took out the line `pending += [...]`, and in a second copy limited it to classes of the named file. All 202 fast tests in the five test files that mention the overlay still pass. The rule matters: with `Long` marked and `Mid(Long)` unmarked in an imported file that a helper loads, and `Y(Mid)` without a decorator in the named file, today's code refuses `Y`. Both copies write the plain model without `Y`, with exit code 0. Such a model makes a good test. Following only the first class below each one is not noticed either.

### V-40: the list "Findings taken over"
V-32, V-33, V-34, V-35, the overlay part of V-37, the two forms of T-73 and the speed of T-74 are there and agree with report 7 and the log. The part of V-37 on `limits_calls.py` is in the handover. Missing:
- V-32, "beside it": a part is lost in forms a and c too. Report 7 sends this to G-OVERLAY.
- V-32 b happens only if no building code follows; forms b and c do give a warning, but about something else. The list says only "without a message".
- Log of T-73, "Found, not changed": some refusals of a built class name another thing than the requirement, or give the line of the building statement.

## What was checked
| Check | Result |
|---|---|
| Behavior, whole overlay | 105 models on both commits, comparing messages, exit code and plain model: a missing decorator at each place of a chain, below marked and unmarked versions, marks set later by a call, several versions, two bases, imported requirements, seven kinds of metaclass. 98 are the same. Six of the others have a metaclass that cannot be hashed: four are V-38, two only show another line in the traceback. The seventh is the next row |
| Which version is named | If one statement makes several versions without a decorator, the message can name another one of them than before (seen with marks set in reverse order). Still a correct refusal; no finding |
| Behavior, `_note_derived` alone | 20000 random class graphs, old against new: always the same set of noted classes; the order differs in 741 |
| New test | fails on the source of `662794e` (1 failed, 44 passed), passes now (45 passed) |
| Does it notice mistakes | yes for five of eight: fix taken out, `marked` empty, only marked ones followed, noted ones not followed, marked ones not noted. The other three: V-39 |
| Examples | all 19 files: same SysML text, messages, exit codes and plain models, translator and overlay |
| Changed files | the six that `plan.md` names; no protected material, no requirement, no model, no `noqa` or `skip`. So no SysML parse was needed |
| `goal_check.py`, `trace_check.py`, `test_doc_check.py` | same output as on `662794e`, the older findings included |

| Speed (one run each, beside the stage run) | `662794e` | `5d1ff79` |
|---|---|---|
| chain of 100 versions | 0.8 s | 0.5 s |
| chain of 200 | 3.1 s | 0.8 s |
| chain of 400 | 20.6 s | 1.4 s |
| 300 versions of one base | 1.0 s | 0.9 s |

## Stages
Clean detached checkout of `10f6d0c`, new Python 3.12 environment from `requirements-dev.lock` with hashes, `third_party/` linked. No step had to be repeated. **Local run, not CI**, so no evidence for `merge_gate.py`.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 789, accept 944, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

### Accepted deviations
| Deviation | Reason proposed | Accepted by | Date |
|---|---|---|---|
| V-38, metaclass that cannot be hashed | hardly anybody writes this; nothing is lost silently | Mal'Dun Finsterschreck | 2026-12-26 |
| V-39, missing test | the code is right where probed | Mal'Dun Finsterschreck | 2026-12-26 |
| V-40, three points missing in the list | they stand in report 7 and in the log | Mal'Dun Finsterschreck | 2026-12-26 |

## Not checked
- CI run; the SysML parse; the pilot on my probes
- everything that report 7 covers, apart from the move of its findings
- maldun's orders in the chat: I know them only from `plan.md`, the log and the handover
- models with more than 400 versions in a chain, or more than 300 of one base
