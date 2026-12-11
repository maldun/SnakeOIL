# Verification brief: amendment A-26 (fixes of the A-24/A-25 verification)

For a fresh agent that did not see the implementation chat. Load the skills `dev-workflow` and `verify-phase` first and follow `verify-phase`: you are a reviewer, **do not change code or tests**; you may write `verification-report-a26.md` and run checks. If your context contains the A-26 sessions (the fixes, the wording, this brief), stop. Use the nickname "maldun" for the owner. Scratch files go to the session scratchpad, not `/tmp`. Never use `git stash` or `git checkout` in the working tree; work in a scratch copy.

This brief was written by the session that wrote the fixes F-1 to F-7 and the requirement texts. Treat its statements as claims to check, and look for what it leaves out.

## What this is
`verification-report-a24-a25.md` (verified `1fd625a`, verdict proposal *Verified with findings*, 9 findings) led to A-26: F-1 to F-7 fixed test first, F-8 (stale docs) fixed, F-9 (Draft items) left to maldun. This is a verification of A-26 only: the fixes, their checks, the accepted requirement wording and the stage change. It is not a verification of the goal.

## State to check (do not fix)
- Branch `goal/mvp`, verify the HEAD at the time you start (this brief follows `65dfd58`). Range: `1fd625a..HEAD`. Nothing is pushed; there is no CI.
- Commits: F-1 and F-2 `0e33c4c`, staging `3162869`, F-3 `e0c6270`, F-4 `41e0f5b`, F-5 `9eb0e9e`, F-6 `4e0ba4d`, F-7 `d44c82f`, docs `8ed895e`, stage change by maldun `95c24db`, requirements `dd62b8e`, `bbdb96b`, test requirements installed by maldun (in `65dfd58`).
- Changed code: `reader/structure.py`, `reader/states.py`, `reader/requirements.py`, `reader/source.py`, `reader/actions.py`; new `tools/no_skips.py`; `stages.yaml` (step `accept-pilot`). New unit tests: `tests/unit/test_lost_constructs_f2.py` to `_f7.py`, `test_no_skips.py`. All are unprotected unit tests; the scenarios TC-SRD-125 to 127 and TC-RQR-036 point to them in intent, but the tests carry no `req` marker yet (trace warning, not a finding unless you think it is).
- **Approval records:** A-26 is still headed "proposed" and is not approved. What exists: maldun approved the wording proposal (`staging/a26/requirement-wording-proposal.md`, Status Approved, 2026-12-11), ran the two install scripts in `staging/a26/`, and decided that REQ-RQR-033 stays a warning. Check whether the records say this and whether it is enough under P9. All Draft items stay Draft (F-9).
- Needs `third_party/` (OMG files and ports in `third_party/omg-ports/`, untracked, only on this machine) and a container engine for the large checks. Copy them into a clean clone; never commit them (EPL-2.0).

## Scope
- Findings F-1 to F-8 of `verification-report-a24-a25.md`: for each, say fixed, partly or not fixed, with evidence.
- Requirements: changed Texts of REQ-SRD-109, 110, 116, 117, 118, 119, REQ-RQR-018, 030, 031; new REQ-SRD-120 (N-2.1), REQ-SRD-121 (N-2.1), REQ-SRD-122 (N-2.3), REQ-RQR-034 (N-2.2). REQ-SRD-120 and 122 are the proposal's single REQ-SRD-120, split by node by the implementer: check the split loses nothing and contradicts nothing.
- Checks: TC-SRD-125 to 127, TC-RQR-036 (new), TR-A24-001 to 003 (changed), the unit tests listed above.
- Sources: `implementation-log.md` (A-26 and parts 2 to 7), `staging/a26/`, `test-spec.md`, `architecture.sysml` (new `satisfy` links), `handover.md`, `deployment/current-state.md`, `CHANGELOG.md`.
- Not in scope: the older findings of the G-MVP reports, the goal acceptance, F-9.

## Decisions of maldun
- Earlier ones (2026-12-05): see `verification-brief-a24-a25.md`.
- 2026-12-11: wording proposal accepted as written; REQ-RQR-033 stays a warning; the install scripts were run by maldun.
- Not decided: the six "equivalent mutants" of F-6 and the left-out items (`@private @private` repeats lose nothing; TC-SRD-115 still exempts the action in its protected code; `ruff format` of three protected test files; `tests/unit/test_runner_concurrency.py` in no stage). Say whether you agree.

