# Verification evidence 2: G-BEHAVIOR.DEMAND (mechanical part, after A-75 and T-55)

Collected 2026-12-24 by Claude (Sonnet 5.6), a fresh session that did not write the code or its tests. **No verdict here.** Code, tests and protected material were not changed; nothing is committed. First run: `verification-evidence-g-behavior-demand.md` and `verification-report-g-behavior-demand.md`.

- Commit verified: `dda20e4` (`goal/behavior.demand`). Compared with the verified `7e6107c`; fixes `277af40` (V-1) and `08caa86` (T-55), amendments A-75 (`c81a7c9`) and A-76.
- Clean environment: new detached worktree `.claude/worktrees/verify2-demand`, new Python 3.12 venv from `requirements-dev.lock` with `--require-hashes`, `third_party/{pilot,omg-examples,omg-ports,tla}` linked from the main tree. Removed after the run. **Local run, not CI**, so it is not merge evidence for `merge_gate.py`.
- Logs were written to the job's temporary folder; they are not kept in the repository.

## 1. Stages (`run_stages.py --stages stages.yaml --keep-going`)

All 15 steps pass; tree clean before and after; no skipped test in the summaries.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit 622, accept 858, integrate 21 | pass |
| 4 | unit-pilot 2, accept-pilot 59, integrate-pilot 13, smoke 18 | pass |

`tools/make_sbom.py --check`: up to date. Lock file, `ruff.toml`, `pyrightconfig.json`, `pyproject.toml`, `tools/`, `containers/`: unchanged since `7e6107c`.

## 2. Protected material since `7e6107c`

Changed: `decomposition.yaml` (one line), `test-requirements.md` (TR-DEM-002 to 004), three files in `tests/acceptance/`; with them `requirements.md`, `nodes/`, `test-spec.md`, `architecture.sysml`, `binding-map.md`. All in the one commit `c81a7c9`; nothing protected changed after it. `stages.yaml`, `tests/helpers`, `tests/smoke`, `tests/integration`, `plausibility.yaml` unchanged; no `deferred.md`.

| Check | Result |
|---|---|
| Replay: `staging/a75/install.py`, `followup.py` and `model_sync.py --write` on `c81a7c9^` | tests, TR, `decomposition.yaml`, test spec, requirements, binding map and model mirrors come out identical to `c81a7c9` |
| Approval | A-75 and A-76: `Status: Approved`, decided by Mal'Dun Finsterschreck, 2026-12-24. A-75 items are in `review-log.md` ("recorded by install script") |
| `decomposition.yaml` | exactly the 23 IDs A-76 names; A-76 was written after the change was in the file, and says so |
| Removed tests, `skip`, `xfail` | none. One counter case changed (TC-DGN-023, `e = 3.0` to `d = 4.0`), named in A-75 |
| `agent_config_diff.py`, `refactor_check.py` | no change; no refactoring commit |
| Review fingerprints (`req_review.py status`) | no demand requirement, test case or TR of this goal is listed as changed since review |

Note: `followup.py` ends by copying itself to `staging/a75/`; run from that place it stops there with `SameFileError`, after all files are written.

## 3. New tests fail on the code before the fix

HEAD's `tests/unit` and `tests/acceptance` were run on HEAD's tree with `src/` replaced. `src/` of `277af40` equals that of `08caa86^`. On `7e6107c`: 25 failed, 1455 passed. On `277af40`: 23 failed, 1457 passed. Every failure is an assertion on behavior (no import or setup error).

| Fix | New tests | On `7e6107c` | On `277af40` |
|---|---|---|---|
| V-1 | `test_an_unknown_requirement_mark_on_a_function_is_an_error` | fails | passes (fixed there) |
| TC-RQR-029 (function) | 1 | fails | passes (V-1 fixed there) |
| V-2 | version above its base, 2 forms | fail | fail |
| V-3 | `False` in a lambda | fails | fails |
| V-4 | statement inside an `if`, 3 cases | fail | fail |
| V-5 | `snakeoil.unsafe`, 2 import forms | fail | fail |
| V-9 names | 3 cases | fail | fail |
| V-10 | TC-RQR-033 on a function (4), TC-RQR-036 function (1) | fail | fail |
| V-7, V-8, V-9 values, V-11 | TC-DGN-027 (3), 011 (1), 025 (2), 026 (1) | fail | fail |
| V-6 | no test (dead code removed; `_single_return` has no match in `src/`, `tests/`) | – | – |

