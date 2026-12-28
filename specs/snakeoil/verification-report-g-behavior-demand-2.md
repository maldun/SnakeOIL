# Verification report 2: G-BEHAVIOR.DEMAND

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Branch:** `goal/behavior.demand`; code verified at `dda20e4`, only documents changed up to `93639f2`   **Plan baseline:** `plan-baseline-behavior.demand` (`cfe53a2`)
**Date:** 2026-12-24   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Evidence:** `verification-evidence-g-behavior-demand-2.md` (mechanical part, Claude Sonnet 5.6). This report judges it and adds a review of the fixes and about 150 probes of its own. The full run was not repeated. The first report, `verification-report-g-behavior-demand.md`, stays unchanged.

## Verdict
**Proposal: Not verified.** V-1 to V-11 are closed as they were reported, and all 15 stages pass. But the probes found two more cases of one cause, a version that has its own name as its base:

- `class A(A)`: the requirement is missing from the result, with exit code 0 and no message (V-12). This is the failure of V-2 in another form.
- `class Long(Long)` below a requirement `Long`: the translator never ends (V-13).

Both were errors before the goal. The first report was "Not verified" for the same kind of loss, so the same measure is used here. The way back is one small fix task; only the review of that fix and the stages are needed after it.

Proposed by: Claude Opus 5.6, 2026-12-24

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-25

## New findings
Each was reproduced on HEAD with `python -m snakeoil translate`. All of them were already there at `7e6107c`; T-55 did not cause them, and the first verification missed them. "Before" is the source of `b63f62e`, before the goal.

| # | Finding | Requirement | Destination | Severity |
|---|---|---|---|---|
| V-12 | `@requirement(id="R2") class A(A):` with no other `A` above it: exit 0, nothing written for `A`, no message. The same when it has its own subject and constraint, and a version `B(A)` of it vanishes too. `base_not_read` (`reader/requirements.py`) reports only a base whose line is **greater** than that of the version; here it is equal. Before: an error. Python itself refuses the file | REQ-SYN-046, REQ-RQR-039, NFR-3 | Phase 3 | High |
| V-13 | A requirement `Long`, then `@requirement(id="R2") class Long(Long):`: endless loop, no output. The same for `Long`, `S(Long)`, `Long(S)`. The loop is in `inherited_values` (`writer/requirements.py:72`), which looks bases up by name and comes back to the same name. Before: errors. Python accepts this file. The name check does run first, but its error is never printed | REQ-SWR-015, NFR-3 | Phase 3 | High |
| V-14 | A part class and a requirement **class** of one name: an error is given, but it says that the part "is a version of a requirement and needs its own requirement decorator". It is not a version, and the two definitions are not named. With a requirement **function** the right error comes | REQ-SWR-015, REQ-RQR-051 | Phase 3 | Low |
| V-15 | A local name that nothing uses, `ok = c.time > 9.0` before `assert c.ringing`: exit 0, the comparison is not in the result, no message. It may be a forgotten `assert` | none; REQ-SYN-049 allows the name | Phase 2, maldun decides | Medium |
| V-16 | Type parameters on a requirement function, `def R[T](c: Clock) -> bool`, are ignored. On a class and on its `constraint` method they are an error | none; REQ-SRD-120 names classes and their methods only | Phase 2, maldun decides | Low |

Proposals for the two decisions:
- **V-15:** a warning that the local name is not used. The neighbouring case, an unused value of a requirement, was left without a message in A-75, so leaving this one out as well would be consistent.
- **V-16:** an error, as for classes. It needs one more word in REQ-RQR-055 and one test case.

Neither has to be decided before the merge.

## V-1 to V-11
"Closed" means: the reported case was fixed, the new test fails on the old code (evidence, section 3), and a probe of this session agrees.

| # | State | Note |
|---|---|---|
| V-1 unknown mark on a function | closed | |
| V-2 version above its base | closed for the reported case | also without its own mark; the same loss remains for `class A(A)`: V-12 |
| V-3 `False` in a lambda | closed | also nested and inside `always(...)` |
| V-4 statement inside an `if` | closed | also in `elif` |
| V-5 `@snakeoil.unsafe` | closed | `@other.unsafe` is rightly "has no mark" |
| V-6 dead code | closed | |
| V-7 further base | closed | `Short(Long, Long)` gives two errors for one mistake; harmless |
| V-8 other subject in a version | closed | the same subject is accepted |
| V-9 value given twice | closed | |
| V-9 two definitions of one name | closed for the reported cases | V-13 and V-14 remain |
| V-10 extras on a requirement function | closed | |
| V-11 new value in a version | closed | also in a version of a version |

## Fix commits against the specification
Reviewed: `277af40` and `08caa86`, line by line, against the requirements and A-75.

| Direction | Result |
|---|---|
| specified, not done | V-12, V-13, V-14. Every rule of A-75 is in the code: REQ-RQR-029, 031, 034, 048, 060, 061, 062 |
| done, not specified | nothing new. V-15 and V-16 are older |
| tests against scenarios | the new cases of TC-DGN-011, 025, 026, 027 and TC-RQR-029, 033, 036 follow their scenarios. `one_error` also checks that nothing is written |
| outside the task | nothing |
| protected material | changed only through A-75 and A-76, both signed (evidence, section 2) |

Rerun here: the 98 tests of the six files that hold the new tests, all pass.

## Open points of T-55
| Point | Judgement |
|---|---|
| New message texts | Accept. They name the class, the mistake and, where useful, the repair ("write 'Long' first"). Whether users understand them is for Validate |
| In a version, a `subject` in another form or an unknown part is now an error | Right, and specified: REQ-RQR-023 for the form, the undefined-type rule for the part. At `7e6107c` an unknown part was dropped in silence |
| The new-value warning is left out when the version is not read; an error on its decorators does not stop it | Accept. Nothing is written in either case, and the author sees the warning after the first repair |
| A part class named like a requirement class gets a message that does not fit | A defect, but nothing is lost: V-14 |

