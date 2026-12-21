# Verification brief: amendments A-26 and A-27 (second verification, after the fixes of `verification-report-a26.md`)

For a fresh agent that did not see the implementation chat. Load the skills `dev-workflow` and `verify-phase` first and follow `verify-phase`: you are a reviewer, **do not change code or tests**; you may write `verification-report-a26-a27.md` and run checks. If your context contains the A-26 or A-27 sessions (the fixes, the wording, this brief), stop. Use the nickname "maldun" for the owner. Scratch files go to the session scratchpad, not `/tmp`. Never use `git stash` or `git checkout` in the working tree; work in a scratch copy.

This brief was written by the session that wrote the fixes of F-A1 to F-A8 and the A-27 texts. Treat its statements as claims to check, and look for what it leaves out. The old brief is `verification-brief-a26.md`; read it for the method, not for the state.

## What this is
`verification-report-a26.md` (verified `4026b46`, verdict proposal *Verified with findings*, no blocker, F-A1 to F-A8) led to the fixes of A-26 parts 8 to 10 and to the amendment A-27 (split of REQ-SRD-122, new REQ-RQR-035). This verifies those fixes and A-27 only. It is not a verification of the goal.

## State to check (do not fix)
- Branch `goal/mvp`, verify the HEAD when you start (this brief follows `fec493f`). Range: `4026b46..HEAD`. Nothing is pushed; there is no CI.
- Commits: F-A1, F-A2 (code), F-A3 `7d51e4e`; F-A6 `e4606a4`; F-A2, F-A4, F-A5 `656bca7`; A-27 proposed and F-A8 docs `10cc8c4`; A-27 test requirements installed by maldun `911032a`; markers, F-A1 low part, `docs/deviations.md` `96346a6`; `tools/` in the steps format, lint and types (installed by maldun) `65d25af`; A-26 and A-27 signed by maldun `422fafd`; requirements of A-24 to A-27 approved in Emacs `fec493f`.
- Changed code: `reader/structure.py`, `reader/states.py`, `reader/requirements.py`, `tools/no_skips.py`. New or changed unit tests: `tests/unit/test_lost_constructs_f6.py` to `_f9.py`, `test_no_skips.py`.
- **Approval records:** A-26 and A-27 are signed (`Decided by` and `Date` in `implementation-log.md`, headings `approved`, 2026-12-11). In the three N-2 node files **101 items went to Approved in one batch** (`requirement-sign-all`), more than the 22 of A-24 to A-27: the older Drafts of those files too, and the Status of `requirements.md`. Check whether the records are enough under P9, whether `History` lines say what happened, and whether the older items were meant to be approved (flag it, do not undo it). No tag exists for A-26 and A-27.
- Needs `third_party/` (OMG files and ports in `third_party/omg-ports/`, untracked, only on this machine) and a container engine for the large checks. Copy them into a clean clone; never commit them (EPL-2.0).

## Scope
- Findings F-A1 to F-A8 of `verification-report-a26.md`: for each, say fixed, partly or not fixed, with evidence. The agent claims: F-A1 (method and requirement-class duplicates), F-A2 (entry and exit action annotations), F-A3, F-A4 (a, b, c, d), F-A5, F-A6 (1 to 4), F-A8 (1 to 5) fixed; F-A7 (a) closed by the signatures; F-A4 (c) and the rest as the log entries "A-26, part 9 and A-27" and "part 10" say.
- Requirements: REQ-SRD-120 (new wording "class or method of a class"), REQ-SRD-122 to 125 (the split of the old 122), REQ-RQR-035 (new). Check that the split loses nothing and contradicts nothing, that each requirement says one thing, and that `satisfy` links, parents and rationale are right.
- Checks: TC-SRD-125 to 130, TC-RQR-037, TR-A24-001 to 003 and the lines the owner installed for A-27, the unit tests above, the `req` markers added in `96346a6` (are they on the tests that really verify the requirement?).
- Sources: `implementation-log.md` (A-26 parts 8 to 10, A-27), `staging/a26/` and `staging/a28/`, `test-spec.md`, `architecture.sysml`, `handover.md`, `deployment/current-state.md`, `CHANGELOG.md`, `docs/deviations.md`.
- Not in scope: older findings of the G-MVP reports, goal acceptance.

