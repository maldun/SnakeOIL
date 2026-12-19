# Verification brief: amendment A-35 (fixes of the A-34 findings)

You verify work you did not write. Branch `goal/mvp`; implementation commit `cfad8e3`
(verify the HEAD when you start, and say which commit you checked). Load the skills
`dev-workflow` and `verify-phase`, follow `verify-phase`. If your context holds the A-34 or
A-35 session, stop.

| Change | Baseline | Implementation | Text |
|---|---|---|---|
| A-35 | `79eeb09` (A-34 implemented) | `cfad8e3` | `verification-report-a34.md`; log "Amendment A-35" |

Findings it answers: H-1, H-2, M-1, M-2, M-3, L-1 to L-5, L-7 of `verification-report-a34.md`.
Read that report first. Not fixed on purpose: M-4 (independence), L-6, G-1, G-2.
Requirements: REQ-STR-043, REQ-SWR-066, REQ-SWR-067 (new), REQ-REF-012 (all Draft).
Checks: TC-SWR-081 to 087, TC-REF-017 to 020. TC-SWR-086, 087, TC-REF-019, 020 have no test
requirement yet: they wait for `staging/a35/install-a35.sh` (maldun runs it). Do not run it.

## Rules
- Work in your own clone under `/tmp/claude-1000/s/271222264139/scratchpad/v35/`; copy
  `third_party/` into it (never commit it). Use the repository `.venv` with `PYTHONPATH` set to
  your clone's `src`. Needs podman and the image `snakeoil-dev` for the large checks.
- In the repository write only `specs/snakeoil/verification-report-a35.md`. Do not change code,
  tests or requirements; set no Status line. No commit, push, tag or stash. A refused command
  stays refused; report it.
- Use the nickname "maldun". Probe models and mutation scripts stay in the scratchpad; name the folder.
- Treat every claim as unchecked: "1129 fast pass, 36 new cases, all 10 stages pass (own run),
  examples and OMG ports translate, 90 library names complete".

## Questions
1. Findings: is each reproduction from the A-34 report now fixed? Re-run against `79eeb09` and `cfad8e3`.
2. Library features (REQ-SWR-067, `writer/library_features.py`, 90 names): the set was probed
   against pilot 2026-09.1 with a `satisfy` path and a `perform` usage. Find names it missed
   (other library types and other places: `ref`, `bind`, `connect`, `exhibit`, `assert`, `send`,
   `accept`, `then`, transitions, requirement and constraint bodies). Find names in it that are
   false errors (the pilot accepts and the meaning does not change).
3. Hidden names in package, state machine, derivation and inherited bodies: derive probes from
   the SysML name-resolution rules. Which names still hide something with exit 0? Which
   harmless names are errors? Compare `79eeb09` and HEAD on one probe set; every change from
   accepted to rejected must match a requirement. Check the new inherited message.
4. Comparison (`tools/model_compare.py`, `tools/Dump.java`): `MultiplicityRange` handling
   (`[1]` = `[1..1]`, `[*]` = `[0..*]`, bound order), unnamed element signature hash,
   connector source/target. What is still `equal` for models that differ, and `different`
   for models that mean the same? Hash collisions or order dependence?
5. Mutation: mutate `writer/hiding.py`, `library_features.py`, the changed parts of
   `structure.py`, `model_compare.py` and `Dump.java` in a scratch copy; which mutants survive
   the new unit and large checks (A-34 report: 13 of 59 and 14 of 26 survived)?
6. Protected material: `git diff 79eeb09 HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml`
   must be empty (the staged copy under `staging/a35/` is not installed).
7. Regressions: whole fast suite, `-m large`, all stages (`python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml`),
   ruff, strict mypy on `src` and `tools`, all examples and ports translate and are accepted
   by the pilot. Does the output of examples differ from `79eeb09`?
8. Requirement quality: do REQ-SWR-066 and 067 say one thing each, match the code, and not
   contradict neighbours? `trace_check` (expect 4 errors, the four TCs above), `req_lint`,
   `model_sync --check`, `test_doc_check`.
9. Docs: CHANGELOG, log, handover, staging script; say what is stale. Check that
   `install-a35.sh` is idempotent without running it on the repository (dry run in a copy).

## Report
`verification-report-a35.md` in the style of `verification-report-a34.md`: verdict
proposal, findings by severity with a way to reproduce each, a table of the A-34 findings
(fixed, partly, not fixed), checks run, what you could not check. You propose; maldun decides.
Leave "Proposed by" with your model name and end with two empty lines `- Decided by:` and `- Date:`.
