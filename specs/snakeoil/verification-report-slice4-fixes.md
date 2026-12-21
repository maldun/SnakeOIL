# Verification report: slice 4 fixes (findings F-1 to F-8, amendment A-11)

Verifier: independent agent, fresh session, branch `goal/mvp` at 24eec1e. Range `92f6ae5..HEAD` (10 commits). Scope: findings F-1..F-8 of `verification-report-slice4.md`; amendment A-11 (REQ-SRD-018, 020, 023..028, REQ-SWR-008, 019; TC-SRD-023..029, TC-SWR-023). Nothing else re-verified.

## Verdict proposal: Verified (two minor process findings, no blocker)
All eight findings are fixed in code, each has a regression test that mirrors its scenario, and I confirmed the tests are real: run against the pre-fix source (`92f6ae5`, extracted to the scratchpad) 13 of the 15 new tests fail, the two that pass (F-6 items 1 and 2) document behavior that already existed. All checks are green. The only protected file changed is `test-requirements.md`, by A-11. Two minor items (stale mirror, stale log sentence) should be tidied before the merge request.

## 1. Automated results (my own runs, project venv)
| Check | Result |
|---|---|
| `ruff format --check src tests` | 90 files formatted |
| `ruff check src tests` | all checks passed |
| `mypy src` | no issues in 25 files |
| `pytest -q` | 394 passed, 10 deselected |
| `pytest -q -m large` (run alone, real pilot via podman) | 10 passed, 0 skipped, 60 s (includes SMOKE-TRN-002 and TC-REF-004) |
| `trace_check.py` | no gap for REQ-SRD-023..028, REQ-SWR-008/019, TC-SRD-023..029, TC-SWR-023; the 39 errors are the older system-level TC ids from the slice 4 report, unchanged |
| `model_sync.py --check` | drift, see V-1 |
| `ruff --select S src` | only older S101 (`reader/requirements.py`), S310, S603; the two S101 of `reader/structure.py` from the slice 4 report are gone |
| bandit, vulture, semgrep, pip-audit, import-linter | not installed in `.venv`, not run (no dependency or lock-file change in the range) |

## 2. Protected material (check 2)
`git diff --stat 92f6ae5..HEAD` over `tests/acceptance`, `tests/helpers`, `tests/smoke`, `tests/integration`, `contracts`, `stages.yaml`, `plausibility.yaml`, `deferred.md`, `decomposition.yaml`: empty. `specs/snakeoil/test-requirements.md`: 3 lines changed (commit 3a4c794), only the IDs TC-SRD-023..029 and TC-SWR-023 added to the `Applies to:` lines of TR-SL2-001, TR-SL2-002 (SRD only) and TR-SL2-003 (SWR-023 only). That matches amendment A-11 (approved by maldun, 2026-11-25). No `skip`/`xfail` added. No `refactor:` commits; no `.claude` changes. Caveat in V-2.

## 3. Findings of the slice 4 report, one by one
| Finding | Fixed in | Regression test (mirrors scenario) | Verified |
|---|---|---|---|
| F-1 nested ports dangling port def | `writer/structure.py` `generated_ports` (owner path), `member_lines(owner, ...)` | `test_f1_...` (reader+writer, every used port type is defined) | pass. My probe (nested `Port[In,bool]`, `@port` signature, a third level, `start`, interface to self) wrote all definitions and the real pilot said ACCEPTED (scratch file `p/nest.sysml`) |
| F-2 port-def feature collisions | `_Collisions.find` loops over `model.port_defs` | `test_f2_...` (`my_x`/`myX`, line 6, both named) | pass; my probe with `a` declared twice gives the error too |
| F-3 reserved names in nested parts | `check_reserved` recursion | `test_f3_...` (warning at line 6) | pass; probe warns at the right line |
| F-4 wrong amendment reference | `nodes/N-2-reader/requirements.md` REQ-RDR-011 rationale | none needed (text) | pass |
| F-5 stale mirror | mirrors regenerated in 2cecebc | none (mechanical) | recurred, see V-1 |
| F-6 behavior only in code | A-11: wording (REQ-SRD-018, 020, 023..028, REQ-SWR-008, 019), scenarios, satisfy links, D-6, log table rows | `test_f6_decisions_slice4.py` (6 tests), f7a/b/c/e | pass; code matches the wording (below) |
| F-7a..e silent or misleading reader results | `reader/structure.py` (`interface`, `_connect_call`, `nested_part`, default check) | `test_f7a`..`test_f7e` | pass, each red before |
| F-8 interface collision message | `source_label` adds " (interface)" | `test_f8_...` (asserts "interface" in the message only) | pass; the assert on `S101` is gone as well |

