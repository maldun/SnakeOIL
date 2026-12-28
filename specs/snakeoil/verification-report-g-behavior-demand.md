# Verification report: G-BEHAVIOR.DEMAND

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Branch:** `goal/behavior.demand` @ `7e6107c`   **Plan baseline:** `plan-baseline-behavior.demand` (`cfe53a2`)
**Date:** 2026-12-24   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Evidence:** `verification-evidence-g-behavior-demand.md` (mechanical part, Claude Sonnet 5.6). This report judges it and adds the probes named below. The full run was not repeated.

## Verdict
**Proposal: Not verified.** All 15 stages pass and every planned test is green, but the code misses approved requirements in cases the tests do not cover. In two of them a requirement disappears from the result with exit code 0 and no message (V-1, V-2). That is what NFR-3 forbids and what this goal set out to end.

The way back is short: one amendment batch (V-7 to V-11) and one fix task (V-1 to V-6 and the amended cases), each fix with a failing test first. The rest of the goal holds: the demand forms, the written SysML, the writer cleanup and the protected material.

Proposed by: Claude Opus 5.6, 2026-12-24.   Approved by: Mal'Dun Finsterschreck, 2026-12-24

## Findings
Each was reproduced on HEAD with `translate`. "Before" is the source of `b63f62e`, before the goal.

### Implementation defects (Phase 3)
| # | Finding | Requirement | Severity |
|---|---|---|---|
| V-1 | `@x.requirement(id="R1")` on a top-level function: exit 0, nothing written for it, no message. The structure reader takes any decorator ending in `requirement` as the mark and leaves the function to the requirement reader, which does not know the form. Before: an error, if the function takes a part (P-11, first half) | REQ-SRD-127, REQ-SRD-129, REQ-DGN-020, NFR-3 | High |
| V-2 | A version written above its base (`class Short(Long)` before `class Long`): exit 0, only `Long` is written, no message. The reader assumes that the base has reported a problem. Before: an error. Python itself would refuse the file when it runs. **Not in the evidence** | REQ-SYN-046, REQ-RQR-039, NFR-3 | High |
| V-3 | `constraint = lambda c: ... if c.ringing else False` gives no warning; the same text in a constraint function does. The lambda path never fills `false_lines`. **Not in the evidence** | REQ-DGN-017, REQ-RQR-050, REQ-SYN-004 (a lambda equals a function) | Medium |
| V-4 | A loop, or a `return`, inside an `if` is reported as a missing `return True` when that is missing too. T-53 repaired this for the top level of the function only. An error is reported and nothing is written, so nothing is lost (P-16, second half) | REQ-DGN-009, REQ-RQR-046 | Low |
| V-5 | `@snakeoil.unsafe` is reported as "has no mark". **Not in the evidence** | REQ-SRD-128 (its rationale names this form) | Low |
| V-6 | `_single_return` in `reader/requirements.py` has no caller (P-12) | code standard | Low |

### Gaps in the specification (Phase 2 amendment, then the fix)
In all of these something the author wrote is dropped or is ambiguous, with exit 0 and no message. No low-level requirement covers the case, except the names in V-9; FR-13 and NFR-3 do.

| # | Finding | Proposed rule | Severity |
|---|---|---|---|
| V-7 | A version with a further base (`class Short(Long, Other)`, also `Long, Part` or an undefined name): only the first requirement base is read. Before: an error. **Not in the evidence** | error naming the class and the further base | High |
| V-8 | A version with a `subject = Lamp` of its own over a base on `Clock`: the line is ignored. **Not in the evidence** | error naming the class; REQ-DGN-011 read strictly may already ask for it | Medium |
| V-9 | A value given twice in one class writes two attributes of one name; the pilot accepts this only with warnings (P-10). Two requirements of one name are written twice as well, also a requirement function and a part of the same name; for two classes that was so before the goal. **Corrected 2026-12-24:** the names half is no gap but an implementation defect (Phase 3), because the approved REQ-SWR-015 already asks for an error for two definitions of one name | value: error naming the second one and its line; names: as REQ-SWR-015 says, no amendment | Medium |
| V-10 | On a requirement function an extra argument (`foo=1`), a second decorator or `@unsafe` beside the mark is ignored. Classes get errors (REQ-RQR-031, 034). Before: an error, because the function took a part (P-11, second half) | extend REQ-RQR-031 and 034 to functions | Medium |
| V-11 | A misspelt value in a version (`longets = 5.0` over `longest`) becomes a new attribute and the old limit stays in force. A version cannot have a constraint of its own, so no condition can ever use a value that is new in a version. **Not in the evidence** | maldun decides: a warning that no constraint uses the value (proposal), or an error. An error would change the protected TC-RQT-008, which writes such a value (`pause`) | Medium |