The other new cases pass on the old code. They are counter cases: known marks (2), a function with its mark only, TC-RQR-036 on a class, DGN-011 same subject, DGN-025 once in base and version, DGN-026 value of the base, DGN-027 one base.

## 4. Examples and node borders

All 19 `examples/**/*.pyoil` (the sensors example through the overlay), translated with `src/` of `7e6107c` and of HEAD: **SysML text, messages and exit codes are the same in all 19**. The only textual difference was the name of the temporary folder in the sensors messages. `examples/` itself is unchanged. Node borders: pass (stage `node-borders`).

## 5. Specification checks (`check.py --timeout 900`, at `7e6107c` and at `dda20e4`)

| Check | `7e6107c` | `dda20e4` | New or note |
|---|---|---|---|
| lint | 0 errors, 85 warnings | 0, 85 | |
| quality | pass | pass | |
| sysml | 0 errors | 0 errors | |
| graph | 35 errors | 35 | |
| behavior | 0 errors, 12 warnings | 0, 12 | |
| prototype_tests | 0 errors, 517 warnings | 0, 523 | |
| decomposition | 20 errors | **0 errors** | P-9 closed |
| mirror | 1 error | **0** | P-9 closed |
| traceability | 6 errors, 36 warnings | 6, 35 | the REQ-RQR-034 marker warning is gone |
| binding | 0 errors; 130 of 540 fixed | 0; 133 of 546 | |
| spec_levels | fails | fails | |
| test_docs | 109 errors, 35 warnings | **115 errors**, 35 | **6 new, see Q-1** |
| goals (`--parent-ref goal/behavior`) | 2069 errors, 43 warnings | 2105, 45 | GL5 grows with the new requirements; new GL4 for `G-OVERLAY.INHERIT` (goal added with A-75) |

The GL4 finding that `G-BEHAVIOR.DEMAND` has not agreed to the split is still listed. `goal_check` compares no frozen requirement of this goal (frozen table empty, as in the first run).

## 6. Secrets and other static checks

- **Secrets scan (P-13): not run.** No gitleaks, trufflehog, detect-secrets or ggshield found; nothing installed. A keyword search of the lines added since `7e6107c` hit only prose about the scan itself.
- ruff (with `S`), mypy, pyright, ty, complexipy, constants: pass (section 1).
- **Not run:** vulture, jscpd, bandit, semgrep, pip-audit (not installed; nothing installed). The first run had them; `src/` changed in five files since. The lock file is unchanged.

## 7. Verification matrix for the requirements of V-1 to V-11

"Fast" counts the marked tests of `tests/` without `large`, all passed on `dda20e4`. "Fail before" counts those that fail on `7e6107c`. Method: Test for all.