## 4. Verification matrix for A-11
| Requirement | Code | Check | Result |
|---|---|---|---|
| REQ-SRD-018 only base Part, no header keyword | `nested_part` (`node.keywords or not _only_base`) | TC-SRD-024 = `test_f7c` | pass |
| REQ-SRD-020 end must be a direct nested part before the connect | `interface_end` (unchanged) | TC-SRD-023 = `test_f6_a_connect_before...`, `test_f6_an_end_deeper...` | pass |
| REQ-SRD-023 | `nested_part` | TC-SRD-024 | pass |
| REQ-SRD-024 malformed connect | `interface` (tuple target, non-name func, arity/keywords), `_connect_call` | TC-SRD-025 = `test_f7a`, `test_f7b` | pass |
| REQ-SRD-025 same port both ends: warning, read | `interface` (`ends[0] == ends[1]`) | TC-SRD-026 = `test_f6_a_port_connected_to_itself...` (warning at line 12 and written text) | pass; pilot ACCEPTED my `echo` probe |
| REQ-SRD-026 top-level connect | `check_top_level` | TC-SRD-027 | pass |
| REQ-SRD-027 other top-level statements | `check_top_level` | TC-SRD-028 (docstring, imports, function silent) | pass |
| REQ-SRD-028 default on port-def feature | `port_definition` | TC-SRD-029 = `test_f7e` | pass |
| REQ-SWR-008 owner-path port-def name | `port_definition_name(owner, ...)` | TC-SWR-023 = `test_f6_port_definitions_of_nested_ports...` (asserts the exact `HeaterCoilPowerOnPort`, its use and the nesting indent) | pass |
| REQ-SWR-019 lower-case usage name | `usage_name` | TC-SWR-023 (`part coil`, `part spot`) | pass |

Test requirements (a): TR-SL2-001 (isolation), TR-SL2-002 (hand-counted sources) and TR-SL2-003 (exact text) now list the new checks and the checks meet them: free unit tests, exact stage 1 comparison, no pilot, inputs hand-written with line numbers in the docstrings. Large checks ran alone on the pinned pilot.

## 5. Code against architecture and specification
- Architecture: no new part, no new import (`reader` and `writer` still import only `model` and `diagnostics`). `architecture.sysml` has satisfy links for REQ-SRD-023..028, all bound to `system.reader.structureReader`. REQ-SWR-008/019 already satisfied by the writer part.
- Specification to code: every new requirement is implemented. Code to specification: the behaviors listed under F-6 are now all specified; the implementation log's "Unspecified behavior" rows of slice 4 say "Specified in A-11".
- Deviations: D-6 (deeper path as an end is an error) matches `interface_end`; D-4 and D-5 match the reader and the Flashlight header (the header now lists D-4 and D-5 too). D-1..D-3 unchanged.
- Security: reader still `ast` only; my top-level probes (`if __name__...`, multi-target connect) produced messages, no execution.

## 6. Findings of this verification
**V-1 (Minor, process) Mirror drift again.** `model_sync.py --check` fails: `specification.sysml` was regenerated in 2cecebc, but `test-requirements.md` was changed later (3a4c794) and the mirror was not regenerated. Drift: the `Applies to` attribute of TR-SL2-001 and 7 dependency lines (TC-SRD-023.. for TR-SL2-001). Fix: `model_sync.py --write`, commit. No test (mechanical check, belongs in verify.sh).

**V-2 (Minor, process) Application of the protected change.** The log (A-11, "Open for the owner") and the amendment text say the protected `test-requirements.md` change is a patch the owner installs (`dev-staging/a11-test-requirements.patch`), yet the change is already committed (3a4c794) and the staging folder does not exist. The diff is exactly the intended ID additions and A-11 is approved by maldun, so I do not block, but I cannot tell from the repository whether the owner or the agent applied it. Owner: confirm, and update the log sentence.

**V-3 (Info) Test weaknesses, no action needed.** `test_f8` asserts only that the message contains "interface". The collision label for a port of a nested part is `CtxA.r` for `Ctx.A.r` (owner path without separators), which is the same label as a top-level part `CtxA`; the message is correct but not telling. `test_f7d` is marked REQ-RQR-001 and has no TC (A-11: none needed). The new checks are free unit tests, not protected acceptance tests (owner's open choice in A-11); the A-11 log text says "markers point to the new IDs" but the markers carry REQ ids (trace_check accepts them).

**V-4 (Info) Behavior as specified, worth knowing.** REQ-SRD-027 makes `if __name__ == "__main__":` blocks and top-level assignments a warning (not an error), as decided by the owner.

## 7. Not checked
Plausibility rating of slices 2/3 and G-MVP.CORPUS (owner items), bandit/semgrep/pip-audit/import-linter/vulture/jscpd (not installed), clean-checkout CI run (ran in the working checkout), `binding_check.py` (no binding change), requirement status updates (Phase 5).
