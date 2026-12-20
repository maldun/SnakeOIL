# Verification report: A-36 (fixes of the A-35 findings)

**Scope:** A-36 only: baseline `cfad8e3` (A-35 implemented), implementation `96e153e`. Not the whole goal.
**Branch:** `goal/mvp`, checked at HEAD `b8f1c65` (`96e153e` plus two documentation commits; no code differs).
**Date:** 2026-12-20   **Reviewer:** AI reviewer (Claude Sonnet 5.5), a fresh session that wrote none of the changes. The commits name the same model as implementer: a fresh context, not a different model.
**Depth:** narrower than the A-35 report. I re-ran every reproduction I could rebuild from the A-35 report, probed new places, ran the checks and the stage ladder, and ran a sample of mutants. I did not run the A-35 mutant sets again (see "What I could not check").

## Verdict (proposal)
| Part | Proposal |
|---|---|
| H-1 of the A-35 report (`ref`) | **Fixed** (`start`, `that`: error). |
| H-2 (package, `ScalarValues`, aliases, interface `perform=`, port of a binding, types, requirement subjects) | **Fixed** for every case I rebuilt (table below). |
| M-1, M-2 (comparison) | **Fixed** for every pair of the report that I rebuilt, and for 8 new pairs. |
| M-3 (false errors for `perform`) | **Fixed** (`result` in a `perform`: exit 0, the pilot accepts). |
| M-4 (the check of the table is the table) | **Fixed in design**: the table is regenerated and compared with the pilot (TC-SWR-090). I did not re-run the "remove one name" mutants. |
| REQ-SWR-066, REQ-SWR-067, REQ-STR-043, REQ-REF-012 | **Verified** (no finding against their text). |

Overall: **A-36 does what its amendment lists. I found no High or Medium finding and no regression.** I propose *verified*, with the three Low findings below as notes. This is a proposal; maldun decides.

Proposed by: Claude Sonnet 5.5, 2026-12-20.

## The findings of the A-35 report
Reproductions rebuilt from the report text (the files of the A-35 scratchpad are gone); scratchpad `v36/probes/repro.py`. "Pilot" is the pinned pilot 2026-09.1.

| A-35 | Reproduction | HEAD | Result |
|---|---|---|---|
| H-1 | `ref(start)`, `ref(that)` in a usage context | error: "where it means the feature 'start' of the library" | **fixed** |
| H-2 | package definition `ScalarValues` beside a scalar type | error | **fixed** |
| H-2 | alias `Real = Lamp` beside a use of `float` | error | **fixed** |
| H-2 | `connect(..., perform=start.f)` | error | **fixed** |
| H-2 | port member `self` bound in a `perform` | error | **fixed** |
| H-2 | `class start(Part)` used as a member type | error | **fixed** |
| H-2 | requirement subject `result: Th` | error | **fixed** |
| H-2 | `ISQ` beside a derivation, `RequirementDerivation` or `derivation` | not rebuilt as a probe; covered by `tests/unit/test_hidden_names_a35_findings.py` (passes) | **not independently checked** |
| M-3 | `result = A()` and `perform(result.B, mp=q.m)` | exit 0, pilot accepts | **fixed** |
| M-1.1, M-1.2, M-1.3, M-1.4 | unnamed actions swapped, parameters in another order, `Aa`/`BB` collision, a chain of repeated unnamed actions | `DIFFERENT` for each (pairs 1, 2, 3 and `a8`/`b8` of my set) | **fixed** |
| M-2 | `[1]`/`[1..1]`, `[*]`/`[0..*]`, a wrapped doc text inside an unnamed action | `equal` | **fixed** |
| L-1, L-2 | message and wording of REQ-STR-043 | read; matches the code | **fixed** |
| L-3 to L-6 | dead rules of `hiding.py`, bounds, whole-batch failure, `[n]` against `[n..n]` | not changed; the log says so and gives reasons | **not fixed on purpose** |

## New probes (places the writer uses a name that the table has no set for)
A name from `self start done this that result subparts timeSlices entryAction doAction exitAction transitions states effect guard trigger source target accepter owner parts ports items`, written through the real writer, then the pilot (`v36/probes/multi.py`, `harness.py`):
- State machines: a state, a transition, a guard parameter, an entry or exit action and its parameter, the subject usage, a derivation end. 23 names each, 7 places: the writer gives exit 0 and the pilot accepts all. The pilot dump of the state names shows `then start` resolves to the state of the model (`M::start`), not a library feature. **No hidden name found.**
- `connect` and `flow` ends: a nested part or action named `self`, `start` and 13 more is accepted, and the dump shows the connector ends chain to the owned member. **No hidden name found.**
- False errors: an unused usage `start`, a part attribute `self`, a port member `start` that no `perform` binds, a definition `start` used as an attribute type: exit 0, pilot accepts. **None found.**

This is a sample, not a proof: the table is exact for the places the probe covers, and my places are the ones the DSL has beyond them.

## Findings

