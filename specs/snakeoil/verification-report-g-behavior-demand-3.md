# Verification report 3: G-BEHAVIOR.DEMAND, review of T-56

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR), supervised
**Reviewed:** commit `0be64d6` (T-56) only, against `26492ae`; later commits change documents only
**Date:** 2026-12-24   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, wrote neither the code nor its tests)
**Before it:** `verification-report-g-behavior-demand-2.md` (V-12 to V-16). It stays unchanged; what it says about V-1 to V-11 was not checked again.

## Verdict
**Proposal: Not verified.** V-12, V-13 and V-14 are fixed as they were reported, and all 15 stages pass. But the commit opens a new way to lose a requirement without a message (V-17):

- A definition that is not a part, for example `class Setting(Attribute)`, stands above `@requirement(id="R1") class Setting(Setting)`. The requirement is missing from the result, with exit code 0 and no message.
- On `26492ae` and before the goal this was an error. T-56 caused it.

This is the kind of loss for which the first two reports said "Not verified". The repair is small (see V-17).

Proposed by: Claude Opus 5.6, 2026-12-24

Approved by: Mal'Dun Finsterschreck

Date: 2026-12-26

## New finding
| # | Finding | Requirement | Destination | Severity |
|---|---|---|---|---|
| V-17 | A requirement class that is its own base is dropped with exit 0 and no message when a definition of another kind with that name stands above it. A version of it is dropped too | REQ-SYN-046, REQ-RQR-039, NFR-3 | Phase 3 | High |

**Input that shows it**
```python
from snakeoil import Attribute, Part, attribute, requirement


class Clock(Part):
    limit: attribute[float]


class Setting(Attribute):
    value: attribute[float]


@requirement(id="R1")
class Setting(Setting):
    subject = Clock
    constraint = lambda c: c.limit > 0.0
```

| Source | Result |
|---|---|
| `b63f62e`, before the goal | exit 1, "unsupported base class 'Setting' of 'Setting'" |
| `26492ae`, before T-56 | exit 1, "'Setting' is a version of a requirement and needs its own requirement decorator" (the wrong place, but an error) |
| `0be64d6` | **exit 0**, `Clock` and `attribute def Setting` are written, `R1` is not |

**Which kinds are affected**

| Definition above | `X(X)`, with or without its own constraint |
|---|---|
| `Attribute`, a unit (`class X(float)`), `PortDef`, `Action`, `StateMachine`, `@usage`, `Requirement`, `Derivation` | **dropped, exit 0** |
| `Part`, or a class derived from a part | error, but by chance: "'X' has a base that is no part class", at the line of the part, which is not wrong |

These forms are lost too: `V(X)` written between the two (tried with `Attribute`, `Action` and `@usage`), and the pair `A(X)`, `X(A)` below the definition.

**Cause.** Two changes of T-56 work together:
1. `reader.lines` now holds the first line of a name over **all** top-level classes. `base_not_read` returns without a message when that line is above the version, because "the one above reports its problem". A class of another kind has no problem to report.
2. The fix of V-14 removed the unfitting decorator error, which had caught this case until now.

The name check does not help: it sees only requirements that were read.

**Repair, tried in a throwaway copy that is not kept.** Fill `reader.lines` only from classes with a requirement decorator or a requirement class as a base. Every dropped case above then gives the "version of itself" or "written below it" error. The unit tests on demands and requirements (88), all fast acceptance tests (858) and the integration tests (21) pass with it.

**Why the tests missed it.** The V-12 tests have nothing above the class; the V-14 tests use a part and a requirement that is no version.

## V-12 to V-14
| # | State | Probes of this session |
|---|---|---|
| V-12 `A(A)` with no `A` above | closed as reported; V-17 is the same loss with another definition above | also with the class on one line, and with an ignored import or an alias of that name above |
| V-13 endless loop | closed | also `Long(Long)` twice, a requirement function `F` and `F(F)`, versions with their own values, a ring of five names with 12 versions. No probe ran into the time limit |
| V-14 part and requirement class of one name | closed | both orders; also attribute, port, action, state machine and `@usage` definitions beside a requirement of that name |
| Q-1, Q-2 | closed | `test_doc_check.py` reports nothing for the three `test_demand_*` files changed here |

About 230 inputs were tried, most of them on both the old and the new code.

## The commit against its task
| Check | Result |
|---|---|
| New tests fail on `26492ae` | yes, all 9 cases: V-12 (3), V-13 (3), V-14 (2), nested part (1). For V-13 the limit was shortened from 60 s to 15 s in a copy; each was still running then |
| Protected material | unchanged, as are `requirements.md`, the tool configuration and the lock file |
| Changes outside the task | the nested part (`Outer.X` beside a requirement `X`), which the log names. It is right: a nested part has its own namespace, and it is written |
| Side effects | a nested class **derived** from a requirement now gets two errors for one mistake; harmless |
| Examples | all 19 give the same text, messages and exit codes as with `26492ae` |

## Open points of T-56
| Point | Judgement |
|---|---|
| Message of V-12, "'A' is a version of itself: there is no requirement 'A' above it" | Accept. It names the class and the cause, and stays true with the repair of V-17 |
| A version named like its base is reported by the name check, and may also get the new-value warning | Accept. The error names both definitions at the right line; nothing is written |
| "First of a name" is not what Python does | Accept. Two requirements that were read with one name are always an error, so the choice never reaches a result. The comment should not be read as a rule of the language |

## Stages
Clean detached checkout of `0be64d6`, new Python 3.12 environment from `requirements-dev.lock` with hashes, `third_party/` linked. **Local run, not CI**, so no evidence for `merge_gate.py`.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 631, accept 858, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

`unit-pilot` was started with its stage command beside the stage runner, to save time; the runner's own repeat of it was stopped. All other steps have a result from the runner.

`make_sbom.py --check`: up to date.

## Before the merge
| Point | State |
|---|---|
| V-17 | **open**, blocks the merge |
| Signatures in report 2: the two accepted deviations | wait for maldun. The verdict there is overtaken by this report |
| `goal.md` phase table, CI run | open, as in report 2 |
| V-15, V-16; P-8, P-14 | open, do not block the merge |

## Way back to a verified goal
1. Phase 3, one small task for V-17. Failing tests first: a definition of each affected kind above `X(X)`; `V(X)` between them; `A(X)`, `X(A)` below. With a part above, the repair adds the right error at the requirement class; the wrong one at the part stays (whether to remove it is maldun's choice).
2. All stages again, and a review of that commit only.

## Not checked
CI run; the deferred scans (report 2); mutation testing; the pilot on the probes; requirements spread over several model files; models written with the overlay (only the sensors example).
