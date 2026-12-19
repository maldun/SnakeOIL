# Verification brief: amendment A-34 (hidden names in every body, comparison with place and value)

You verify work you did not write. Branch `goal/mvp`; implementation commit `79eeb09`
(verify the HEAD when you start, and say which commit you checked). Load the skills
`dev-workflow` and `verify-phase`, follow `verify-phase`. If your context holds the A-34
session, stop.

| Change | Baseline | Implementation | Text |
|---|---|---|---|
| A-34 | `e1613be` (plan baseline: red checks) | `79eeb09` | `amendment-a34-hidden-names-and-comparison.md`; log "Amendment A-34" and "A-34 implemented" |

Findings it answers: H-1 to H-3 of `verification-report-a30-a32.md`. Read that report first.
Requirements: REQ-STR-043, REQ-SWR-066, REQ-REF-012 (Draft). Checks: TC-SWR-081 to 085,
TC-REF-017, 018, the guards (an element more, one of two equal elements).

## Rules
- Work in your own clone under `/tmp/claude-1000/s/271222264139/scratchpad/v34/`; copy
  `third_party/` into it (never commit it). Use the repository `.venv` with `PYTHONPATH` set to
  your clone's `src`. Needs podman and the image `snakeoil-dev` for the large checks.
- In the repository write only `specs/snakeoil/verification-report-a34.md`. Do not change code,
  tests or requirements; set no Status line. No commit, push, tag or stash. A refused command
  stays refused; report it.
- Use the nickname "maldun". Probe models and mutation scripts stay in the scratchpad; name the folder.
- The implementer applied a trial written earlier by the same session (`staging/a34/trial/`).
  Treat every claim as unchecked: "17 new cases pass, 1093 fast, all 10 stages pass (own run), all 13 examples and 10 OMG ports translate".

## Questions
1. H-1 to H-3: is each reproduction from the old report now fixed? Re-run them against the
   baseline and against `79eeb09`.
2. Hidden names: derive probes from the SysML name-resolution rules, not from the requirement text.
   Which names still hide something with exit 0 (the pilot rejects, or the meaning changes)?
   Which harmless names are now errors (false errors; L-2 should be gone)? Compare baseline
   and HEAD on one probe set; every change from accepted to rejected must match a requirement.
3. Comparison (`tools/model_compare.py`, `tools/Dump.java`): what does it still call `equal`
   for models that differ? Try kinds the planted checks lack (state machines, constraints,
   multiplicities, redefinitions, imports, visibility, default values, numeric formatting,
   unicode and whitespace in texts). Does it call `different` for models that mean the same?
   Does the "paragraphs differ, wrapping does not" rule hold?
4. Mutation: mutate `writer/hiding.py` and the changed parts of `structure.py`,
   `model_compare.py` and `Dump.java` in a scratch copy; which mutants survive the new checks?
5. Protected material: `git diff e1613be HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml`
   must be empty or match a staged install script in `staging/a34/`.
6. Regressions: whole fast suite, `-m large`, all stages (`python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml`),
   ruff, strict mypy on `src` and `tools`, all examples and ports translate and are accepted
   by the pilot. Does the output of examples differ from the baseline?
7. Requirement quality: do the three texts say one thing each, match the code, and avoid
   contradicting REQ-STR-043's neighbours? `trace_check`, `req_lint`, `model_sync --check`.
8. Docs: CHANGELOG, log, handover; say what is stale.

## Report
`verification-report-a34.md` in the style of `verification-report-a30-a32.md`: verdict
proposal, findings by severity with a way to reproduce each, a table of H-1 to H-3 (fixed,
partly, not fixed), checks run, what you could not check. You propose; maldun decides. Leave
"Proposed by" with your model name and end with two empty lines `- Decided by:` and `- Date:`.
