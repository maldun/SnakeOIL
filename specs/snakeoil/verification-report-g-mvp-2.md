# Verification report: G-MVP (SnakeOIL, first compiler), second verification

**Goal:** G-MVP (iteration), with subgoals CORE, SNAKE, CORPUS; supervised
**Branch:** goal/mvp @ `8a980e1` (code = `4b5ca0c`)   **Parent line of work:** main (`b3930b2`, 230 commits behind)   **Plan baselines:** up to `plan-baseline-a22`, `plan-baseline-a23`
**Date:** 2026-12-05   **Reviewers:** AI reviewer (Claude Sonnet 5.5; signs this report as the verifier), a session that did not see the A-22 and A-23 work. It read the handover and the previous report.
**Not part of the verified commit:** the uncommitted `CHANGELOG.md`, `merge-request-g-mvp.md`, `release-notes-v0.1.0.md`, `deployment/current-state.md`, `handover.md`.

## Verdict
**Not verified** (proposal).

All 821 checks pass in a clean clone, and the findings F-1 (the reported cases), F-3 (missing checks), F-4 (integration) and F-8 (ruff findings) of the first verification are worked off. Two blockers remain, and OC-1 still needs a person:

- **G-1 (new):** other constructs are still dropped without any message.
- **F-5 (carried over):** changes of protected checks without an amendment record.
- **OC-1:** the confirmation by a SysML-literate reviewer is open (TR-A22-001).

Proposed by: Claude Sonnet 5.5, 2026-12-05.   Approved by: – (a person; not filled in by the agent)

## Findings

### Blockers

| # | Finding | Destination |
|---|---|---|
| G-1 | **Unsupported constructs inside state machines and requirement classes are dropped silently.** Exit code 0, no message, the element is missing from the output. (a) A state nested in a state (composite state, listed as "not yet" in `current-state.md`). (b) A method of a machine without `@transition`, or with a misspelled one: the transition is gone. (c) A state method without or with a misspelled `@on_entry` / `@on_exit`. (d) Any other member of a state or machine (`foo = 3`, an attribute, `inital = True`). (e) In a `@requirement` class: a second constraint under another name (method or `constraint2 = lambda ...`), any other method or assignment, a nested class. (f) An unknown decorator or a class keyword on a part, action, machine, state, unit type, attribute definition or requirement class (`@privat`, `metaclass=type`; harmless for `@final`). (a), (b) without decorator, (e) with a second method and `@final` pass strict mypy and ruff (tried, see below); the misspelled names would be found by ruff if it is run on the file. Contradicts REQ-DGN-003 (Approved), REQ-RDR-006, OC-5 and NFR-3; REQ-SRD-056 and 058 say "nothing is dropped silently" but list only some cases. `reader/states.py` (`states`, `state`, `machine`, `method`) and `reader/requirements.py` (`constraint`) pick what they know and skip the rest. TC-DGN-003 tries three constructs only. **Not new in A-22 or A-23:** the probes give the same at `379fc95`; the first verification missed it. | Phase 2 (state for each place: error or warning), then Phase 3, regression tests first |
| F-5 | Still open: `536ae2d`, `b025adf`, the slice 8 line changed in `48e95b3`, `8da283b` and `fix-vocabulary-test.sh` have no `A-nn` with `Approved by`. | Owner: record one retroactive amendment with approval, or revert |

### Other findings

| # | Sev. | Finding | Destination |
|---|---|---|---|
| G-2 | medium | **No stage runs the large checks under `tests/acceptance`.** `stages.yaml` runs `tests/acceptance` without `large`; stage 3 runs only `tests/integration` and `tests/smoke`. So TC-REF-004 and TC-REF-010 (names, pilot, mypy and ruff of the OMG ports; the evidence for OC-1) are never run by the ladder. TC-INT-007 repeats only the pilot part. `test_runner_concurrency.py` (large, unit) is not run either. I ran all of them by hand: pass. | Phase 2 (`stages.yaml` is protected) |
| G-3 | low | A-23 checks against their scenarios: TC-IFC-008 says the requirement blocks of the thermostat, the check uses an invented requirement on the Snake model and writes only that model; TC-INT-001 names a vocabulary stand-in that the chain does not use. TC-INT-001 and TC-INT-012 exercise stand-ins only and can hardly fail through the product (as skeleton steps). TC-REF-010 compares a selection of declarations, not all (for example not `ref :>> system;`); I compared the whole files by hand (below). IF-001 names six of the names the examples import. | Phase 2 |
| G-4 | low | TR-A23-004 asks for the shown failure to be recorded: the log has one summary line ("24 broken copies"), without the list of copies and failures, so it cannot be re-checked. My three spot mutations in a scratch clone (digit rule, base-class error, scalar import) were caught: 3, 9 and 39 failures. | Phase 3 (log) |
| F-2 | high (open, person) | The technical part is closed: the eight ports translate, the pilot accepts them, ports pass strict mypy and ruff, and by my side-by-side reading the differences to the OMG files are covered by D-2, D-4, D-11, D-13 to D-16 or are notations of the same meaning (`specializes` / `:>>` / `:>`, a comment without the keyword, re-flowed comment text). Open: the reviewer confirmation of OC-1; D-13 to D-16 are the agent's proposals. | Owner |
| F-6 | high | Approvals: 259 of 423 blocks with a Status line are `Draft` (256 requirements, 3 assumptions); 25 of 64 test requirements `Draft`; review status 409 reviewed, 111 changed since review, 381 pending; PRT-18 and PRT-19 not declared; `Approved by: maldun, 2026-11-2` still truncated. | Owner |
| F-7 | high | `goal_check`: 121 errors (GL4: CORPUS not agreed; 120 GL5). With `--parent-ref goal/mvp.core` 18 more "frozen, but changed": in the fields I compared only `Frozen`, `Status`, `History` and the new `Whole-node` differ; no normative line. Goal records otherwise as in the first report. | Owner / Phase 2 |
| G-5 | medium | `req_graph`: 31 errors G7, REQ-SYN-012 to 042 have no test-spec row, marker or `verify` link of their own. Their `Verified by` names child-level checks that exist and pass, so the evidence is indirect. `check.py`: also `spec_levels` and `test_docs` fail (10 errors: 5 protected tests, 5 unit tests without `Example:`). | Phase 2 |
| F-9 | medium | No CI, so `merge_gate.py` cannot pass. Stage 0 fails (`ruff format --check`, 3 files). | Owner |
| F-10 | medium | Documents behind the state: `prototype/status.md` "Last updated: T-47"; the uncommitted `current-state.md` names `16150fc` and 657/21 checks (code is `4b5ca0c`, 771/50), so the deployment record does not match; merge request draft and release notes predate A-22 and A-23 (release notes: 15 s for 50,000 parts, measured 4.1 s); README has no install or usage text; how `.pyoil` files are style-checked is not documented (rest of F-8). | Phase 3 / 5 |
| F-11 | low | Stray tracked files as before (`#requirements.md#`, `.bak-before-slice8`, proposal files). | Owner |
| F-12 | medium | No `quality.md`. | Phase 2 |
| F-14 | low | Behaviour no requirement states, re-tried: `x: attribute[int] = "a"` is translated with exit 0; an old output file stays when a translation fails. `-o -` and `class C(float): ...` not re-tried, no code change there. | Phase 2 |
| F-15 | low | Architecture: the reader-to-library dependency is added. `reader/states.py` uses the private `_Expressions` and `_Stop` of `reader/requirements.py` (N-2.3 on N-2.2) with no dependency in the model; the state machine name collisions stay in the structure writer (logged in A-23); modules are not named after parts (table as a comment). | Phase 2 |
| F-16 | medium (release) | `release_check`: 3 errors (no `CITATION.cff`, no bill of materials, no statement on AI use), 245 of 272 files without SPDX line. | Phase 5 / 6 |
| F-17 | low (risk) | Now nine ports plus the structure port exist only untracked on this machine; without them TC-REF-004 and TC-REF-010 are skipped. | Owner: back up |
| F-18 | low | Lower findings of earlier reports are carried over; not re-tested here. | Owner |