| Finding | Requirement | Test cases | Fast (of which unit) | Fail before | Result |
|---|---|---|---|---|---|
| V-1 | REQ-SRD-127 | TC-SRD-134 | 9 (0) | 0, see Q-2 | pass |
| V-1 | REQ-SRD-129 | TC-DGN-020, SRD-028, SRD-134 | 7 (2) | 1 | pass |
| V-1 | REQ-DGN-020 | TC-DGN-020 | 5 (3) | 1 | pass |
| V-1 | REQ-RQR-029 (A-75) | TC-RQR-029 | 4 (0) | 1 | pass |
| V-2 | REQ-SYN-046 | TC-SYN-046 | 3 (2) | 2 | pass |
| V-2 | REQ-RQR-039 | TC-SYN-046, IFC-009 | 4 (2) | 2 | pass |
| V-3 | REQ-DGN-017 | TC-DGN-017 | 2 (1) | 1 | pass |
| V-3 | REQ-RQR-050 | TC-DGN-017 | 2 (1) | 1 | pass |
| V-3 | REQ-SYN-004 | TC-SYN-004 | 1 (0) | 0 | pass |
| V-4 | REQ-DGN-008 | TC-DGN-008 | 4 (1) | 0 (unchanged behavior) | pass |
| V-4 | REQ-DGN-009 | TC-DGN-009 | 7 (4) | 3 | pass |
| V-4 | REQ-RQR-046 | TC-DGN-009 | 5 (3) | 3 | pass |
| V-5 | REQ-SRD-128 | TC-SYN-062 | 3 (2) | 2 | pass |
| V-6 | code standard | – | – | – | no caller left |
| V-7 | REQ-DGN-027 | TC-DGN-027 | 4 (0) | 3 | pass |
| V-7 | REQ-RQR-062 | TC-DGN-027 | 3 (0) | 3 | pass |
| V-8 | REQ-DGN-011 | TC-DGN-011 | 4 (0) | 1 | pass |
| V-8 | REQ-RQR-048 | TC-DGN-011 | 2 (0) | 1 | pass |
| V-9 | REQ-DGN-025 | TC-DGN-025 | 3 (0) | 2 | pass |
| V-9 | REQ-RQR-060 | TC-DGN-025 | 2 (0) | 2 | pass |
| V-9 | REQ-SWR-015 | TC-SWR-015 | 6 (5) | 3 | pass |
| V-10 | REQ-RQR-031 | TC-RQR-033 | 7 (0) | 4 | pass |
| V-10 | REQ-RQR-034 | TC-RQR-033, 036 | 3 (0) | 1 | pass |
| V-10 | REQ-SRD-077 (rationale) | TC-SRD-077, 089 | 2 (0) | 0 | pass |
| V-11 | REQ-DGN-026 | TC-DGN-026 | 2 (0) | 1 | pass |
| V-11 | REQ-RQR-061 | TC-DGN-026 | 1 (0) | 1 | pass |
| P-15 | REQ-DGN-022 (rationale of SYN-063) | TC-DGN-022 | 8 (0) | 0 | pass |
| P-15 | REQ-SYN-063 | TC-SYN-063 | 2 (1) | 0 | pass |
| P-16 | REQ-RQR-056 | TC-DGN-022, RQR-032 | 8 (0) | 0 | pass |

All other marked tests of the goal ran green in the stages; the matrix of the first run was not rebuilt for them.

## 8. Open points for judgement

- **Q-1** Six new `test_doc_check` errors (T2, "docstring has no 'Example:' line") on T-55 tests: `test_two_definitions_of_one_name_are_an_error`, `test_a_false_result_of_a_lambda_is_a_warning`, `test_a_statement_inside_an_if_is_named_without_final_return`, `test_a_version_above_its_base_is_an_error`, `test_the_known_requirement_marks_still_work_on_a_function`, `test_snakeoil_unsafe_is_reported_as_unsafe`. The text "Example:" stands inside the first line. `test_doc_check` is not a stage.
- **Q-2** REQ-SRD-127 was failed by V-1, but no test marked with it fails on the old code; the V-1 tests are marked DGN-020, SRD-129 and RQR-029.
- **Q-3** P-13 (no secrets scan) and the static tools of section 6.
- **Q-4** P-14: `README.md`, `docs/` and `deployment/` unchanged since `7e6107c`; `deployment/current-state.md` still describes G-MVP.
- **Q-5** P-8: `goal.md` still says "VAL-nnn to be set in Plan".
- **Q-6** `check.py` still ends with failed checks (graph, traceability, goals, spec_levels, test_docs); apart from Q-1 and the goals rows of section 5, no new error was found.

## Not checked

CI run; each new test step by step against its scenario; the pilot on the outputs of the new cases; mutation testing; the code review of the fix commits against the requirements and further probes (judgement part).
