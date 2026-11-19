# Verification report: amendments A-04, A-05, A-06 of G-MVP.CORE

Verifier: independent agent, fresh session, branch `goal/mvp.core` at 285010c, scope `git diff bfc2961..HEAD` (7 commits, 27 files). Baseline tag `plan-baseline-slice3`. The earlier slice 1, 2, 3 results are not re-verified.
Scope: REQ-RQR-017..024, REQ-RQW-012, 014, 015 (with checks TC-RQR-017..024, TC-RQW-012, 014, 015), the rationale of REQ-RQR-010, and the two fixes without requirement change (F-5 names and file names, F-6 `translate.main` and C901). They claim to close findings F-1..F-8 of `verification-report-slice3.md`.

## Verdict proposal: Verified with findings
All checks are green, protected material changed only as the approved amendments say, and no code path executes a model. One real defect: prose that contains `/*/` (or `*/*`) is still written so that the comment ends early or still contains a comment start; the output is then REJECTED by the real pilot while `translate` exits 0 (F-1). It violates REQ-RQW-015 and is not caught by TC-RQW-015. It is a Phase 3 fix with a stronger test, not a blocker for the other amendments. Four low findings follow (F-2 to F-5) and one note (F-6).

## 1. Protected material
Command: `git diff --stat plan-baseline-slice3..HEAD -- tests/acceptance tests/helpers tests/smoke specs/snakeoil/test-requirements.md stages.yaml specs/snakeoil/plausibility.yaml specs/snakeoil/deferred.md specs/snakeoil/decomposition.yaml .claude`

| Protected file changed | Explained by |
|---|---|
| tests/acceptance/reader/test_requirement_problems_a04.py (new) | A-04, approved by Stefan Reiterer 2026-11-19 (TC-RQR-017..019) |
| tests/acceptance/reader/test_requirement_a05.py (new) | A-05, approved (TC-RQR-020, 021) |
| tests/acceptance/reader/test_requirement_a06.py (new) | A-06, approved (TC-RQR-022..024) |
| tests/acceptance/writer/test_prose_a05.py (new) | A-05, approved (TC-RQW-014, 015) |
| tests/acceptance/writer/test_write_requirements.py (TC-RQW-012 changed) | A-05 says "a changed protected check" and REQ-RQW-012 now covers one line; the changed test mirrors the new scenario in test-spec.md |
| specs/snakeoil/test-requirements.md (Applies-to lists of TR-SL3-001..003 extended) | A-04, A-05, A-06 (new checks need test requirements); only the lists of check ids changed, no text or tolerance |

Unchanged (empty diff): tests/helpers, tests/smoke, stages.yaml, plausibility.yaml, deferred.md, decomposition.yaml, .claude. No `skip` or `xfail` added in tests/acceptance (grep of the diff). The three amendments each name an approver (Stefan Reiterer) who installed the protected files; I cannot verify from the repository alone that the installation happened outside the producing session (all commits have the same git author), I rely on the log entries. Every protected change maps to A-04, A-05 or A-06.
Non-protected: `pyproject.toml` (C901 config, log says "owner reviews the config change", no recorded approval, see F-6).

## 2. Re-run
Environment: existing `.venv` of the working tree, `PYTHONPATH=src` (not a fresh checkout).
- `pytest -q`: 337 passed, 8 deselected (was 322 at bfc2961, +15).
- `pytest -q -m large` (podman, run alone, once): 8 passed in 46 s.
- `ruff check src tests`: All checks passed (now with C901 max 10 from pyproject); `ruff check --select C901`: clean.
- `mypy src`: Success, 25 source files.
- Real pilot (`python -m snakeoil.refcheck check`) on my adversarial outputs: ACCEPTED for prose cases p2..p6 and the whitespace-doc case; REJECTED for p1 (F-1).
- Working tree note: during my run `README.md` and `pyproject.toml` (an `authors` line) were modified by someone else (not by me; mtime 08:50). They do not affect my results; I did not touch them. I made no commit and created no file in the repository except this report.

## 3. Verification matrix
All tests carry `@pytest.mark.req`; all 15 new tests passed (`pytest -k` selection: 26 passed incl. neighbors).