## Open points of the evidence
| Point | Judgement |
|---|---|
| Q-1 six tests without an `Example:` line of their own | Style of the test text, not a stage. Repair with the fix task |
| Q-2 no new test is marked REQ-SRD-127 | Accept. The case is tested; the other half of REQ-SRD-127 has 9 tests. Add the marker with the fix task |
| Q-3 scans not run | see "Accepted deviations" |
| Q-4 | P-14 below |
| Q-5 | P-8 below |
| Q-6 `check.py` ends with failed checks | Known before; nothing new from the code. Not a stage |

## Before the merge
| Point | State | Needed before |
|---|---|---|
| V-12, V-13 | open | the merge |
| V-14 | open; small, belongs in the same task | the merge (proposal) |
| P-8 validation criterion | **open.** `goal.md` still says "VAL-nnn to be set in Plan". V-11, V-15 and the message texts are good candidates | Validate, not the merge |
| P-9 decomposition and mirror | **closed** by A-75 and A-76: 20 errors and 1 error became 0 | – |
| P-14 documentation | **open.** No user document describes the demand forms or `unsafe`; `deployment/current-state.md` still describes G-MVP | Deploy, not the merge |
| P-2, P-3 status fields, fingerprints | closed: the 15 fields sampled read `Approved`, and by the evidence no fingerprint of this goal is stale | – |
| `goal.md` | Explore is still "in progress" and Verify "open"; bookkeeping | the merge |
| CI | all runs were local. `merge_gate.py` needs a stage log for the merged commit | the merge |

## Accepted deviations (for maldun to sign)
The four deviations signed in the first report (P-1, P-4, P-6, P-16) stay in force.

| Deviation | Reason | Accepted by |
|---|---|---|
| P-13 secrets scan not run | deferred to G-CONCEPT.DIST (maldun, 2026-12-24; noted in its `goal.md`). The branch may be merged and pushed without it. Risk: a secret in the history would be public after a push |owner |
| bandit, semgrep, pip-audit not run again | deferred to G-CONCEPT.DIST likewise. They were clean at `7e6107c`; five source files changed since, the lock file did not. The ruff `S` rules pass |owner |

## Automated checks (local run, no CI)
| Check | Result |
|---|---|
| Stages | 15 of 15 pass |
| Tests | unit 622 + 2, acceptance 858 + 59, integration 21 + 13, smoke 18: pass |
| Examples | all 19 give the same text, messages and exit codes as at `7e6107c` |
| Node borders, types, complexity, bill of materials | pass |
| Statistical checks, benchmarks | none exist for this goal |
| vulture, jscpd | not run; the first run had them |

## Requirements whose result changes
All others: the matrix of the evidence, section 7, and that of the first run.

| Requirement | Tests | Result here |
|---|---|---|
| REQ-SYN-046, REQ-RQR-039 | pass | **fails** for a class that is its own base (V-12) |
| REQ-SWR-015 | pass | **fails** for a version named like its base (V-13); **partly** for a part and a requirement class (V-14) |
| REQ-DGN-009, 017, 020; REQ-RQR-046, 050; REQ-SRD-127, 128, 129 | pass | pass (failed or partly in the first report) |

## Test requirements
| Test requirement | Met? |
|---|---|
| TR-DEM-001, 002, 005 | as in the first report |
| TR-DEM-003 | met: every new test for a fix fails on the code before it |
| TR-DEM-004 | met; the stage number is corrected by A-75 |

## Goal acceptance
| Outcome | Result |
|---|---|
| OC-1, OC-2, OC-5, OC-6, OC-7 | hold |
| OC-3 version | holds, except V-12 and V-13 |
| OC-4 mistakes reported | holds for the mistakes it names; V-12 and V-13 are mistakes without a message |
| Frozen requirements | none in this goal |

## Quality evidence per characteristic
| Characteristic | Evidence | Result | Gap or `not now` |
|---|---|---|---|
| Functional suitability | acceptance tests, probes | partly | V-12 to V-14 |
| Performance efficiency | – | – | not now (`quality.md`) |
| Compatibility | pilot steps | pass | – |
| Interaction capability | TC-DGN checks, probes | partly | V-12 to V-14; wording for Validate |
| Reliability | probes | **fails** | V-13: the translator does not end |
| Security | ruff `S` | pass | scans deferred |
| Maintainability | ruff, mypy, pyright, ty, complexity | pass | – |
| Flexibility, safety | – | – | not now (`quality.md`) |

## Open deferrals
No `deferred.md`. The two scans are listed under "Accepted deviations".

## Way back to a verified goal
1. Phase 3, one task for V-12, V-13 and V-14, a failing test first for each: `A(A)` alone, `A(A)` with its own subject and constraint, `Long(Long)`, and `Long`, `S(Long)`, `Long(S)`. The tests for V-13 need a time limit, or they hang the run. Q-1 and Q-2 go along.
2. All stages again, and a review of that commit only.
3. V-15 and V-16: decide whenever it suits.

## Not checked
CI run; the scans above; vulture and jscpd; mutation testing; the pilot on the probes; the older test requirements one by one; requirements in models written with the overlay (only the sensors example).

## Notes for Phase 7
- The notes of the first report still hold.
- `if c.ringing: pass` and the docstring of a constraint function are left out without a message. The docstring rule is approved (REQ-RQR-004); an `if` with only `pass` demands nothing. Does either surprise users?