### State of the first report's findings
| Finding | State |
|---|---|
| F-1 classes without a base | fixed for top-level classes and those in parts, actions and machines; the same kind of defect elsewhere is G-1 |
| F-2 OMG examples | technically closed, person's confirmation open |
| F-3 29 requirements without check, mirror | closed: checks exist and pass, `sysml_check` 0 errors, `trace_check` 0 errors; remainder G-5 |
| F-4 integration | closed within TR-A23-003: `decomp_check --require-files` 0 errors, 10 warnings; 15 integration checks pass. There is still no `decomp-baseline` tag |
| F-8 ruff in examples | fixed; documentation open (F-10) |
| F-13 A-11 checks | closed (TC-SRD-023 to 029, TC-SWR-023 protected) |
| F-5 to F-7, F-9 to F-12, F-14 to F-18 | open, see above |

### Reproducing G-1
```python
from snakeoil import Part, State, StateMachine, attribute


class Lamp(Part):
    level: attribute[int]


class Flow(StateMachine):
    subject = Lamp

    class Off(State):
        initial = True

    class On(State):
        class Dim(State):          # lost
            pass

    @staticmethod
    def switch_on(lamp: Lamp) -> bool:   # @transition forgotten: lost
        return lamp.level > 0
```
`python -m snakeoil translate` gives exit 0, no message, `state off; state on;` only. Strict mypy and ruff are clean for the two cases tried separately. Requirement class: `constraint = lambda lamp: lamp.level > 0` followed by a `@staticmethod def upper(lamp) -> bool: return lamp.level < 100`: only the first condition is written.

## Automated checks (local, clean clone; no CI run exists)
| Check | Result |
|---|---|
| Environment | fresh clone of `8a980e1`, new venv from `requirements-dev.lock`, Python 3.12.15, rootless podman 5.7.1; `third_party/` (pilot, OMG files, ports) copied in |
| Tests | fast 771 passed; large 50 passed; all together 821 passed, none skipped |
| Stage ladder (`run_stages.py --keep-going`, local) | stage 0 format **fail**; stage 1 accept, integrate, lint, types pass; stage 3 integrate-pilot, smoke pass. Not evidence for the merge gate |
| Offline, determinism | image `snakeoil-dev`, `--network=none`: fast 771 passed; the 13 examples translate there byte-identically to the host with another hash seed. A second machine not shown (OC-6) |
| Performance (once, indicative) | 50,000 parts 4.1 s |
| Flakiness, statistics, benchmarks | none specified; no rate measured |
| Protected material | since `379fc95`: A-22 (`3619df0`, `a054f89`) and A-23 (`c85744b`, `8a980e1`) only; T-49 (`4b5ca0c`) touches none. Both amendments have an approval line naming maldun. The installed tests of A-23 equal the staged ones, as do `stages.yaml` and `decomposition.yaml`. Changes of approved checks in A-22 (TC-RQR-001, TC-RQR-022, TC-SWR-014) are listed in the amendment. `8a980e1`: the requirement files differ in Status and History lines (plus mirrors). The only skips are for an absent port or engine. No `amendments/` folder, so no patch replay |
| One unprotected unit test changed in T-49 | `test_f5_abstract_misuse_is_an_error`: logged; it still demands exactly one `@abstract` error |
| Traceability, model | `trace_check` 0 errors, 31 warnings (missing `req` markers); `sysml_check` 0 errors; `model_sync` 0 errors; `req_lint` 0 errors; `decomp_check` 0 errors; `req_graph` 31 errors (G-5); `goal_check` 121 errors (F-7) |
| One check command (`check.py`) | 2 pass, 7 warn, 4 fail (graph, goals, spec_levels, test_docs), 2 skipped (quality, formal) |
| Refactoring commits; agent configuration | none; only `stages.yaml` (+2, a person reads it) |
| Binding (M52) | 26 of 412 low-level requirements fixed (6 %) |
| Static and security | ruff (incl. complexity 10) and strict mypy clean; bandit 0 high, 1 medium (as before), 10 low; vulture 7 lines; a pattern search of the git history found no secret. **Not run:** gitleaks, semgrep (not installed), jscpd, pip-audit (lock unchanged since the first report, which ran it) |
| Developer commands | `./dev --dry-run` through TC-REP-003; the other `./dev` commands and downloads not re-run |
| Deployable artifact | wheel not rebuilt (no packaging change since the first report) |

## Verification matrix
All requirement blocks with their checks: appendix below, generated from the `Verified by` lines, the `req` markers and the JUnit report of the 821 run. 417 pass; 2 not met although their checks pass (REQ-DGN-003, REQ-RDR-006: G-1); 1 passes with a person's review open (REQ-REF-010). TC-REF-006 to 009 are automated as SMOKE-TRN-004 to 007, as their scenarios say. All requirements use the method Test. A pass means the named checks pass; I did not re-read every older check against its requirement.

## Test requirements (M41)
| Items | How verified | Result |
|---|---|---|
| TR-A22-001 OMG reference data | read the check and the ports' translations; skip on an absent port seen in the code | **partly**: the review by a SysML-literate person is open |
| TR-A22-002, TR-A23-005 isolation | the offline run | met |
| TR-A23-001 hand-written known answers | read the checks | met |
| TR-A23-002 contract suites | read suites and stand-ins: no stand-in calls its provider | met (G-3 for TC-IFC-008) |
| TR-A23-003 integration steps | read the 15 steps | met within its stated limit |
| TR-A23-004 ability to fail | log entry; three spot mutations | **partly** (G-4) |
| the 57 older items | table of the first report; their checks pass again; reviews at the plan gate need a person | as before |