| Requirement | Check | Test location | Result | Mirrors scenario? |
|---|---|---|---|---|
| REQ-RQR-017 unique, non-empty id | TC-RQR-017 | tests/acceptance/reader/test_requirement_problems_a04.py | pass | yes (lines differ from the spec example, same structure); equal names with different ids give no error is covered |
| REQ-RQR-018 no constraint is a warning | TC-RQR-018 | same | pass | partly: scenario says "read and translated ... exit code 0"; the test only reads (warning, name, line, requirement kept). I checked exit 0 by hand (translate of a requirement without constraint) |
| REQ-RQR-019 second constraint | TC-RQR-019 | same | pass | yes |
| REQ-RQR-020 name _unconstrained | TC-RQR-020 | tests/acceptance/reader/test_requirement_a05.py | pass | yes (T and Sensor) |
| REQ-RQR-021 negated bool | TC-RQR-021 | same | pass | yes (`-True` error at line 24, `not True` is Not(Const(True))) |
| REQ-RQR-022 top level | TC-RQR-022 | tests/acceptance/reader/test_requirement_a06.py | pass | yes (function and class); I also tried `if`, `try`, nested in a requirement class: all reported |
| REQ-RQR-023 subject form | TC-RQR-023 | same | pass | yes (annotated, string, missing) |
| REQ-RQR-024 staticmethod | TC-RQR-024 | same | pass | yes |
| REQ-RQW-012 one line of prose | TC-RQW-012 | tests/acceptance/writer/test_write_requirements.py | pass | yes |
| REQ-RQW-014 prose lines | TC-RQW-014 | tests/acceptance/writer/test_prose_a05.py | pass | yes (five exact lines) |
| REQ-RQW-015 comment marks | TC-RQW-015 | same | pass but weak | the three examples are exact; the scenario's closing claim "no line of the output ends the comment early" is only asserted as `not "*/ here"`, not for the output in general. That gap hid F-1 |
| REQ-RQR-010 rationale (`- -2`) | rationale only | none (text) | n/a | the code behavior is as stated (verified by hand: `-(-2)`) |
| F-5 names / file name | tests/unit/test_verification_findings_slice3.py (5 tests) | pass | n/a (no requirement) |
| F-6 split, C901 | ruff | pass | n/a |

Requirement requirements without a running test: none.

## 4. Closing of the slice 3 findings
| Slice 3 finding | State |
|---|---|
| F-1 duplicate ids (names stay pilot warnings by owner decision) | closed: duplicate and empty id are errors (REQ-RQR-017), many duplicates all report the first line |
| F-2 no constraint / second constraint | closed (REQ-RQR-018, 019); `async def constraint` gets a misleading text, see F-3 |
| F-3 empty id | closed (REQ-RQR-017) |
| F-4 silent forms | mostly closed (REQ-RQR-022..024); remaining silent forms in F-3 below |
| F-5 message names | closed (tests); the rule itself is unspecified, F-4 below |
| F-6 C901 | closed: `translate.main` split, rule enabled, clean |
| F-7 prose / `*/` | closed in text, but defective in code, see F-1 below |
| F-8 unspecified behavior | closed: `_unconstrained`, negated bool, `- -2` rationale |

## 5. Findings (code against specification, both directions)
Severity: M medium, L low. Inputs were run through `python -m snakeoil translate` and the real pilot; scratch files under the scratchpad directory.