### Low
**L-1. Two mutants of `hiding.py` survive the fast suite.** (Scratchpad `v36/mutate.py`, seed 7, 30 mutants of `writer/hiding.py`, each against the 1190 fast checks: 24 killed, 6 survived. Four of the six are a message, a docstring or `return set()` against `return ()`: equivalent.)
- `hiding.py:157`: `"original" if end.kind == "original" else "derive"` with `==` changed to `!=`. **Equivalent** (found after the report was first written): the reader requires exactly one `Original` end and at least one `Derived` end (`reader/derivations.py:181-183`), so both names are always added and no valid model tells the mutant from the original. No test possible.
- `hiding.py:305`: `place = "type_port" if kind == "port definition" else "type_attribute"` with `==` changed to `!=`. **Fixed after the report** by `test_a_port_definition_and_an_attribute_definition_ask_their_own_set` in `tests/unit/test_hidden_names_a35_findings.py` (commit `f68bd34`): `incomingTransfers` is an error as the type of a port member and free as the type of an attribute member. With the mutant applied the test fails; 1191 fast checks pass.
Route: closed (one test added, one mutant equivalent).

**L-2. One Java stack trace from `tools/model_compare.py`, not reproduced.** I ran a pair of models with nested unnamed actions while the stage ladder ran in another process; the tool ended with a `jdk.compiler` stack trace instead of a verdict. Three re-runs of the same pair (alone) gave the verdict `DIFFERENT` and exit code 1, with no stack trace. Possibly a clash between two runs that share a work folder or the checker build. I did not investigate. Route: note; look at it if a CI run shows it.

**L-3. The fast checks do not check `library_features.py` against the pilot.** Only the large check TC-SWR-090 (about 4 to 6 minutes) does. A hand edit of the table passes all 1190 fast checks. The file says "do not edit by hand" and the amendment names this decision for maldun ("is that enough, or should the writer ask the pilot at run time?"); I leave it with maldun.

## Checks run
Clone `/tmp/claude-1000/s/213902045373/scratchpad/v36/repo` (at `b8f1c65`, `third_party/` copied, `.venv` linked); base clone `base` at `cfad8e3`; `inst` for the install dry run.

| Check | Result |
|---|---|
| protected diff `cfad8e3..HEAD` (`tests/acceptance`, `helpers`, `smoke`, `integration`, `stages.yaml`, `test-requirements.md`, `decomposition.yaml`, `plausibility.yaml`, `deferred.md`) | empty |
| ruff format, ruff check, mypy strict (`src`, `tools`) | pass (42 source files) |
| fast checks | 1190 pass (in the repository and in the clone) |
| `run_stages.py --stages stages.yaml` (10 steps) | all pass: accept-pilot 33 (161 s), integrate-pilot 13 (61 s), smoke 18 (88 s), unit-pilot 6 (268 s, includes the probe check TC-SWR-090) |
| `trace_check` at HEAD | 9 errors (TC-SWR-086 to 090, TC-REF-019 to 022: no test requirement yet), 32 warnings (missing `req` marker: REQ-RQR-034, REQ-SYN-012 to 042) |
| install dry run in a copy | `install-a35.sh` then `install-a36.sh`: exit 0; run twice: no second change; changes `test-requirements.md` and `tests/acceptance/writer/test_write_structure_a34.py` (3 lines, as the handover says) |
| after the install | `trace_check`: 0 errors; `model_sync --write`: no findings |
| `test_doc_check` after the install | 13 errors, all in older tests; none in `test_hidden_names_a35_findings.py`, `test_library_features.py`, `test_model_compare_a35_findings.py` |
| `req_lint` for REQ-SWR-066, 067, REQ-STR-043, REQ-REF-012 | no finding |
| 14 examples, translated at `cfad8e3` and HEAD | byte-identical |
| mutants of `hiding.py` | 30 sampled, 24 killed, 6 survived (L-1: 5 equivalent, 1 killed by a test added after the report) |

## What I could not check
- CI (none): the stage ladder ran in my clone with a dirty tree (`.venv` link, `third_party/`); `merge_gate.py` ignores it. Not evidence for the merge.
- The 10 OMG ports: not translated again by me (the large acceptance `test_omg_ports.py` is in the green accept-pilot stage). The pilot acceptance of the 14 examples is covered by the same stages, not by a separate run of mine.
- The A-35 mutant sets: not repeated. Not run: the "remove one name" mutants of the table (TC-SWR-090 should kill them; I did not check), the 4 `Dump.java` mutants and the mutants of `structure.py`, `model_compare.py` and `requirements.py`.
- `sysml_check`, `decomp_check`, `node_boundary_check`, `bandit`, `semgrep`, `vulture`, `pip-audit`, `gitleaks`, `pyright`, `ty`, license check: not run (no dependency change in A-36).
- The 742-name probe and its pattern: I trust `probe_library_features.py --check` (green in the stage `unit-pilot`); I did not review the pattern `DECLARATION` for features that it misses.
- The independence of the checks (A-34 M-4): the unit checks are written by the implementer. Not re-assessed.
- Hash collision in a real model: not searched.
- Docs: `CHANGELOG.md` and `implementation-log.md` read for A-36 only. The brief `verification-brief-a35.md` is stale (A-35 commits, a scratchpad path that is gone); `merge-request-g-mvp.md`, `release-notes-v0.1.0.md` and `deployment/current-state.md` were not read (the handover calls them stale).

## Notes for Phase 7
Is a model that names a state `start` or an action usage `result` common enough that the tight, per-place errors matter more than a generic "do not use library names" rule? The error texts name the place; users should say whether they understand them.

Probes and scripts: `/tmp/claude-1000/s/213902045373/scratchpad/v36/` (`probes/harness.py`, `repro.py`, `multi.py`, `fe.py`, `mutate.py`, `cmp/`; not durable).

Proposed by: Claude Sonnet 5.5

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