## Goal acceptance (M34, M36)
Supervised; the subgoals' acceptance belongs to the owner.

| Outcome criterion | Result |
|---|---|
| OC-1 OMG examples, same structure | technically pass for all nine ports; **reviewer confirmation open** |
| OC-2 editor and style check, documented deviations | strict mypy and ruff clean on all 13 examples as `.py`; deviations listed; D-4, D-5, D-7 to D-9, D-13 to D-16 unconfirmed; editor highlighting needs a person |
| OC-3 formal part checkable, prose documented, warning | pass for what is read; a second condition under another name is lost (G-1 e) |
| OC-4 Snake model | pass |
| OC-5 file, line, name; no output presented as valid | **fail** (G-1) |
| OC-6 identical, instant, offline | pass on one machine |

Exit criterion: not met (OC-1 confirmation, OC-5; VAL IDs of the goal files, F-7). Stop conditions: no new case found in the A-22 and A-23 log entries.

## Specification vs. code (M42)
I reviewed the commits since the first verification (A-22, T-49, A-23, status commit) and the goal level; not slices 1 to 9 again. T-49 implements REQ-SRD-108 and REQ-SWR-014; nothing in its two source changes is unspecified (the message wording and the decorator cases are logged).

| Direction | Item | Destination |
|---|---|---|
| specified, not done | REQ-DGN-003, REQ-RDR-006, OC-5 (G-1) | Phase 2, 3 |
| done, not specified | skipping unknown members and decorators (G-1); wrong typed defaults accepted; stale output kept (F-14) | Phase 2 |

No requirement is marked `Code review: needed`.

## Quality evidence per characteristic (M32; no `quality.md`)
| Characteristic | Evidence | Result / gap |
|---|---|---|
| Functional suitability | acceptance, integration, pilot checks | G-1, OC-1 confirmation |
| Performance efficiency | one timing | no hard check |
| Compatibility | pinned pilot; podman | docker not tried |
| Interaction capability | messages in the probes name line and element | G-1; no user documentation |
| Reliability | determinism, repeated runs | old output kept on failure |
| Security | models never executed (TC-SYN-002); bandit | gitleaks, pip-audit not run here |
| Maintainability | strict mypy, complexity limit | F-15; `reader/structure.py` 1057 lines |
| Flexibility | – | gap |
| Safety | – | gap, no "not now" written |

## Open deferrals (M26)
None recorded (no `deferred.md`).

## Accepted deviations
None. A person could accept F-9 (local runs for this merge), F-15, G-3. I do not propose accepting G-1: if composite states and extra members are to stay unsupported, they must at least be reported.

## Suggested order
1. Owner decides G-1 (error or warning per place); amendment with scenarios, together with G-2 (a stage for the large acceptance checks).
2. Agent: regression tests first, fix G-1.
3. Owner: SysML review of the ports (OC-1), F-5, F-6, F-7, F-9, F-17.
4. G-3 to G-5, F-10, F-12; then verify the fix commits and re-run the automated checks.

## Notes for Phase 7
- Does a SysML reader accept the renamings and the order of the deviations?
- How often do model authors forget a decorator, and do they run ruff and mypy at all?
- Should a failed run remove an old output file?

## Probes
Probe scripts and logs are in the session scratchpad, which is not durable: `/tmp/claude-1000/s/542598321527/scratchpad/probe/`, `/tmp/claude-1000/s/542598321527/scratchpad/drop/`, `/tmp/claude-1000/s/542598321527/scratchpad/out/`.

