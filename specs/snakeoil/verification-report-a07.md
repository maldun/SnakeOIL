# Verification report: amendment A-07 of G-MVP.CORE

Verifier: independent agent, fresh session, branch `goal/mvp.core` at 32cfe5c, scope `git diff b390615..HEAD` (commits 7f08548, 4a1dade, 32cfe5c; 13 files). Earlier results are not re-verified, except F-1 of `verification-report-amendments-a04-a06.md`.
Scope: REQ-RQR-025..028, REQ-RDR-010 (checks TC-RQR-025..028, TC-RDR-010), the blank-docstring rule (F-2), and the closing of F-1 (comment marks).

## Verdict proposal: Verified with findings
All checks are green, protected material changed only as A-07 says, F-1 of the previous report is closed, F-2, F-3 and F-4(a) are closed. One real defect against the new REQ-RQR-028: problems are not always in line order (F-1 below, the check is too weak to see it). One low gap from the old F-3 stays silent (attribute-form decorator). Nothing blocks the amendment.

## 1. Protected material
Command: `git diff --stat b390615..HEAD -- tests/acceptance tests/helpers tests/smoke specs/snakeoil/test-requirements.md stages.yaml specs/snakeoil/plausibility.yaml specs/snakeoil/deferred.md specs/snakeoil/decomposition.yaml .claude`, and the same against `plan-baseline-slice3` (A-04 to A-07 together).

| Protected file changed since b390615 | Explained by |
|---|---|
| tests/acceptance/reader/test_requirement_a07.py (new, 5 tests) | A-07, "Approved by: maldun, 2026-11-19 (installed the protected files; TC-RQR-025..028 red, then green)" |
| specs/snakeoil/test-requirements.md (Applies-to of TR-SL3-001 and TR-SL3-002 extended by TC-RQR-025..028 and TC-RDR-010; no text or tolerance changed) | A-07 (new checks need test requirements) |