## What the implementer says (verify it, do not trust it)
- 922 fast and 50 large checks pass (the large run was last repeated after F-6; after F-7 only fast ran); `ruff check` and strict mypy on `src` clean; all examples and OMG ports translate; `trace_check` 0 errors (35 warnings), `req_lint` 0 errors (length and sentence warnings on the long approved Texts), `model_sync --check` clean.
- Each fix was written test first and was red before; F-6 added tests for 11 of 17 mutation survivors, six are called equivalent. Check those claims, especially which survivors are really equivalent.
- Mistakes of the same session before: wrong first drafts of two rules in A-24 and A-25, a double error that nobody checked. Expect more of the same kind.

## What to check, beyond the ten checks of verify-phase
1. **Protected material:** `git diff 1fd625a HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml`. Only `stages.yaml` (one line) and the three TR hunks (TR-A24-001, 002, 003) may differ; compare each with the install scripts in `staging/a26/`.
2. **F-1:** `tools/no_skips.py`: does a skipped check, a missing port file, a missing engine and a pytest error (not just a failure) fail the step? What does a machine without `third_party/` report? Does it pass arguments through unchanged, and does it ever hide a failure (exit code, output)? Read `test_no_skips.py` for what it cannot catch.
3. **F-2 to F-5, new errors:** probe every new error on every place it can occur, plain and attribute form, and count the problems (one error, not two): type parameters, repeated base, port member defaults, assignment targets, `@requirement(...)` arguments, `initial` repeats and annotations, second `subject`, `@on_entry`/`@on_exit` arguments, guard/constraint/entry-action signatures, keyword errors naming the keyword, dotted class marks. Derive probes from the Python grammar, not from the new requirements.
4. **No new false errors:** all shipped examples, the nine ports and counter cases still translate. Look for valid Python that a library user would plausibly write and that is now rejected (for example a constraint or guard with a harmless annotation, a keyword-only parameter, a lambda), and say whether a requirement covers it. Compare `1fd625a` and HEAD on the same probe set; list every form that changed from accepted to rejected and match it to a requirement.
5. **Checks that cannot fail for the right reason:** mutate the new code in a scratch copy (each branch of the new checks in `structure.py`, `states.py`, `requirements.py`, `source.py`, `no_skips.py`) and see which test fails. Re-evaluate the six equivalent mutants. Compare each test with its scenario step by step.
6. **Requirement quality:** do the changed Texts and the new REQ-SRD-120 to 122, REQ-RQR-034 say what the code does, one thing each (they are long: `req_lint` warns)? Look for contradictions with older requirements, rationales that still carry behaviour the Text does not state, parents and `satisfy` links, and whether REQ-RQR-033 (warning) and REQ-RQR-030 (error for an annotated constraint) agree with the code.
7. **Pilot:** `pytest -q -m large` in full, `pytest -q` fast, and `snakeoil.refcheck check` on the translations of the shipped examples. Repeat the large run: it was not repeated after F-7.
8. **Docs match:** `implementation-log.md` (headings, part 7), `handover.md`, `deployment/current-state.md`, `CHANGELOG.md` (Known limits), `docs/deviations.md`: list what is stale or says something the code does not.
9. **Trace:** `trace_check.py`, `req_lint.py`, `req_graph.py` (known: 31 errors G7 on REQ-SYN-012 to 042), `goal_check.py` (known: GL4, GL5), `sysml_check.py`, `model_sync.py --check`, `decomp_check.py --require-files`, `test_doc_check.py` for the new tests.

## Output
`specs/snakeoil/verification-report-a26.md`, in the style of `verification-report-a24-a25.md`: verdict proposal (Verified, Verified with findings, Not verified), a table with F-1 to F-8 (fixed, partly, not fixed), protected-material section, re-run table (commands and results), verification matrix, new findings F-1.. with severity, minimal reproduction and the requirement concerned, process notes. Do not edit requirements, tests or code; do not set any Status line. Commit only the report, with a message that names the branch commit you verified, if the person who started you asks for the commit. Keep probe models and mutation scripts in the scratchpad and name the folder in the report.