## Appendix: matrix per requirement
| Requirement | Status line | Verified by | Test functions | Result |
|---|---|---|---|---|
| REQ-SYN-001 | Approved | TC-SYN-001 | 1 | pass |
| REQ-SYN-002 | Approved | TC-SYN-002 | 1 | pass |
| REQ-SYN-003 | Approved | TC-SYN-003 | 1 | pass |
| REQ-SYN-004 | Approved | TC-SYN-004 | 1 | pass |
| REQ-SYN-005 | Approved | TC-SYN-005 | 2 | pass |
| REQ-SYN-006 | Approved | TC-SYN-006 | 1 | pass |
| REQ-SYN-007 | Approved | TC-SYN-007 | 1 | pass |
| REQ-SYN-008 | Approved | TC-SYN-008 | 1 | pass |
| REQ-SYN-009 | Approved | TC-SYN-009 | 2 | pass |
| REQ-SYN-010 | Approved | TC-SYN-010 | 1 | pass |
| REQ-SYN-011 | Approved | TC-SYN-011 | 1 | pass |
| REQ-SYN-012 | Approved | TC-SRD-014, TC-LIB-013 | 2 | pass |
| REQ-SYN-013 | Approved | TC-SRD-015, TC-LIB-014 | 2 | pass |
| REQ-SYN-014 | Approved | TC-SRD-016, TC-SRD-017, TC-LIB-015 | 3 | pass |
| REQ-SYN-015 | Approved | TC-SRD-018 | 1 | pass |
| REQ-SYN-016 | Approved | TC-SRD-019, TC-LIB-016 | 2 | pass |
| REQ-STR-001 | Approved | TC-STR-001 | 1 | pass |
| REQ-STR-002 | Approved | TC-STR-002 | 2 | pass |
| REQ-STR-003 | Approved | TC-STR-003 | 2 | pass |
| REQ-STR-004 | Approved | TC-STR-004 | 1 | pass |
| REQ-STR-005 | Approved | TC-STR-005 | 2 | pass |
| REQ-STR-006 | Approved | TC-STR-006 | 1 | pass |
| REQ-STR-007 | Approved | TC-STR-007 | 2 | pass |
| REQ-STR-008 | Approved | TC-STR-008 | 2 | pass |
| REQ-STR-009 | Approved | TC-STR-009 | 2 | pass |
| REQ-STR-010 | Approved | TC-STR-010 | 2 | pass |
| REQ-STR-011 | Approved | TC-SWR-017, TC-TRN-004 | 2 | pass |
| REQ-STR-012 | Approved | TC-SWR-018, TC-TRN-004 | 2 | pass |
| REQ-STR-013 | Approved | TC-SWR-019, TC-TRN-004 | 2 | pass |
| REQ-STR-014 | Approved | TC-SWR-020, TC-TRN-004 | 2 | pass |
| REQ-STR-015 | Approved | TC-SWR-021, TC-TRN-004 | 2 | pass |
| REQ-RQT-001 | Approved | TC-RQT-001 | 1 | pass |
| REQ-RQT-002 | Approved | TC-RQT-002 | 2 | pass |
| REQ-RQT-003 | Approved | TC-RQT-003 | 2 | pass |
| REQ-RQT-004 | Approved | TC-RQT-004 | 1 | pass |
| REQ-RQT-005 | Approved | TC-RQT-005 | 2 | pass |
| REQ-BEH-001 | Approved | TC-BEH-001 | 2 | pass |
| REQ-BEH-002 | Approved | TC-BEH-002 | 2 | pass |
| REQ-BEH-003 | Approved | TC-BEH-003 | 2 | pass |
| REQ-BEH-004 | Approved | TC-BEH-004 | 2 | pass |
| REQ-BEH-005 | Approved | TC-BEH-005 | 2 | pass |
| REQ-BEH-006 | Approved | TC-BEH-006 | 2 | pass |
| REQ-DGN-001 | Approved | TC-DGN-001 | 1 | pass |
| REQ-DGN-002 | Approved | TC-DGN-002 | 1 | pass |
| REQ-DGN-003 | Approved | TC-DGN-003 | 1 | **not met** (G-1); named checks pass |
| REQ-DGN-004 | Approved | TC-DGN-004 | 1 | pass |
| REQ-DGN-005 | Approved | TC-DGN-005 | 1 | pass |
| REQ-REP-001 | Approved | TC-REP-001 | 1 | pass |
| REQ-REP-002 | Approved | TC-REP-002 | 1 | pass |
| REQ-REP-003 | Approved | TC-REP-003 | 1 | pass |
| REQ-REP-004 | Approved | TC-REP-004 | 1 | pass |
| REQ-REF-001 | Approved | TC-REF-001 | 1 | pass |
| REQ-REF-002 | Approved | TC-REF-002 | 1 | pass |
| REQ-REF-003 | Approved | TC-REF-003 | 1 | pass |
| REQ-REF-004 | Approved | TC-REF-004 | 3 | pass |
| REQ-REF-005 | Approved | SMOKE-TRN-001 | 1 | pass |
| REQ-REF-006 | Approved | TC-REF-006 (REF as SMOKE-TRN) | 1 | pass |
| REQ-TRN-001 | Approved | TC-TRN-001 | 3 | pass |
| REQ-TRN-002 | Approved | TC-TRN-002 | 5 | pass |
| REQ-TRN-003 | Approved | TC-TRN-003 | 2 | pass |
| REQ-SYN-017 | Draft | TC-SRD-030, TC-LIB-018 | 2 | pass |
| REQ-SYN-018 | Draft | TC-SRD-033 | 1 | pass |
| REQ-SYN-019 | Draft | TC-SRD-031, TC-LIB-019 | 2 | pass |
| REQ-SYN-020 | Draft | TC-SRD-032, TC-LIB-020 | 2 | pass |
| REQ-SYN-021 | Draft | TC-SRD-034, TC-LIB-020 | 2 | pass |
| REQ-SYN-022 | Draft | TC-SRD-035, TC-LIB-020 | 2 | pass |
| REQ-STR-016 | Draft | TC-SWR-024, TC-TRN-005 | 2 | pass |
| REQ-STR-017 | Draft | TC-SWR-027, TC-TRN-005 | 2 | pass |
| REQ-STR-018 | Draft | TC-SWR-026, TC-TRN-005 | 2 | pass |
| REQ-STR-019 | Draft | TC-SWR-028, TC-TRN-005 | 2 | pass |
| REQ-STR-020 | Draft | TC-SWR-029, TC-TRN-005 | 2 | pass |
| REQ-SYN-023 | Draft | TC-SRD-059, TC-SRD-060 | 2 | pass |
| REQ-SYN-024 | Draft | TC-SRD-061 | 1 | pass |
| REQ-SYN-025 | Draft | TC-SRD-062 | 1 | pass |
| REQ-SYN-026 | Draft | TC-SRD-063, TC-SRD-064 | 2 | pass |
| REQ-SYN-027 | Draft | TC-SRD-065, TC-SRD-066 | 2 | pass |
| REQ-SYN-028 | Draft | TC-SRD-067, TC-SRD-068 | 2 | pass |
| REQ-SYN-029 | Draft | TC-SRD-069, TC-SRD-070 | 2 | pass |
| REQ-STR-021 | Draft | TC-SWR-041 | 2 | pass |
| REQ-STR-022 | Draft | TC-SWR-042 | 2 | pass |
| REQ-STR-023 | Draft | TC-SWR-043 | 2 | pass |
| REQ-STR-024 | Draft | TC-SWR-044 | 2 | pass |
| REQ-STR-025 | Draft | TC-SWR-045 | 2 | pass |
| REQ-STR-026 | Draft | TC-SWR-046 | 2 | pass |
| REQ-STR-027 | Draft | TC-SWR-047 | 3 | pass |
| REQ-REF-007 | Draft | TC-REF-007 (REF as SMOKE-TRN) | 1 | pass |
| REQ-SYN-030 | Draft | TC-SRD-071, TC-SRD-072 | 2 | pass |
| REQ-SYN-031 | Draft | TC-SRD-073, TC-SRD-074 | 2 | pass |
| REQ-SYN-032 | Draft | TC-SRD-075, TC-SRD-077 | 2 | pass |
| REQ-SYN-033 | Draft | TC-SRD-076, TC-SRD-077 | 2 | pass |
| REQ-SYN-034 | Draft | TC-SRD-078, TC-SRD-079 | 2 | pass |
| REQ-SYN-035 | Draft | TC-SRD-080, TC-SRD-081 | 2 | pass |
| REQ-SYN-036 | Draft | TC-SRD-082, TC-SRD-083, TC-SRD-085 | 3 | pass |
| REQ-SYN-037 | Draft | TC-SRD-084, TC-SRD-085 | 2 | pass |
| REQ-STR-028 | Draft | TC-SWR-048, TC-SWR-049, TC-TRN-008 | 4 | pass |
| REQ-STR-029 | Draft | TC-SWR-050, TC-TRN-008 | 3 | pass |
| REQ-STR-030 | Draft | TC-SWR-051, TC-TRN-008 | 3 | pass |
| REQ-STR-031 | Draft | TC-SWR-053, TC-TRN-008 | 3 | pass |
| REQ-STR-032 | Draft | TC-SWR-054, TC-TRN-008 | 3 | pass |
| REQ-STR-033 | Draft | TC-SWR-052, TC-TRN-008 | 3 | pass |
| REQ-STR-034 | Draft | TC-SWR-055, TC-TRN-008 | 3 | pass |
| REQ-REF-008 | Draft | TC-REF-008 (REF as SMOKE-TRN) | 1 | pass |
| REQ-SYN-038 | Draft | TC-SRD-100, TC-SRD-101 | 2 | pass |
| REQ-SYN-039 | Draft | TC-SRD-102, TC-SRD-103 | 2 | pass |
| REQ-SYN-040 | Draft | TC-SRD-104, TC-SRD-105 | 2 | pass |
| REQ-SYN-041 | Draft | TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-111 | 4 | pass |
| REQ-SYN-042 | Draft | TC-SRD-109, TC-SRD-110 | 2 | pass |
| REQ-STR-035 | Draft | TC-SWR-061, TC-TRN-009 | 2 | pass |
| REQ-STR-036 | Draft | TC-SWR-062, TC-TRN-009 | 2 | pass |
| REQ-STR-037 | Draft | TC-SWR-063, TC-TRN-009 | 2 | pass |
| REQ-STR-038 | Draft | TC-SWR-064, TC-SWR-065, TC-TRN-009 | 3 | pass |
| REQ-STR-039 | Draft | TC-SWR-066, TC-TRN-009 | 2 | pass |
| REQ-STR-040 | Draft | TC-SWR-067, TC-TRN-009 | 2 | pass |
| REQ-REF-009 | Draft | TC-REF-009 (REF as SMOKE-TRN) | 1 | pass |
| REQ-REF-010 | Approved | TC-REF-010 | 3 | pass; review by a person open (TR-A22-001) |
| REQ-LIB-001 | Draft | TC-LIB-001 | 1 | pass |
| REQ-LIB-002 | Draft | TC-LIB-002 | 1 | pass |
| REQ-LIB-003 | Draft | TC-LIB-003 | 1 | pass |
| REQ-LIB-004 | Draft | TC-LIB-004 | 1 | pass |
| REQ-LIB-005 | Draft | TC-LIB-005 | 1 | pass |
| REQ-LIB-006 | Draft | TC-LIB-006 | 1 | pass |
| REQ-LIB-007 | Draft | TC-LIB-007 | 1 | pass |
| REQ-LIB-008 | Draft | TC-LIB-008 | 1 | pass |
| REQ-LIB-009 | Draft | TC-LIB-009 | 1 | pass |
| REQ-LIB-010 | Draft | TC-LIB-010 | 1 | pass |
| REQ-LIB-011 | Draft | TC-LIB-011 | 1 | pass |
| REQ-LIB-012 | Draft | TC-LIB-012 | 1 | pass |
| REQ-LIB-013 | Draft | TC-LIB-013 | 1 | pass |
| REQ-LIB-014 | Draft | TC-LIB-014 | 1 | pass |
| REQ-LIB-015 | Draft | TC-LIB-015 | 1 | pass |
| REQ-LIB-016 | Draft | TC-LIB-016 | 1 | pass |
| REQ-LIB-017 | Draft | TC-LIB-017 | 1 | pass |
| REQ-LIB-018 | Draft | TC-LIB-018 | 1 | pass |
| REQ-LIB-019 | Draft | TC-LIB-019 | 1 | pass |
| REQ-LIB-020 | Draft | TC-LIB-020 | 1 | pass |
| REQ-LIB-021 | Draft | TC-LIB-021 | 1 | pass |
| REQ-LIB-022 | Approved | TC-LIB-022 | 1 | pass |
| REQ-LIB-023 | Approved | TC-LIB-023 | 1 | pass |
| REQ-LIB-024 | Approved | TC-LIB-024 | 1 | pass |
| REQ-LIB-025 | Draft | TC-LIB-025 | 1 | pass |
| REQ-LIB-026 | Draft | TC-LIB-026 | 1 | pass |
| REQ-LIB-027 | Draft | TC-LIB-027 | 1 | pass |
| REQ-LIB-028 | Draft | TC-LIB-028 | 1 | pass |
| REQ-LIB-029 | Draft | TC-LIB-029 | 1 | pass |
| REQ-LIB-030 | Draft | TC-LIB-030 | 1 | pass |
| REQ-LIB-031 | Draft | TC-LIB-031 | 1 | pass |
| REQ-LIB-032 | Draft | TC-LIB-032 | 2 | pass |
| REQ-LIB-033 | Draft | TC-LIB-033 | 1 | pass |
| REQ-LIB-034 | Draft | TC-LIB-034 | 2 | pass |
| REQ-LIB-035 | Draft | TC-LIB-035 | 1 | pass |
| IF-001 | Approved | TC-IFC-001 | 2 | pass |
| REQ-SRD-001 | Approved | TC-SRD-001 | 1 | pass |
| REQ-SRD-002 | Approved | TC-SRD-002 | 1 | pass |
| REQ-SRD-003 | Approved | TC-SRD-003 | 1 | pass |
| REQ-SRD-004 | Approved | TC-SRD-004, TC-SRD-046 | 2 | pass |
| REQ-SRD-005 | Approved | TC-SRD-005 | 1 | pass |
| REQ-SRD-006 | Approved | TC-SRD-006 | 1 | pass |
| REQ-SRD-007 | Approved | TC-SRD-007 | 1 | pass |
| REQ-SRD-008 | Approved | TC-SRD-008 | 1 | pass |
| REQ-SRD-009 | Approved | TC-SRD-009 | 1 | pass |
| REQ-SRD-010 | Approved | TC-SRD-010 | 1 | pass |
| REQ-SRD-011 | Approved | TC-SRD-011 | 1 | pass |
| REQ-SRD-012 | Approved | TC-SRD-012 | 1 | pass |
| REQ-SRD-013 | Approved | TC-SRD-013 | 1 | pass |
| REQ-SRD-014 | Approved | TC-SRD-014 | 1 | pass |
| REQ-SRD-015 | Approved | TC-SRD-015 | 1 | pass |
| REQ-SRD-016 | Approved | TC-SRD-016 | 1 | pass |
| REQ-SRD-017 | Approved | TC-SRD-017 | 1 | pass |
| REQ-SRD-018 | Approved | TC-SRD-018, TC-SRD-024 | 2 | pass |
| REQ-SRD-019 | Approved | TC-SRD-019 | 1 | pass |
| REQ-SRD-020 | Approved | TC-SRD-020, TC-SRD-023 | 4 | pass |
| REQ-SRD-021 | Approved | TC-SRD-021 | 1 | pass |
| REQ-SRD-022 | Approved | TC-SRD-022 | 1 | pass |
| REQ-SRD-023 | Approved | TC-SRD-024 | 2 | pass |
| REQ-SRD-024 | Approved | TC-SRD-025 | 3 | pass |
| REQ-SRD-025 | Approved | TC-SRD-026 | 2 | pass |
| REQ-SRD-026 | Approved | TC-SRD-027 | 2 | pass |
| REQ-SRD-027 | Approved | TC-SRD-028 | 2 | pass |
| REQ-SRD-028 | Approved | TC-SRD-029 | 2 | pass |
| REQ-SRD-029 | Approved | TC-SRD-030 | 1 | pass |
| REQ-SRD-030 | Approved | TC-SRD-030 | 1 | pass |
| REQ-SRD-031 | Approved | TC-SRD-031, TC-SRD-042, TC-SRD-043 | 3 | pass |
| REQ-SRD-032 | Approved | TC-SRD-032, TC-SRD-045 | 2 | pass |
| REQ-SRD-033 | Approved | TC-SRD-033 | 1 | pass |
| REQ-SRD-034 | Approved | TC-SRD-034 | 1 | pass |
| REQ-SRD-035 | Approved | TC-SRD-035 | 1 | pass |
| REQ-SRD-036 | Approved | TC-SRD-036 | 1 | pass |
| REQ-SRD-037 | Approved | TC-SRD-037 | 1 | pass |
| REQ-SRD-038 | Approved | TC-SRD-038, TC-SRD-044 | 2 | pass |
| REQ-SRD-039 | Approved | TC-SRD-039 | 1 | pass |
| REQ-SRD-040 | Approved | TC-SRD-040 | 1 | pass |
| REQ-SRD-041 | Approved | TC-SRD-041 | 1 | pass |
| REQ-SRD-059 | Draft | TC-SRD-059 | 3 | pass |
| REQ-SRD-060 | Draft | TC-SRD-060 | 2 | pass |
| REQ-SRD-061 | Draft | TC-SRD-061 | 3 | pass |
| REQ-SRD-062 | Draft | TC-SRD-062 | 1 | pass |
| REQ-SRD-063 | Draft | TC-SRD-063 | 1 | pass |
| REQ-SRD-064 | Draft | TC-SRD-064 | 2 | pass |
| REQ-SRD-065 | Draft | TC-SRD-065 | 1 | pass |
| REQ-SRD-066 | Draft | TC-SRD-066 | 4 | pass |
| REQ-SRD-067 | Draft | TC-SRD-067 | 1 | pass |
| REQ-SRD-068 | Draft | TC-SRD-068 | 1 | pass |
| REQ-SRD-069 | Draft | TC-SRD-069 | 1 | pass |
| REQ-SRD-070 | Draft | TC-SRD-070 | 1 | pass |
| REQ-SRD-071 | Draft | TC-SRD-071 | 1 | pass |
| REQ-SRD-072 | Draft | TC-SRD-072 | 2 | pass |
| REQ-SRD-073 | Draft | TC-SRD-073, TC-SRD-093 | 3 | pass |
| REQ-SRD-074 | Draft | TC-SRD-074 | 1 | pass |
| REQ-SRD-075 | Draft | TC-SRD-075 | 1 | pass |
| REQ-SRD-076 | Draft | TC-SRD-076 | 1 | pass |
| REQ-SRD-077 | Draft | TC-SRD-077, TC-SRD-089 | 2 | pass |
| REQ-SRD-078 | Draft | TC-SRD-078, TC-SRD-094 | 3 | pass |
| REQ-SRD-079 | Draft | TC-SRD-079, TC-SRD-088, TC-SRD-098 | 3 | pass |
| REQ-SRD-080 | Draft | TC-SRD-080, TC-SRD-099 | 3 | pass |
| REQ-SRD-081 | Draft | TC-SRD-081 | 1 | pass |
| REQ-SRD-082 | Draft | TC-SRD-082 | 1 | pass |
| REQ-SRD-083 | Draft | TC-SRD-083 | 1 | pass |
| REQ-SRD-084 | Draft | TC-SRD-084 | 1 | pass |
| REQ-SRD-085 | Draft | TC-SRD-085 | 1 | pass |
| REQ-SRD-086 | Draft | TC-SRD-086 | 1 | pass |
| REQ-SRD-087 | Draft | TC-SRD-087 | 2 | pass |
| REQ-SRD-088 | Draft | TC-SRD-088 | 1 | pass |
| REQ-SRD-089 | Draft | TC-SRD-095 | 1 | pass |
| REQ-SRD-090 | Draft | TC-SRD-096 | 1 | pass |
| REQ-SRD-091 | Draft | TC-SRD-091 | 1 | pass |
| REQ-SRD-092 | Draft | TC-SRD-090 | 1 | pass |
| REQ-SRD-093 | Draft | TC-SRD-097 | 1 | pass |
| REQ-SRD-094 | Draft | TC-SRD-092 | 1 | pass |
| REQ-SRD-095 | Draft | TC-SRD-100 | 1 | pass |
| REQ-SRD-096 | Draft | TC-SRD-101 | 1 | pass |
| REQ-SRD-097 | Draft | TC-SRD-102 | 1 | pass |
| REQ-SRD-098 | Draft | TC-SRD-103 | 1 | pass |
| REQ-SRD-099 | Draft | TC-SRD-104 | 1 | pass |
| REQ-SRD-100 | Draft | TC-SRD-105 | 1 | pass |
| REQ-SRD-101 | Draft | TC-SRD-106 | 1 | pass |
| REQ-SRD-102 | Draft | TC-SRD-107 | 1 | pass |
| REQ-SRD-103 | Draft | TC-SRD-108 | 1 | pass |
| REQ-SRD-104 | Draft | TC-SRD-109 | 1 | pass |
| REQ-SRD-105 | Draft | TC-SRD-110 | 1 | pass |
| REQ-SRD-106 | Draft | TC-SRD-111 | 1 | pass |
| REQ-SRD-107 | Draft | TC-SRD-112 | 1 | pass |
| REQ-SRD-108 | Approved | TC-SRD-113, TC-TRN-010 | 3 | pass |
| REQ-RQR-001 | Draft | TC-RQR-001, TC-RQR-031 | 4 | pass |
| REQ-RQR-002 | Draft | TC-RQR-002 | 1 | pass |
| REQ-RQR-003 | Draft | TC-RQR-003 | 2 | pass |
| REQ-RQR-004 | Draft | TC-RQR-004 | 1 | pass |
| REQ-RQR-005 | Draft | TC-RQR-005 | 1 | pass |
| REQ-RQR-006 | Draft | TC-RQR-006 | 1 | pass |
| REQ-RQR-007 | Draft | TC-RQR-007 | 1 | pass |
| REQ-RQR-008 | Draft | TC-RQR-008 | 1 | pass |
| REQ-RQR-009 | Draft | TC-RQR-009 | 1 | pass |
| REQ-RQR-010 | Draft | TC-RQR-010 | 1 | pass |
| REQ-RQR-011 | Draft | TC-RQR-011 | 1 | pass |
| REQ-RQR-012 | Draft | TC-RQR-012 | 1 | pass |
| REQ-RQR-013 | Draft | TC-RQR-013 | 1 | pass |
| REQ-RQR-014 | Draft | TC-RQR-014 | 1 | pass |
| REQ-RQR-015 | Draft | TC-RQR-015 | 1 | pass |
| REQ-RQR-016 | Draft | TC-RQR-016 | 1 | pass |
| REQ-RQR-017 | Draft | TC-RQR-017, TC-RQR-030 | 2 | pass |
| REQ-RQR-018 | Draft | TC-RQR-018 | 1 | pass |
| REQ-RQR-019 | Draft | TC-RQR-019 | 1 | pass |
| REQ-RQR-020 | Draft | TC-RQR-020 | 1 | pass |
| REQ-RQR-021 | Draft | TC-RQR-021 | 1 | pass |
| REQ-RQR-022 | Draft | TC-RQR-022 | 1 | pass |
| REQ-RQR-023 | Draft | TC-RQR-023 | 1 | pass |
| REQ-RQR-024 | Draft | TC-RQR-024 | 1 | pass |
| REQ-RQR-025 | Draft | TC-RQR-025 | 1 | pass |
| REQ-RQR-026 | Draft | TC-RQR-026, TC-RQR-031 | 3 | pass |
| REQ-RQR-027 | Draft | TC-RQR-027 | 1 | pass |
| REQ-RQR-028 | Draft | TC-RQR-028 | 2 | pass |
| REQ-RQR-029 | Draft | TC-RQR-029 | 1 | pass |
| REQ-SRD-047 | Approved | TC-SRD-047 | 1 | pass |
| REQ-SRD-048 | Approved | TC-SRD-048, TC-SRD-058 | 3 | pass |
| REQ-SRD-049 | Approved | TC-SRD-049 | 1 | pass |
| REQ-SRD-050 | Approved | TC-SRD-050 | 1 | pass |
| REQ-SRD-051 | Approved | TC-SRD-051 | 1 | pass |
| REQ-SRD-052 | Approved | TC-SRD-052 | 1 | pass |
| REQ-SRD-053 | Approved | TC-SRD-053 | 1 | pass |
| REQ-SRD-054 | Approved | TC-SRD-054 | 1 | pass |
| REQ-SRD-055 | Approved | TC-SRD-055 | 1 | pass |
| REQ-SRD-056 | Approved | TC-SRD-056 | 1 | pass |
| REQ-SRD-057 | Approved | TC-SRD-057 | 1 | pass |
| REQ-SRD-058 | Approved | TC-SRD-058 | 2 | pass |
| REQ-RDR-001 | Draft | TC-RDR-001 | 1 | pass |
| REQ-RDR-002 | Draft | TC-RDR-002 | 1 | pass |
| REQ-RDR-003 | Draft | TC-RDR-003 | 1 | pass |
| REQ-RDR-004 | Draft | TC-RDR-004 | 1 | pass |
| REQ-RDR-005 | Draft | TC-RDR-005 | 1 | pass |
| REQ-RDR-006 | Draft | TC-RDR-006 | 4 | **not met** (G-1); named checks pass |
| IF-002 | Approved | TC-IFC-002 | 6 | pass |
| REQ-RDR-007 | Draft | TC-RDR-007 | 1 | pass |
| REQ-RDR-008 | Draft | TC-RDR-008 | 1 | pass |
| REQ-RDR-009 | Draft | TC-RDR-009 | 4 | pass |
| REQ-RDR-010 | Draft | TC-RDR-010 | 2 | pass |
| IF-006 | Approved | TC-IFC-006 | 4 | pass |
| REQ-RDR-011 | Draft | TC-RDR-011 | 3 | pass |
| REQ-RDR-012 | Draft | TC-RDR-012 | 3 | pass |
| REQ-RDR-013 | Approved | TC-RDR-013 | 3 | pass |
| REQ-RDR-014 | Draft | TC-RDR-014 | 3 | pass |
| REQ-RDR-015 | Draft | TC-RDR-015 | 4 | pass |
| REQ-RDR-016 | Draft | TC-RDR-016 | 4 | pass |
| IF-007 | Approved | TC-IFC-007 | 4 | pass |
| REQ-SWR-001 | Approved | TC-SWR-001 | 1 | pass |
| REQ-SWR-002 | Approved | TC-SWR-002 | 1 | pass |
| REQ-SWR-003 | Approved | TC-SWR-003 | 1 | pass |
| REQ-SWR-004 | Approved | TC-SWR-004 | 1 | pass |
| REQ-SWR-005 | Approved | TC-SWR-005 | 1 | pass |
| REQ-SWR-006 | Approved | TC-SWR-006 | 1 | pass |
| REQ-SWR-007 | Approved | TC-SWR-007 | 1 | pass |
| REQ-SWR-008 | Approved | TC-SWR-008, TC-SWR-023 | 4 | pass |
| REQ-SWR-009 | Approved | TC-SWR-009 | 1 | pass |
| REQ-SWR-010 | Approved | TC-SWR-010 | 1 | pass |
| REQ-SWR-011 | Approved | TC-SWR-011 | 1 | pass |
| REQ-SWR-012 | Approved | TC-SWR-012, TC-SWR-033 | 3 | pass |
| REQ-SWR-013 | Approved | TC-SWR-013 | 2 | pass |
| REQ-SWR-014 | Approved | TC-SWR-014 | 1 | pass |
| REQ-SWR-015 | Approved | TC-SWR-015 | 3 | pass |
| REQ-SWR-016 | Approved | TC-SWR-017 | 1 | pass |
| REQ-SWR-017 | Approved | TC-SWR-018 | 1 | pass |
| REQ-SWR-018 | Approved | TC-SWR-019 | 1 | pass |
| REQ-SWR-019 | Approved | TC-SWR-020, TC-SWR-023 | 2 | pass |
| REQ-SWR-020 | Approved | TC-SWR-021 | 1 | pass |
| REQ-SWR-021 | Approved | TC-SWR-022 | 1 | pass |
| REQ-SWR-022 | Approved | TC-SWR-024 | 1 | pass |
| REQ-SWR-023 | Approved | TC-SWR-025 | 1 | pass |
| REQ-SWR-024 | Approved | TC-SWR-026 | 1 | pass |
| REQ-SWR-025 | Approved | TC-SWR-027 | 1 | pass |
| REQ-SWR-026 | Approved | TC-SWR-028 | 1 | pass |
| REQ-SWR-027 | Approved | TC-SWR-029 | 1 | pass |
| REQ-SWR-028 | Approved | TC-SWR-030 | 1 | pass |
| REQ-SWR-029 | Approved | TC-SWR-031, TC-SWR-032 | 2 | pass |
| REQ-SWR-037 | Draft | TC-SWR-041 | 1 | pass |
| REQ-SWR-038 | Draft | TC-SWR-042 | 1 | pass |
| REQ-SWR-039 | Draft | TC-SWR-043 | 1 | pass |
| REQ-SWR-040 | Draft | TC-SWR-044 | 1 | pass |
| REQ-SWR-041 | Draft | TC-SWR-045 | 2 | pass |
| REQ-SWR-042 | Draft | TC-SWR-046 | 2 | pass |
| REQ-SWR-043 | Draft | TC-SWR-047 | 1 | pass |
| REQ-SWR-044 | Draft | TC-SWR-048 | 1 | pass |
| REQ-SWR-045 | Draft | TC-SWR-049 | 1 | pass |
| REQ-SWR-046 | Draft | TC-SWR-050 | 1 | pass |
| REQ-SWR-047 | Draft | TC-SWR-051, TC-SWR-058 | 2 | pass |
| REQ-SWR-048 | Draft | TC-SWR-052 | 1 | pass |
| REQ-SWR-049 | Draft | TC-SWR-053, TC-SWR-060 | 3 | pass |
| REQ-SWR-050 | Draft | TC-SWR-054, TC-SWR-058 | 2 | pass |
| REQ-SWR-051 | Draft | TC-SWR-055 | 1 | pass |
| REQ-SWR-052 | Draft | TC-SWR-056 | 1 | pass |
| REQ-SWR-053 | Draft | TC-SWR-057 | 1 | pass |
| REQ-SWR-054 | Draft | TC-SWR-059 | 1 | pass |
| REQ-SWR-055 | Draft | TC-SWR-061 | 1 | pass |
| REQ-SWR-056 | Draft | TC-SWR-062 | 1 | pass |
| REQ-SWR-057 | Draft | TC-SWR-063 | 1 | pass |
| REQ-SWR-058 | Draft | TC-SWR-064 | 1 | pass |
| REQ-SWR-059 | Draft | TC-SWR-065 | 1 | pass |
| REQ-SWR-060 | Draft | TC-SWR-066 | 1 | pass |
| REQ-SWR-061 | Draft | TC-SWR-067 | 1 | pass |
| REQ-SWR-062 | Draft | TC-SWR-068 | 1 | pass |
| IF-008 | Approved | TC-IFC-008 | 5 | pass |
| REQ-RQW-001 | Draft | TC-RQW-001 | 1 | pass |
| REQ-RQW-002 | Draft | TC-RQW-002 | 1 | pass |
| REQ-RQW-003 | Draft | TC-RQW-003 | 1 | pass |
| REQ-RQW-004 | Draft | TC-RQW-004 | 1 | pass |
| REQ-RQW-005 | Draft | TC-RQW-005 | 1 | pass |
| REQ-RQW-006 | Draft | TC-RQW-006 | 1 | pass |
| REQ-RQW-007 | Draft | TC-RQW-007 | 1 | pass |
| REQ-RQW-008 | Draft | TC-RQW-008 | 1 | pass |
| REQ-RQW-009 | Draft | TC-RQW-009 | 1 | pass |
| REQ-RQW-010 | Draft | TC-RQW-010 | 1 | pass |
| REQ-RQW-011 | Draft | TC-RQW-011 | 1 | pass |
| REQ-RQW-012 | Draft | TC-RQW-012 | 1 | pass |
| REQ-RQW-013 | Draft | TC-RQW-013 | 1 | pass |
| REQ-RQW-014 | Draft | TC-RQW-014 | 1 | pass |
| REQ-RQW-015 | Draft | TC-RQW-015 | 2 | pass |
| REQ-SWR-030 | Approved | TC-SWR-034 | 1 | pass |
| REQ-SWR-031 | Approved | TC-SWR-035 | 1 | pass |
| REQ-SWR-032 | Approved | TC-SWR-036 | 1 | pass |
| REQ-SWR-033 | Approved | TC-SWR-037 | 1 | pass |
| REQ-SWR-034 | Approved | TC-SWR-038 | 1 | pass |
| REQ-SWR-035 | Approved | TC-SWR-039 | 1 | pass |
| REQ-SWR-036 | Approved | TC-SWR-040 | 3 | pass |
| REQ-WRT-001 | Draft | TC-WRT-001 | 1 | pass |
| REQ-WRT-002 | Draft | TC-WRT-002 | 1 | pass |
| REQ-WRT-003 | Draft | TC-WRT-003 | 2 | pass |
| REQ-WRT-004 | Draft | TC-WRT-004 | 1 | pass |
| REQ-WRT-005 | Draft | TC-WRT-005 | 2 | pass |
| REQ-WRT-006 | Draft | TC-WRT-006 | 2 | pass |
| REQ-WRT-007 | Draft | TC-WRT-007 | 2 | pass |
| REQ-WRT-008 | Approved | TC-WRT-008 | 2 | pass |
| REQ-WRT-009 | Draft | TC-WRT-009 | 2 | pass |
| REQ-WRT-010 | Draft | TC-WRT-010 | 2 | pass |
| REQ-WRT-011 | Draft | TC-WRT-011 | 2 | pass |
| IF-003 | Approved | TC-IFC-003 | 6 | pass |
| REQ-DIA-001 | Draft | TC-DIA-001 | 1 | pass |
| REQ-DIA-002 | Draft | TC-DIA-002 | 1 | pass |
| REQ-DIA-003 | Draft | TC-DIA-003 | 1 | pass |
| REQ-DIA-004 | Draft | TC-DIA-004 | 1 | pass |
| REQ-DIA-005 | Draft | TC-DIA-005 | 1 | pass |
| REQ-DIA-006 | Draft | TC-DIA-006 | 1 | pass |
| REQ-DIA-007 | Draft | TC-DIA-007 | 1 | pass |
| IF-004 | Approved | TC-IFC-004 | 2 | pass |
| REQ-CHK-001 | Draft | TC-CHK-001 | 5 | pass |
| REQ-CHK-002 | Draft | TC-CHK-002 | 2 | pass |
| REQ-CHK-003 | Draft | TC-CHK-003 | 1 | pass |
| REQ-CHK-004 | Draft | TC-CHK-004 | 5 | pass |
| REQ-CHK-005 | Draft | TC-CHK-005 | 1 | pass |
| REQ-CHK-006 | Draft | TC-CHK-006 | 1 | pass |
| REQ-CHK-007 | Draft | TC-CHK-007 | 1 | pass |
| REQ-CHK-008 | Draft | TC-CHK-008 | 3 | pass |
| REQ-CHK-009 | Draft | TC-CHK-009 | 1 | pass |
| REQ-CHK-010 | Draft | TC-CHK-010 | 1 | pass |
| REQ-CHK-011 | Draft | TC-CHK-011 | 1 | pass |
| IF-005 | Approved | TC-IFC-005 | 3 | pass |
| REQ-ENV-001 | Draft | TC-ENV-001 | 2 | pass |
| REQ-ENV-002 | Draft | TC-ENV-002 | 1 | pass |
| REQ-ENV-003 | Draft | TC-ENV-003 | 1 | pass |
| REQ-ENV-004 | Draft | TC-ENV-004 | 1 | pass |
| REQ-ENV-005 | Draft | TC-ENV-005 | 2 | pass |
| REQ-ENV-006 | Draft | TC-ENV-006 | 1 | pass |
| REQ-ENV-007 | Draft | TC-ENV-007 | 1 | pass |
| REQ-ENV-008 | Draft | TC-ENV-008 | 1 | pass |
