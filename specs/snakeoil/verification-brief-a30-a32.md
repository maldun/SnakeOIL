# Verification brief: amendments A-30, A-31, A-32 and the licence change

You verify work you did not write. Branch `goal/mvp`, commit `a0edca3`.

| Change | Baseline | Implementation | Text |
|---|---|---|---|
| A-32: a member must not hide a name | `3c24516` | `ab43010` | implementation-log.md "Amendment A-32"; findings H-1, M-1, M-2 of verification-report-a29.md |
| A-30: the output keeps the order of the model file | `7d8d30c` | `054566a` | amendment-a30-source-order.md |
| A-31: translations compared with reference models | `bdd7fd0` | `a0edca3` | amendment-a31-model-equality.md |
| Licence LGPL-3.0-or-later to MPL-2.0 | – | `33b9f48` | relicense-mpl2.md |

## Rules
- Work in your own clone under
  `/tmp/claude-1000/s/138105119158/scratchpad/v30/`; copy `third_party/` into it. In the
  repository write only `specs/snakeoil/verification-report-a30-a32.md`. No commit, push,
  tag or stash. A refused command stays refused; report it.
- Use the repository's `.venv` with `PYTHONPATH` set to your clone's `src`.

## Questions
1. Are the requirements of each change met, also for forms the checks do not use? Does the
   pilot accept the output, and does it mean what the model says? Is anything dropped or
   changed with exit code 0?
2. Can each new check fail (mutants)? Were protected checks or expected files changed other
   than by the staged patches?
3. A-30: is any element lost, doubled or moved wrongly (equal lines, several elements on one
   line, generated port definitions, action usages, late elements)?
4. A-32: names that still hide something without an error, and errors for harmless names.
5. A-31: what does the comparison overlook (try changes of kinds the planted checks lack)?
   Read the reference files and the rewrite rules against the model files and the standard:
   are any wrong, or too generous? How far are the references independent of the translator
   (`tests/helpers/references/rules.md` was written by the implementer)?
6. Licence: does anything still name the old one where it states the current licence; is the
   `LICENSE` text the unchanged MPL-2.0?

## Report
Findings by severity with a way to reproduce each, a verdict proposal per change, what you
ran and what you could not check. You propose; maldun decides. Leave "Proposed by" with your
model name, and end with two empty lines `- Decided by:` and `- Date:`.