## Judgement of the open points
| Point | Judgement |
|---|---|
| P-1 `decomposition.yaml` | Accept. One line, named in the approved plan (T-52), no check weakened. It lacks the `A-nn` that the rule asks for, so maldun's signature is needed under "Accepted deviations" |
| P-2 stale status fields | Bookkeeping. The approvals are in `review-log.md` (checked for REQ-SRD-128 to 130, REQ-RDR-018, REQ-WRT-015, REQ-RQW-016 and 024, and A-72, A-73). Set the fields before the merge |
| P-3 fingerprints | No new review needed. The texts are the signed ones: four were compared in the evidence, REQ-RQR-054 here against A-69. Record the fingerprints again |
| P-4 `refactor:` with tests | Accept. The commit adds one unit test file and changes none. The file passes on the source before the commit (run here). The missing `Kind:` line is a formality |
| P-5 TR-DEM-003 | Met as written. It is weak, as failing on code without the forms shows little; V-3 is a gap it could not show. New tests for V-1 to V-11 must fail on HEAD |
| P-6 stage 3 or 4 | Accept. A-63 moved all pilot steps to stage 4 before this TR was written. Stage 4 is required for the merge and a skipped test fails the step. Correct the text of TR-DEM-004 with the amendment batch |
| P-7 new warning on the sensors example | Accept. maldun accepted it in the validation of prototype run 07 (F-3); the written text is identical |
| P-8 no validation criterion | Plan defect: `goal.md` says it is set in Plan. Does not stop a fix; needed before Validate. V-11 and the wording of the messages are good candidates |
| P-9 decomposition and mirror | Plan defect, not code. 20 of the goal's requirements have no child and no `Whole-node:` line, and `specification.sysml` is stale. Repair before the merge |
| P-10 | V-9 |
| P-11 | V-1 (defect) and V-10 (gap) |
| P-12 | V-6 |
| P-13 no secrets scan | Not verified. Must run before the merge or a push; gitleaks is not installed here |
| P-14 documentation | Open. No user document describes the demand forms or `unsafe`; the deployment record is still that of G-MVP although the plan asks for a refresh. Before Deploy |
| P-15 constant expression | Accept the behavior: the author gets an error, and TC-DGN-022 fixes `2 ** 10` as refused. Name the operators in REQ-SYN-063 (`+ - * /`, comparisons, `and or not`, leading minus). Whether `+5` should be allowed is maldun's choice |
| P-16 one problem per requirement | Accept for values: an error is reported, nothing is written, the next one shows after the fix. State it in the specification. For statements see V-4 |

## Automated checks (local run, no CI: not merge evidence)
| Check | Result |
|---|---|
| Stages | 15 of 15 pass (evidence, section 1) |
| Tests | unit 608 + 2, acceptance 839 + 59, integration 21 + 13, smoke 18: pass. Here again: 90 fast demand tests, pass |
| Statistical checks, benchmarks | none exist for this goal |
| Flakiness | not measured |
| Protected material | one line in `decomposition.yaml` (P-1) |
| Traceability and goals | Implement added no finding; plan defects see P-9 |
| Refactoring commits | 1 error, 1 warning (P-4). T-54 diff read here; old and new `render` and `level` agree on 200,000 random expressions |
| Agent configuration | no change |
| Documentation | open (P-14) |
| Architecture rules | node borders pass |
| Static, types, complexity, dependencies, bill of materials | pass; V-6 from vulture |
| Security | bandit, semgrep and pip-audit: nothing in the changed code. **Secrets scan not run** (P-13) |
| SysML | 0 errors on one file; generated `specification.sysml` files not parsed; pilot 0.63.0 instead of the pinned 0.63.1 |
| Usability with bad input | probes here and in section 7 of the evidence: V-1 to V-11 |
| Current-state deployment | record not updated (P-14) |