## Decisions of maldun (2026-12-11, questionnaire)
- Entry and exit actions accept no return annotation or `-> None` only; the Text names entry and exit actions; REQ-SRD-122 is split; fix F-A2 tests, F-A4 rest, F-A5, F-A6, F-A7, F-A8; `tools/` joins the steps format, lint, types.
- Not decided, say whether you agree: `@private @private` repeats lose nothing; TC-SRD-115 exempts the action in its protected code; `ruff format` fails on three protected test files; `tests/unit/test_runner_concurrency.py` is in no stage; GL4, GL5.

## What the implementer says (verify it, do not trust it)
- 960 fast checks pass; ruff and strict mypy on `src` and `tools` clean; `trace_check` 0 errors, 32 warnings (older REQ-SYN markers); `model_sync --check` clean; the full large run (50) passed at `911032a`. A large run at HEAD was started after `fec493f`; its result is in the log if the session wrote it, otherwise repeat it.
- The fixes were written test first and were red before. Check the claims, in particular F-A2 (does the test now fail for the right reason?) and the six cases of F-A5.
- The same session made mistakes before: wrong first drafts of rules, a double error nobody checked, a pointer to the wrong file for the requirement items. Expect more of that kind.

## What to check, beyond the ten checks of verify-phase
1. **Protected material:** `git diff 4026b46 HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml`. Only `stages.yaml` (three lines of `tools`) and the A-27 hunks of `test-requirements.md` may differ; compare each with `staging/a26/install-a27-test-requirements.sh` and `staging/a28/install-tools-lint.sh`.
2. **F-A1, F-A2 re-test:** one error per construct on every place it can occur (class, nested class, method, state, requirement class; plain and attribute form; `V(Lamp, Lamp)`, `V(Attribute, Attribute)`, `V(float, float)`); entry and exit action annotations (string, dotted, `-> None`, missing, `-> int`, `Final`, positional-only). Derive probes from the Python grammar, not from the requirements.
3. **No new false errors:** compare `4026b46` and HEAD on one probe set; every form that changed from accepted to rejected must match a requirement. All shipped examples and the nine ports still translate.
4. **`tools/no_skips.py`:** skipped, xfail, collection error, exit code 5, a `--junitxml` of the caller kept; a machine without `third_party/`.
5. **Mutation:** mutate the changed code in a scratch copy (`classify` in `structure.py`, `check_signature` in `states.py`, the constraint form in `requirements.py`, `no_skips.py`) and see which test fails. Re-check the equivalent mutants listed in the old report.
6. **Requirement quality:** REQ-SRD-120 to 125 and REQ-RQR-035 against the code, one thing each, no contradiction with REQ-SRD-027, 115, 117, 119 or REQ-RQR-030 to 034; markers vs. scenarios.
7. **Pilot:** `pytest -q -m large` in full at your HEAD, `pytest -q` fast, `snakeoil.refcheck check` on the translations of the examples.
8. **Docs match:** `implementation-log.md`, `handover.md` (it says "Start here" is after part 10), `deployment/current-state.md`, `CHANGELOG.md` (it predates A-22 to A-27; say what is stale), `docs/deviations.md` (does each row of the new table match the code?).
9. **Trace:** `trace_check.py`, `req_lint.py`, `req_graph.py` (known: 31 errors G7 on REQ-SYN-012 to 042), `goal_check.py` (known: GL4, GL5), `sysml_check.py`, `model_sync.py --check`, `decomp_check.py --require-files`, `test_doc_check.py` for the new tests; the `spec-form` check of requirement-mode on the amendment headings.

## Output
`specs/snakeoil/verification-report-a26-a27.md`, in the style of `verification-report-a26.md`: verdict proposal (Verified, Verified with findings, Not verified), a table F-A1 to F-A8 (fixed, partly, not fixed), protected-material section, re-run table (commands and results), verification matrix, new findings with severity, minimal reproduction and the requirement concerned, process notes. Do not edit requirements, tests or code; do not set any Status line. Commit only the report, with a message that names the branch commit you verified, and only if the person who started you asks for it. Keep probe models and mutation scripts in the scratchpad and name the folder in the report.
