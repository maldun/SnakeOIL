# Verification evidence: G-BEHAVIOR.DEMAND (mechanical part)

Collected 2026-12-24 by Claude (Sonnet 5.6), a session that did not write the code or its tests. **No verdict here:** a fresh Opus session judges and drafts the report. Code, tests and protected material were not changed; nothing is committed.

- Commit verified: `7e6107c` (`goal/behavior.demand`); plan baseline: tag `plan-baseline-behavior.demand` = `cfe53a2`.
- Clean environment: fresh clone, new Python 3.12 venv from `requirements-dev.lock` with `--require-hashes`; `third_party/{pilot,omg-examples,omg-ports,tla}` linked from the main tree. **Local run, not CI** (there is no CI), so it is not merge evidence for `merge_gate.py`.
- The stage log and check outputs were written to the job's temporary folder; they are not kept in the repository.

## 1. Stages (`run_stages.py --stages stages.yaml --keep-going`)

All 15 steps pass, tree clean, no skipped test reported.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types (mypy strict, 73 files), pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 608, accept 839, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

Wall time 14 min 50 s. Another job ran the same stages on its own clone at the same time, so step durations are not representative.

## 2. Protected material and frozen requirements

- `git diff plan-baseline-behavior.demand..HEAD` over the protected paths, `contracts`, the lock and the check configurations: **one line**, `decomposition.yaml` (`reader/demand.py` listed under node N-2.2). Staged in `staging/demand-borders/`, planned in T-52, installed by maldun per the log. It has **no `A-nn` amendment** (open point P-1).
- Requirement files, `test-spec.md`, the SysML files, `binding-map.md`, TLS and HLS: unchanged since the baseline.
- Tags: `plan-baseline-behavior.demand` is a lightweight tag (not signed, local).
- Plan phase (`b63f62e..cfe53a2`): protected changes are the new demand tests, TR-DEM-001 to 005, IF-006 v2 and edits of the older checks listed in `test-spec.md`, "Checks that change". One test function was removed or renamed (`test_tc_srd_134_a_helper_stays_silent`), matching that table's row for TC-SRD-134.
- Frozen table of the goal: empty (frozen later by maldun's decision of 2026-12-23), so `goal_check` has nothing to compare.
- Amendments A-67 to A-74: `review-log.md` records maldun's signature ("recorded by agent") for the items. **A-72 and A-73 still carry `Status: In review`** in their files although their texts are applied (P-2).
- Review fingerprints (`req_review.py status`): several goal requirements show as changed since approval. For DGN-022, RQR-036, 046 to 053, 055, 056 the difference from the approved version is only `Status`, `History` or `Binding` lines. For DGN-023, DGN-024, RQR-054, 058, 059 no committed version matches the approved fingerprint; the `Text` of DGN-023/024 and RQR-058/059 equals the A-74 text (RQR-054 not compared) (P-3).
- Agent configuration: `agent_config_diff.py` reports no change.
- Refactoring check: `refactor_check.py` **1 error, 1 warning** on `21ea724` (`refactor:` commit that adds `tests/unit/test_demand_writing.py`; no `Kind:` line) (P-4).

## 3. Test requirements

| TR | Source | Applies to | How checked | Met |
|---|---|---|---|---|
| TR-DEM-001 expected results by hand | product | SYN, RQT, IFC, RQR-057 checks | Inspection: literal expected blocks; the file headers say by hand. Provenance cannot be proven mechanically | appears met |
| TR-DEM-002 kind, line, name, effect, counter-case | product | DGN, SYN-062, RQR-055, RQW-024 | Inspection (sample: helper `one_error`, DGN-008, 009, 017, RQR-055, RQW-024) | met in the sample |
| TR-DEM-003 checks can fail | product | 34 checks | Re-run against `src` of `b63f62e`: 62 fail, 2 pass, and the contract and writer files fail at import. TC-LIB-039 passes there and fails with a planted `__getattr__` on `Part`; the other pass is TC-RQR-032, not in the list | met (see P-5) |
| TR-DEM-004 pilot checks | product | TC-RQT-008, TC-WRT-015 | Pinned release, ACCEPTED without warning, rejection of a bound value. **The tests are marked `large` and run at stage 4; the TR says stage 3** (P-6) | partly |
| TR-DEM-005 usual tools | product | TC-LIB-038, 039 | Inspection: locked versions asserted, project `ruff.toml`, `src` via `MYPYPATH`, member and both lines asserted | met |

The older test requirements were not re-checked one by one; their checks ran green in the stages. No catalog is adopted by TR-DEM.

## 4. Outcome criteria

| Outcome | Evidence | Result |
|---|---|---|
| OC-1 short and long form | TC-SYN-043, 044 | pass |
| OC-2 conditions with cases | TC-SYN-047, TC-RQT-006 | pass |
| OC-3 version, accepted by other tools | TC-SYN-046, TC-RQT-008 (pilot) | pass |
| OC-4 typical mistakes reported | TC-DGN checks | pass (but see P-10, P-11) |
| OC-5 misspelling found by editor tools | TC-LIB-039 | pass |
| OC-6 examples unchanged | 19 `examples/**/*.pyoil` with `src` of `b63f62e` and of HEAD: SysML identical; one new warning on `overlay_sensors/sensors.pyoil` ("'build' has no mark and is left out") | pass for the text (P-7) |
| OC-7 helpers reported | TC-SYN-062, TC-DGN-020 | pass |

The goal has no `VAL-nnn` although `goal.md` says "to be set in Plan" (P-8).

## 5. Specification checks (`check.py`, `trace_check.py`, `goal_check.py`, `binding_check.py`)

Summaries were compared between the baseline and HEAD: the counts are the same, so **Implement added no finding**. Several findings do concern this goal's plan.

| Check | Result at HEAD | Note |
|---|---|---|
| lint (requirements) | 0 errors, 85 warnings | |
| quality | pass | |
| binding | 0 errors; 130 of 540 fixed (24 %) | |
| behavior | 0 errors, 12 warnings | |
| prototype_tests | 0 errors, 517 warnings | |
| traceability | 6 errors, 36 warnings | the errors are markers in `tests/unit/test_overlay_round05/06.py` (not this goal) |
| graph | 35 errors | G7 "no verification" for older SYN, WRT and CHK items |
| decomposition | 20 errors | **all are this goal's DGN and SYN requirements**: neither refined in a child of N-0 nor `Whole-node:` (P-9) |
| mirror | 1 error | `specification.sysml` is stale (TC-RQR-032 scenario changed in Plan) (P-9) |
| goals | 2068 errors, 43 warnings | 2049 are GL5 (frozen later, accepted by note); others GL1, GL2, GL3, GL10 of other goals; GL4: DEMAND has not agreed to the split; GL11: large scope |
| spec_levels | fails | PT3, PT6 in the prototype records |
| test_docs | 109 errors, 35 warnings | none in the demand test files |
| sysml (full parse) | 0 errors on one file, see section 9 | timed out after 300 s inside `check.py` |

Status fields: REQ-SRD-128 to 130, REQ-RDR-018, REQ-RQW-016 to 024 and REQ-WRT-015 are **`Status: Draft`** in their files although `review-log.md` records their approval; the demand cases in `test-spec.md` also say Draft (P-2). No `deferred.md` exists: no open deferral.

## 6. Architecture, static and security checks

- Node borders: pass. `demand.py` is a second module of the part RequirementReader, listed in `decomposition.yaml`. `architecture.sysml` is unchanged and names the model only as IF-006.
- IF-006 v2 and `snakeoil.model`: the contract tests (TC-IFC-006, 009, integration) pass.
- ruff (with `S`), mypy, pyright, ty, complexity 8, constants: pass (section 1).
- vulture: **dead code `_single_return`** in `reader/requirements.py`; it was used at `b63f62e` and lost its caller with the merged prototype (P-12).
- jscpd 5.4.3: one clone of 12 lines in `reader/requirements.py` (0.11 %).
- bandit 1.9.4 `-ll`: 5 medium, 0 high, none in files changed since the baseline (`overlay/rules.py:166`, `overlay/run.py:207`, `refcheck/constants.py:25`, `refcheck/fetch.py:41`, `tools/no_skips.py:32`); ruff `S` passes on them.
- semgrep 1.190.0 (`p/python`, `p/owasp-top-ten`, metrics off; newest version, not pinned): 3 findings in `tools/` (SHA-1 with `usedforsecurity=False`, XML parse of pytest's own report), none in the changed code.
- pip-audit 2.10.1: no known vulnerability. Lock file unchanged. `make_sbom.py --check`: up to date.
- Secrets: **gitleaks is not installed, so no secrets scan was run**; a keyword search of the added lines since the baseline found nothing (P-13).
- Hostile input: empty file exit 0; random bytes exit 2 with a message; 5000 requirements exit 0; a 5000-term value expression exit 2 "too large or too deeply nested".
- Documentation: `README.md` and `docs/` do not mention the demand forms or `unsafe` (P-14).
- Current-state deployment: `deployment/current-state.md` still describes G-MVP, although the plan asks for a refresh after every task (`prototype/status.md` was updated) (P-14).

## 7. Code against specification (probes on HEAD)

| Input | Observed | Specification |
|---|---|---|
| value given twice in one class (`x = 1` / `x = 2`, also with another type) | exit 0, two `attribute x`; the pilot says ACCEPTED with 2 warnings "Duplicate of other owned member name" | no requirement; TR-DEM-004 counts only acceptance without warnings (P-10) |
| `@x.requirement(id="R1")` on a function | exit 0, **no output and no message** | RQR-029 covers classes only; DGN-020 covers functions that take no part (P-11). Same at the baseline |
| function with `@requirement(id="R1", foo=1)`, or a second `@requirement`, `@unsafe` or `@abstract` beside it | exit 0, the extra is silently ignored | classes get errors; functions are not covered (P-11). Same at the baseline |
| `x = +5`, `x = 7 // 2` (and `2 ** 10` in TC-DGN-022) | "not a constant" | DGN-022/SYN-063 say "constant expression" without naming the operators (P-15) |
| two bad values in one requirement | only the first is reported | known from T-53; no requirement says all (P-16) |
| loop inside `if` and no final `return True` | reports the missing return, not the loop | DGN-008 and DGN-009 both apply; only one is reported (P-16) |
| version with an empty body | written as `requirement def <'R2'> B :> A {}` | consistent with RQW-021 |

The diff of `src/` since the baseline was read against the requirements (T-53: `reader/`, `support/`); no other gap was noted there. The T-54 diff (`support/rendering.py`, `writer/requirements.py`) was **not read line by line**; it is covered only by the unchanged example output, the tests and the log's description. The per-scenario comparison of each test with its Given/When/Then was not done beyond the samples in section 3.

## 8. Open points for judgement

- **P-1** Is the `decomposition.yaml` line (planned, installed by maldun, no `A-nn`) an accepted change of protected material?
- **P-2** Stale status fields: requirements and test cases `Draft`, amendments A-72 and A-73 `In review`, against signatures recorded in `review-log.md` and chat.
- **P-3** Fingerprint mismatches of goal requirements: is a re-review needed?
- **P-4** `refactor:` commit that adds tests: rule breach or acceptable (only new tests, green on the code before)?
- **P-5** TR-DEM-003 at `b63f62e` is weak for many checks (they fail because the old code lacks the forms at all, or at import). Enough?
- **P-6** TC-RQT-008 and TC-WRT-015 at stage 4, TR-DEM-004 says stage 3.
- **P-7** New warning on the sensors example: within OC-6 ("results are the same")?
- **P-8** No validation criterion for the goal.
- **P-9** Plan defects: 20 decomposition errors on this goal's requirements; stale `specification.sysml`.
- **P-10** Duplicate values give an ambiguous model: implementation defect or amendment?
- **P-11** Requirement functions with a wrong or extra decorator are dropped or accepted in silence (the goal's purpose includes not leaving out in silence).
- **P-12** Dead function `_single_return`.
- **P-13** No gitleaks run.
- **P-14** User documentation and current-state deployment record not updated.
- **P-15** Which operators are a "constant expression"?
- **P-16** One problem per requirement or per statement only.
- **Still for people:** the usability judgement of the messages; `Code review: needed` items were not searched for or served.

## Verification matrix (the 69 requirements of the plan's tasks and IF-006)

"Pass" means the marked tests exist and ran green in the stages. Older requirements in the goal's scope are covered only by the full suites.

| Requirement | Method | Binding | Status in file | Test cases (test-spec) | Marked tests | Result |
|---|---|---|---|---|---|---|
| REQ-SYN-043 | Test | fixed | Approved | TC-SYN-043 | TC-SYN-043 (acceptance) | pass |
| REQ-SYN-044 | Test | fixed | Approved | TC-SYN-044 | TC-SYN-044 (acceptance) | pass |
| REQ-SYN-045 | Test | fixed | Approved | TC-SYN-045 | TC-SYN-045 (acceptance) | pass |
| REQ-SYN-046 | Test | fixed | Approved | TC-SYN-046 | TC-SYN-046 (acceptance) | pass |
| REQ-SYN-047 | Test | fixed | Approved | TC-SYN-047 | TC-SYN-047 (acceptance) | pass |
| REQ-SYN-048 | Test | fixed | Approved | TC-SYN-048 | TC-SYN-048 (acceptance) | pass |
| REQ-SYN-049 | Test | fixed | Approved | TC-SYN-049 | TC-SYN-049 (acceptance) | pass |
| REQ-SYN-050 | Test | fixed | Approved | TC-SYN-050 | TC-SYN-050 (acceptance) | pass |
| REQ-SYN-061 | Test | fixed | Approved | TC-SYN-061 | TC-SYN-061 (acceptance) | pass |
| REQ-SYN-062 | Test | fixed | Approved | TC-SYN-062 | TC-SYN-062 (acceptance) | pass |
| REQ-SYN-063 | Test | fixed | Approved | TC-SYN-063 | TC-SYN-063, unit (acceptance/unit) | pass |
| REQ-DGN-008 | Test | fixed | Approved | TC-DGN-008 | TC-DGN-008, unit (acceptance/unit) | pass |
| REQ-DGN-009 | Test | fixed | Approved | TC-DGN-009 | TC-DGN-009, unit (acceptance/unit) | pass |
| REQ-DGN-010 | Test | fixed | Approved | TC-DGN-010 | TC-DGN-010 (acceptance) | pass |
| REQ-DGN-011 | Test | fixed | Approved | TC-DGN-011 | TC-DGN-011 (acceptance) | pass |
| REQ-DGN-012 | Test | fixed | Approved | TC-DGN-012 | TC-DGN-012 (acceptance) | pass |
| REQ-DGN-017 | Test | fixed | Approved | TC-DGN-017 | TC-DGN-017 (acceptance) | pass |
| REQ-DGN-018 | Test | fixed | Approved | TC-DGN-018 | TC-DGN-018 (acceptance) | pass |
| REQ-DGN-019 | Test | fixed | Approved | TC-DGN-019 | TC-DGN-019 (acceptance) | pass |
| REQ-DGN-020 | Test | fixed | Approved | TC-DGN-020 | TC-DGN-020 (acceptance) | pass |
| REQ-DGN-021 | Test | fixed | Approved | TC-DGN-021 | TC-DGN-021 (acceptance) | pass |
| REQ-DGN-022 | Test | fixed | Approved | TC-DGN-022 | TC-DGN-022 (acceptance) | pass |
| REQ-DGN-023 | Test | fixed | Approved | TC-DGN-023 | TC-DGN-023 (acceptance) | pass |
| REQ-DGN-024 | Test | fixed | Approved | TC-DGN-024 | TC-DGN-024 (acceptance) | pass |
| REQ-RQR-036 | Test | – | Approved | – | TC-SYN-043, TC-SYN-061 (acceptance) | pass |
| REQ-RQR-037 | Test | – | Approved | – | TC-SYN-044 (acceptance) | pass |
| REQ-RQR-038 | Test | – | Approved | – | TC-SYN-045, TC-SYN-063 (acceptance) | pass |
| REQ-RQR-039 | Test | – | Approved | – | TC-IFC-009, TC-SYN-046 (acceptance) | pass |
| REQ-RQR-040 | Test | – | Approved | – | TC-SYN-047 (acceptance) | pass |
| REQ-RQR-041 | Test | – | Approved | – | TC-SYN-047 (acceptance) | pass |
| REQ-RQR-042 | Test | – | Approved | – | TC-SYN-048 (acceptance) | pass |
| REQ-RQR-043 | Test | – | Approved | – | TC-SYN-049 (acceptance) | pass |
| REQ-RQR-044 | Test | – | Approved | – | TC-SYN-045 (acceptance) | pass |
| REQ-RQR-045 | Test | – | Approved | – | TC-DGN-008 (acceptance) | pass |
| REQ-RQR-046 | Test | – | Approved | – | TC-DGN-009 (acceptance) | pass |
| REQ-RQR-047 | Test | – | Approved | – | TC-DGN-010 (acceptance) | pass |
| REQ-RQR-048 | Test | – | Approved | – | TC-DGN-011 (acceptance) | pass |
| REQ-RQR-049 | Test | – | Approved | – | TC-DGN-012 (acceptance) | pass |
| REQ-RQR-050 | Test | – | Approved | – | TC-DGN-017 (acceptance) | pass |
| REQ-RQR-051 | Test | – | Approved | – | TC-DGN-018 (acceptance) | pass |
| REQ-RQR-052 | Test | – | Approved | – | TC-DGN-019 (acceptance) | pass |
| REQ-RQR-053 | Test | – | Approved | – | TC-DGN-021 (acceptance) | pass |
| REQ-RQR-054 | Test | – | Approved | – | TC-RQR-032 (acceptance) | pass |
| REQ-RQR-055 | Test | fixed | Approved | TC-RQR-055 | TC-RQR-055 (acceptance) | pass |
| REQ-RQR-056 | Test | – | Approved | – | TC-DGN-022, TC-RQR-032 (acceptance) | pass |
| REQ-RQR-057 | Test | fixed | Approved | TC-RQR-057 | TC-RQR-057, unit (acceptance/unit) | pass |
| REQ-RQR-058 | Test | – | Approved | – | TC-DGN-023, unit (acceptance/unit) | pass |
| REQ-RQR-059 | Test | – | Approved | – | TC-DGN-024, unit (acceptance/unit) | pass |
| REQ-RQT-006 | Test | fixed | Approved | TC-RQT-006 | TC-RQT-006 (acceptance) | pass |
| REQ-RQT-007 | Test | fixed | Approved | TC-RQT-007 | TC-RQT-007 (acceptance) | pass |
| REQ-RQT-008 | Test | fixed | Approved | TC-RQT-008 | TC-RQT-008 (acceptance) | pass |
| REQ-WRT-015 | Test | fixed | Draft | TC-WRT-015 | TC-WRT-015 (acceptance) | pass |
| REQ-RQW-016 | Test | – | Draft | – | TC-RQT-006 (acceptance) | pass |
| REQ-RQW-017 | Test | – | Draft | – | TC-RQT-006 (acceptance) | pass |
| REQ-RQW-018 | Test | – | Draft | – | TC-RQT-007 (acceptance) | pass |
| REQ-RQW-019 | Test | – | Draft | – | TC-RQT-007 (acceptance) | pass |
| REQ-RQW-020 | Test | – | Draft | – | TC-SYN-045, unit (acceptance/unit) | pass |
| REQ-RQW-021 | Test | – | Draft | – | TC-SYN-046 (acceptance) | pass |
| REQ-RQW-022 | Test | – | Draft | – | TC-DGN-024, TC-RQT-008 (acceptance) | pass |
| REQ-RQW-023 | Test | – | Draft | – | TC-SYN-045 (acceptance) | pass |
| REQ-RQW-024 | Test | fixed | Draft | TC-RQW-024 | TC-RQW-024 (acceptance) | pass |
| REQ-LIB-036 | Test | – | Approved | – | TC-LIB-038 (acceptance) | pass |
| REQ-LIB-037 | Test | – | Approved | – | TC-LIB-038 (acceptance) | pass |
| REQ-LIB-038 | Test | fixed | Approved | TC-LIB-038 | TC-LIB-038 (acceptance) | pass |
| REQ-LIB-039 | Test | fixed | Approved | TC-LIB-039 | TC-LIB-039 (acceptance) | pass |
| REQ-SRD-128 | Test | – | Draft | – | TC-SYN-062 (acceptance) | pass |
| REQ-SRD-129 | Test | – | Draft | – | TC-DGN-020, TC-SRD-028, TC-SRD-134, unit (acceptance/unit) | pass |
| REQ-SRD-130 | Test | – | Draft | – | TC-DGN-018 (acceptance) | pass |
| REQ-RDR-018 | Test | – | Draft | – | TC-DGN-020 (acceptance) | pass |
| IF-006 | Test | – | Approved | TC-IFC-006, TC-IFC-009, TC-INT-008, TC-INT-010, TC-INT-014 | TC-IFC-006, TC-IFC-009, TC-INT-008, TC-INT-010, TC-INT-014 (acceptance/integration) | pass |

## 9. Full SysML check

`sysml_check.py --spec-dir specs/snakeoil`, run alone without the time limit of `check.py`: **0 errors, 0 warnings**. Its report says `Files: 1`, so this covers one model file only; the generated `specification.sysml` files were not parsed (`--mirror` not used). The parser was the pilot kernel 0.63.0 from the home folder, not the project's pinned 0.63.1.