## Verification matrix
The matrix of the 69 requirements and IF-006 is in the evidence. "Pass" there means that the marked tests ran green. These results change:

| Requirement | Tests | Result here |
|---|---|---|
| REQ-SYN-046, REQ-RQR-039 | pass | **fails** for a version above its base (V-2) |
| REQ-DGN-017, REQ-RQR-050 | pass | **fails** for a lambda (V-3) |
| REQ-DGN-020, REQ-SRD-129 | pass | **fails** for another decorator ending in `requirement` (V-1) |
| REQ-SRD-127 (older, changed by the goal) | pass | **fails** for the same case (V-1) |
| REQ-DGN-009, REQ-RQR-046 | pass | **partly** (V-4) |
| REQ-SRD-128 | pass | **partly** (V-5) |
| REQ-DGN-022, REQ-RQR-056 | pass | pass, one problem at a time (P-16) |

## Test requirements
| Test requirement | Met? |
|---|---|
| TR-DEM-001 | appears met; that the results were written by hand cannot be proven |
| TR-DEM-002 | met in the sample |
| TR-DEM-003 | met (P-5) |
| TR-DEM-004 | met except the stage number (P-6) |
| TR-DEM-005 | met |

## Goal acceptance
| Outcome | Result |
|---|---|
| OC-1, OC-2, OC-5 | hold |
| OC-3 version | holds, except V-2 and V-7 |
| OC-4 mistakes reported | **does not hold in full**: "a value misspelt" is not reported in a version (V-11); V-1, V-2, V-7 to V-10 are mistakes without a message |
| OC-6 examples unchanged | holds (P-7) |
| OC-7 helpers reported | holds, except the wording in V-5 and the functions of V-1 |
| Frozen requirements | none in this goal |

## Specification and code
| Direction | Item | Destination |
|---|---|---|
| specified, not done | V-1 to V-5, V-9 (names) | Phase 3 |
| done, not specified | V-7 to V-11 (V-9: values only), P-15, P-16 | Phase 2 |

Human review: no `Code review: needed` mark was found in `requirements.md`, `nodes/` or `test-spec.md`.

## Quality evidence per characteristic
| Characteristic | Evidence | Result | Gap or `not now` |
|---|---|---|---|
| Functional suitability | acceptance tests, probes | partly | V-1 to V-11 |
| Performance efficiency | – | – | not now (`quality.md`) |
| Compatibility | pilot checks TC-RQT-008, TC-WRT-015 | pass | V-9 is accepted with warnings only |
| Interaction capability | TC-DGN checks, probes | partly | missing messages; wording is for people to judge |
| Reliability | hostile input (evidence, section 6) | pass | – |
| Security | bandit, semgrep, pip-audit | pass | secrets scan (P-13) |
| Maintainability | ruff, mypy, complexity, vulture | pass | V-6 |
| Flexibility | – | – | not now (`quality.md`) |
| Safety | – | – | not now (`quality.md`) |

## Open deferrals
None; there is no `deferred.md`.

## Accepted deviations (candidates, for maldun)
| Deviation | Reason | Accepted by |
|---|---|---|
| P-1 `decomposition.yaml` changed without an `A-nn` | planned in T-52, one line | maldun  |
| P-4 `refactor:` commit adds a unit test file | nothing weakened, green before and after |maldun |
| P-6 pilot checks at stage 4 instead of 3 | A-63; still required for the merge |maldun |
| P-16 only the first value problem is reported | nothing is lost or written |maldun |

## Not checked
CI run; secrets scan; each test step by step against its scenario (samples only); the older test requirements one by one; mutation testing; the pilot on the cases found here.

## Way back to a verified goal
1. Phase 2: one amendment batch for V-7 to V-11 with P-6, P-15 and P-16; repair P-2, P-3 and P-9.
2. Phase 3: one task for V-1 to V-6 and the amended cases, a failing test first for each.
3. Verify: all stages again, the secrets scan, and a review of the fix commits only.

## Notes for Phase 7
- `-> bool` functions such as `return c.ringing and False` give no warning; REQ-DGN-017 asks only for the constant `False`. Do users expect one?
- `assert True` and `lambda c: True` are accepted, `return True` in a function is refused as demanding nothing.
- An annotation that disagrees with its value (`longest: str = 60`) is translated by the value; only mypy tells the author.
- Do the messages help someone who has not read the specification?