Since `plan-baseline-slice3` the protected diff is exactly the files of A-04, A-05, A-06 (already accepted in the earlier report) plus the two above. tests/helpers, tests/smoke, stages.yaml, plausibility.yaml, deferred.md, decomposition.yaml, .claude: empty diff. No `skip` or `xfail` added in tests/acceptance. Note: the approver is written as "maldun" for A-07 and "Stefan Reiterer" for A-04..A-06 (git author of all commits: Mal'Dun Finsterschreck). I take them as the same person (owner); the repository cannot prove that the files were installed outside the producing session, I rely on the log. Please confirm the name.

## 2. Re-run
Environment: existing `.venv`, `PYTHONPATH=src`, not a fresh checkout.
- `pytest -q`: 347 passed, 8 deselected (337 at the earlier report, +10).
- `pytest -q -m large` (podman, run alone, once): 8 passed in 50 s.
- `ruff check src tests`: all checks passed. `mypy src`: success, 25 files.
- Real pilot on my outputs: blank docstring (with form feed, spaces), docstring of only no-break and ideographic spaces, and an example with prose: ACCEPTED.
- Working tree clean at the start and at the end (I used a temporary git worktree for the base comparison and removed it with `git worktree remove`).

## 3. Verification matrix
| Requirement | Check | Test location | Result | Mirrors scenario? |
|---|---|---|---|---|
| REQ-RQR-025 second subject | TC-RQR-025 | tests/acceptance/reader/test_requirement_a07.py | pass | yes (lines 23, 24; error at 24; not in model) |
| REQ-RQR-026 two decorators | TC-RQR-026 | same | pass | yes (class line 23, "more than one", not in model) |
| REQ-RQR-027 plain static method | TC-RQR-027 | same | pass | yes (cache at line 26, async at line 25) |
| REQ-RQR-028 line order | TC-RQR-028 | same | pass, weak | scenario and test match (22, 29, 35), but they only use classes whose errors are on the class line, see F-1 |
| REQ-RDR-010 problem names | TC-RDR-010 | same | pass | yes (`print('x')`; 40 characters ending `...`) |
| REQ-RQR-003 rationale, blank docstring | tests/unit/test_verification_findings_slice3.py::test_amendments_f2 (no check of its own, owner decision) | pass | n/a (T3 readability, F-4) |
| F-1 of earlier report (comment marks) | tests/unit ... test_verification_f1 | pass | see section 4 |

All five acceptance tests carry `@pytest.mark.req`, ran green, and I read each; every one has Given/When/Then comments. Requirements without a running test: none.
trace_check at HEAD and at b390615: identical output (38 errors, 37 warnings, all the not-yet-planned slice 4 and old marker gaps); nothing concerns the A-07 items.

## 4. Closing of the earlier findings
| Earlier finding | State |
|---|---|
| F-1 comment marks | closed. `break_marks` is `COMMENT_JOINT.sub(" ", ...)`; 200,000 random strings over `/ * x space` (length up to 12) leave no `/*` or `*/`; `/*/` gives `/ * /`, `*/*` gives `* / *`, `/*/*/` gives `/ * / * /`. Not in this diff (fixed in b390615 or before); regression tests exist. |
| F-2 blank docstring | closed: reader sets prose None if `prose.strip()` is empty, writer also checks; translate exits 0 with no doc and no prose warning; pilot ACCEPTED (form feed, NBSP and U+3000 variants too) |
| F-3 silent forms | closed for subject twice (also assignment plus annotation), two requirement decorators (also `@requirement` plus `@requirement(id=..)`), extra decorator (`@cache`, `@property`, order swapped, `@builtins.staticmethod`) and `async def constraint` (clear message, no "no constraint" warning). One remaining silent form: F-2 below. |
| F-4 (a) names, (b) order | (a) closed by REQ-RDR-010. (b) only partly closed: F-1 below. |
| F-5 stale mirror | closed at b390615, but stale again, F-3 below. |
| F-6 | accepted by owner (log). |

## 5. Findings
Severity M medium, L low.

- **F-1 (M, Phase 3 fix, test strengthening needs an amendment of TC-RQR-028 or a free unit test) Problems of requirement classes are not always in line order.** REQ-RQR-028: "report the problems of the requirement classes of one file in the order of their lines". The code sorts classes by the line of the `class` statement, but one class reports several problems at later or earlier lines, and a nested class inside a requirement class is processed after its outer class. Reproduced with `translate`:
  (a) one class with an unknown subject (line 17) and no id (line 16): output order 17:5 then 16:1. Cause: `_Reader.requirement` reads the subject before it checks the id.
  (b) class `O` (valid id) with nested requirement class `I` at line 19 and a bad `constraint = 5` at line 22 after it: order 22 then 19.
  (c) two classes: `A` with no id and unknown subject, `B` after it: 17, 16, 24 (not sorted).
  The shipped test passes because every class there has one problem at the class line. Fix: collect the problems of the pass and sort them by (line, column) before reporting (stable), or report the id check first and nested classes in place. Add a test with (a) and (b).
- **F-2 (L, Phase 2 or log) `@snakeoil.requirement(id="C")` (attribute form) is silently ignored.** The class is treated as an ordinary class; translate exits 0 and the requirement is absent from the output (checked alone: exit 0, no `requirement` in the SysML). Same class as F-3 of the earlier report; the decorator is recognized by plain name only (already in the log under "Unspecified behavior", but a silently lost requirement is worse than the other silent forms). Owner decides: report it or accept `snakeoil.requirement`.
- **F-3 (L, Phase 3, mechanical) The generated mirror is stale again.** `model_sync.py --spec-dir specs/snakeoil --check`: 1 error M2 (root `specification.sysml` differs from its source: `Applies to` of TR-SL3-001/002 lacks TC-RQR-025..028 and TC-RDR-010, plus the dependencies for them). At b390615 the check had 0 errors, so this is new. Fix: `model_sync.py --write`, commit (the mirror is generated, never hand-edited).
- **F-4 (L, Phase 3) New unit test lacks Given/When/Then comments.** `test_doc_check.py`: `test_amendments_f2_blank_docstring_is_no_prose` (T3, 9 code lines without a comment). The other 6 errors of the check are older tests (not new).
- **F-5 (note) Which dropped requirement reserves its id.** A requirement dropped for a subject or constraint error still reserves its id (a later class with the same id gets the duplicate error, with the first line). A class dropped for two requirement decorators, or a nested (not top level) class, reserves nothing, so a later top-level class with the same id passes without a message (`@requirement(id="R2")` twice on `A`, then `B` with `R2`: only A's error). Consistent with the text of REQ-RQR-017 ("same id as an earlier requirement"), but not stated. Owner decides if it needs a sentence in REQ-RQR-017.
- **F-6 (note) Redundant check.** The writer's `requirement.prose and requirement.prose.strip()` now repeats the reader rule; harmless (the writer is also called from other models), no action.

## 6. Checked and fine (adversarial runs through `translate`, exit codes)
- Several problems per class and between classes: see F-1 (order). Messages name class and line; exit 1, no traceback.
- Nested classes in `if`, `try`, `with`, a function, a class, and inside a requirement class: each reported once ("must be at the top level"), top-level classes not reported twice.
- Decorator forms: `@requirement` and `@requirement()` give "has no id"; `@requirement(id=..)` twice gives the REQ-RQR-026 error once (not duplicate or id messages); `@snakeoil.requirement` see F-2.
- Subject as assignment and annotation: error at the second line (annotated one is the second statement). Constraint as lambda plus function: "more than one constraint" (REQ-RQR-019). `@builtins.staticmethod`, `@property`, `@property @staticmethod` (any order), `async def`: error at the function line. Lambda with a default argument: "exactly one parameter is needed" (existing rule), name is the lambda source text.
- Requirement class with only a docstring: "no subject" error; same-named classes at three nestings: each nested one reported at its own line.
- Exit codes: 0 only without errors (warnings do not change it), 1 for model errors.
- Scale: 40,000 top-level requirement classes 6.2 s (valid) and 4.1 s (all with errors, 40,000 messages); 20,000 / 40,000 requirement classes nested in one function: 2.3 s / 4.7 s, memory 355 MB / 697 MB (linear); 90 nested functions deep: 0.05 s. Parser limit stops deeper nesting (my 60-class generated file was a syntax error of mine, not tested).

## 7. Architecture check
`architecture.sysml` gained `satisfy` links for REQ-RDR-010 (reader) and REQ-RQR-025..028 (RequirementReader), matching the code parts: src/snakeoil/reader/requirements.py and reader/source.py. The diff of src touches only reader/requirements.py and writer/requirements.py; no new imports, no dependency without a flow. IF-002 and IF-006 unchanged. `model_sync.py --check`: base 0 errors, HEAD 1 error (F-3). `trace_check.py`: no new error or warning.

## 8. Static and security review
- Diff adds only `ast` walking and sorting (`sorted(ast.walk(tree), key=lineno)`, n log n); no eval, exec, subprocess; no model is executed.
- Code against specification: REQ-RQR-025 error names class and second line (code reports `statements[1]`, the test checks line 24); REQ-RQR-026 counts only plain-name decorators (code and spec agree, F-2 is the gap); REQ-RQR-027 matches; REQ-RQR-028 see F-1; REQ-RDR-010 name rule in `reader/source.py` unchanged and tested. Behavior only in code: the subject error for several declarations also drops the requirement without the "no constraint" warning (fine); a class with a second decorator is not read further, so its other problems stay unseen until the first is fixed (acceptable).
- `bandit`, `vulture`, `pip-audit` not installed in `.venv`: not run. No dependency or lock change.

## 9. Not checked
- Fresh checkout and lock-file rebuild, CI stage log, `merge_gate.py`, `goal_check.py`, `req_lint.py`, `refactor_check.py`, `agent_config_diff.py`.
- Whether the A-07 protected files were installed outside the producing session, and whether "maldun" is the owner who approved earlier amendments as "Stefan Reiterer".
- Human batched review, reference hardware, plausibility ratings (owner's), bandit/vulture/pip-audit.

## 10. Routing
| Finding | Destination |
|---|---|
| F-1 | Phase 3: red unit test first (cases a and b), then sort or reorder; optional strengthening of TC-RQR-028 by amendment |
| F-2 | Phase 2: owner decides (report the attribute form, or accept it as a name) |
| F-3 | Phase 3: `model_sync.py --write`, commit |
| F-4 | Phase 3: add Given/When/Then comments |
| F-5 | Phase 2 wording only if the owner wants it stated |