- **F-1 (M, Phase 3 fix, Phase 3 test strengthening) Prose with `/*/` or `*/*` breaks the SysML text.** `break_marks` uses one regex pass `/\*|\*/`, left to right without overlap. Prose `/*/` becomes `/ */`, which contains the comment end: the doc comment ends early and the rest is parsed as SysML. Pilot: `REJECTED: mismatched input '*' expecting '}'`; `translate` exits 0 with only the prose warning. `/*/*/` becomes `/ */ * /`... (also ends early). `*/*` becomes `* /*`, which still contains a comment start, against REQ-RQW-015 ("nothing in the prose looks like a comment mark"). Example input: a requirement docstring `"""/*/ then */* and /**/"""`. This is an output-injection style fault (a model author's prose changes the structure of the output), though no execution. Fix: apply the replacement until no `/*` or `*/` remains, or insert the space between every `/` and `*` pair in either order; add a stage-1 test with `/*/`, `*/*`, `/*/*/` that asserts the whole output has exactly one comment end per doc comment.
- **F-2 (L, Phase 3) A docstring of only blank lines is written as an empty doc block with a prose warning.** `"""` + space + newline + two spaces + `"""` gives `doc /*` and ` */` and the warning "the prose ... is not verified". The pilot accepts it. A docstring of only spaces on one line gives nothing (fine). REQ-RQW-014 is about prose with more than one line; blank prose should count as no prose (no warning, no doc), as the one-line case does. Cause: `ast.get_docstring(clean=True)` returns a non-empty value of newline characters; the writer tests `if requirement.prose`.
- **F-3 (L, Phase 2) Silent forms remain.** All exit 0 without message: a subject declared twice (the second is ignored; only a wrong first is reported), a requirement class decorated twice (`@requirement(id="A")` and `@requirement(id="B")`: only the first is used, B is lost, also in the same-id case), extra decorators on a `@staticmethod` constraint (`@property` is ignored). `@builtins.staticmethod` is rejected (recognized by the plain name only, harmless). `async def constraint` is not a recognized constraint and gets the warning "has no constraint", although one was written; say "async" or "unsupported" instead. Same class of gap as slice 3 F-4; owner decides whether to specify.
- **F-4 (L, Phase 2 wording) Behavior no requirement states.** (a) The name in brackets: class or function name, else the source text with whitespace collapsed and cut at 40 characters with `...` (`reader/source.py`). REQ-DIA-001 and 004 only say "name". Add to REQ-DIA or the requirement problem requirements, or log under "Unspecified behavior" (the log has no entry for it). (b) Problem order: errors for a requirement class that is not at top level are reported first (a `walk` over the whole tree before the class loop), so output is not in line order (example: line 12 before line 8). REQ-DIA says "in the order they were reported", so this is consistent, but the reader's own order is neither source order nor stated. (c) `translate` now passes the file name to `write_structure` (REQ-WRT-005 warnings), fine, not in a requirement.
- **F-5 (L, Phase 3, mechanical) The generated mirror is stale.** `model_sync.py --spec-dir specs/snakeoil --check` reports ERROR M2: root `specification.sysml` differs from its source; `TR-SL3-001` `Applies to` lacks TC-RQR-022..024 and the dependencies for them. At bfc2961 the check had 0 errors, so this is new, caused by the A-06 change of `test-requirements.md` after the mirror was last written. Fix: `model_sync.py --write` (mirror is generated; do not hand-edit).
- **F-6 (note) Config and test gaps.** `pyproject.toml` gained `extend-select = ["C901"]` and `max-complexity = 10`; the log says the owner reviews it, no approval is recorded. TC-RQR-018 does not check exit code 0 / translation as its scenario says (my manual run: exit 0).

### Checked and fine (adversarial runs)
- Prose: `/*`, `*/`, `/**/` (becomes `/ ** /`), blank lines (` *`), trailing spaces (stripped), leading blank lines, unicode (kept, pilot ACCEPTED), quotes, backslashes, U+2028 and form feed as line separators (become separate lines, pilot ACCEPTED), a line starting with `*` (` * * star line`), a line that is `*/` (` * * /`): all accepted by the pilot, except F-1.
- Duplicate ids across many classes (5 and 5000 repeats): each repeated class gets one error naming the first line; a later class with a bad constraint and an earlier valid one with the same id: the later gets only the duplicate error (fine); first with a bad constraint then a valid one: both reported in line order. Exit code 1.
- Nested requirement classes in `if`, `try`, a function, a class and inside another requirement class are all reported; the `walk` excludes exactly the nodes of `tree.body` by identity, so a top-level class cannot be reported (checked with a top-level class next to nested ones; also top-level class with a non-requirement decorator is ignored).
- Constraint as classmethod and non-static function: error at the function line, exit 1. Empty id, non-literal id (`id=ID`: "has no id"), subject as annotation without value, tuple target and lambda: errors, exit 1.
- Name in brackets: statements and expressions give the source text; a multi-line statement is collapsed to one line (`x = 1 + 2`), long text is cut at 40; unparse never gives an empty name for nodes the parser can produce (empty only for hand-built nodes like `ast.arguments`, which the reader never passes).
- Exit codes: 0 only without errors, 1 for model errors (also for several at once), traceback-free.
- Requirement without constraint: parameter `t_unconstrained`; `-True` is an error and `not True` fine (tests, by hand).
- Large input: 20000 requirement classes in 2.5 s, 40000 in 6.6 s (slightly more than linear, probably elsewhere than the new code; no quadratic blowup); prose of 3 MB with 1,000,000 `/*` marks: 0.6 s; 3000 nested requirement classes in functions: 0.25 s. The regex has no backtracking.

## 6. Architecture check
`architecture.sysml` gained `satisfy` links for REQ-RQR-017..024 (RequirementReader) and REQ-RQW-014, 015 (RequirementWriter), matching the code parts: reader/requirements.py, writer/requirements.py. New module `reader/source.py` is a helper inside the Reader (imported by reader/structure.py and reader/requirements.py); it imports only `ast`; no cross-part dependency without a flow. `writer/structure.py` still imports `writer/requirements.py` as before (inside the Writer). `translate.py` composes reader and writer only. No dependency without a flow found.
- `trace_check.py --spec-dir specs/snakeoil --tests-dir tests --src-dir src`: 38 errors, 37 warnings at HEAD and at bfc2961 in a worktree; the output is identical (diff empty). No error or warning concerns REQ-RQR-017..024 or REQ-RQW-012/014/015. The existing errors are the not-yet-planned slice 4 (REQ-BEH, REQ-DGN ... without test-spec entries) and missing markers of other requirements.
- `model_sync.py --check`: bfc2961 0 errors, HEAD 1 error (F-5).

## 7. Static and security review
- No execution of a model: the diff adds only `ast` walking and `ast.unparse` (in `source_name`, guarded for ValueError and RecursionError, with a fallback to the class name); no eval/exec/subprocess added.
- Output escaping: ids and names go through the existing escaping and quoting; prose is the only new text path: F-1.
- Denial of service: `ast.walk` is linear; the regex is linear and has no nested quantifier; recursion errors in `unparse` are caught; deep nesting ends with the existing "too large" message (exit 2).
- `bandit`, `vulture`, `pip-audit` are not installed in `.venv`: not run. No dependency or lock change in the diff (only `pyproject.toml` lint settings).
- Tests under tests/unit carry `@pytest.mark.req` for requirements they do not own (REQ-RDR-009, REQ-WRT-005): harmless but weakens the trace.

## 8. Not checked
- Fresh checkout and lock-file rebuild, CI stage log, `merge_gate.py`, `goal_check.py`, `req_lint.py`, `test_doc_check.py`, `refactor_check.py` (the A-06 `fix:` commit contains tests and src, no refactor-only commit was examined), `agent_config_diff.py`.
- Whether the protected files were installed outside the producing session (relies on the log).
- Human batched review; reference hardware.
- bandit, vulture, pip-audit (not installed).
- Plausibility ratings of slices 2 and 3 (owner's).

## 9. Routing
| Finding | Destination |
|---|---|
| F-1 | Phase 3: regression test first (new, free tests/unit or an approved amendment to TC-RQW-015), then fix `break_marks` |
| F-2 | Phase 3 (blank prose is no prose), plus a wording line in REQ-RQW-013/014 if the owner wants it stated |
| F-3 | Phase 2: owner decides which silent forms to report (subject twice, double decorator, extra decorators, async constraint text) |
| F-4 | Phase 2 wording, or log entries under "Unspecified behavior" |
| F-5 | Phase 3: `model_sync.py --write`, commit the regenerated mirror |
| F-6 | owner records the config review; TC-RQR-018 amendment only if the exit code claim should be tested |
| Notes for Phase 7 | authors who write `/*/` in prose; requirements with only prose give a warning, not an error |
