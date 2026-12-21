# Amendment A-56 (proposed 2026-12-21): Quality lines and a requirement for the code standard (M-7, F-12)

Sign with: M-x requirement-sign

Status: Draft

Draft for maldun. This file changes nothing. After your signature you run the install script
(`staging/a56/install-a56.sh`); I have run it on a copy of the repository outside the working
tree (see "Dry run").

## Why
`quality.md` (drafted 2026-12-21, `5c0b206`) names requirements for each characteristic of
ISO/IEC 25010. The checker (rule Q4) wants each named requirement to carry a `Quality:` line, and
none does: 13 errors. On 2026-12-21 you decided: add the lines; Maintainability gets a requirement;
the four `not now` reasons and the satisfaction target are accepted for now.

## What changes
1. **12 approved requirements get a `Quality:` line** (characteristic, measure, target, context).
   The status stays Approved; the history says "A-56 Quality line added 2026-12-21". The text,
   the test and the acceptance criterion of these requirements do not change.

   | Requirement | Characteristic | Measure and target |
   |---|---|---|
   | REQ-REF-001 | compatibility | translated models that the pilot accepts: all models of the nine OMG ports |
   | REQ-REF-003 | functional suitability | corpus files that get a verdict: every file |
   | REQ-DGN-001 | interaction capability | errors that name file, line and element: every error of the diagnostic set |
   | REQ-TRN-002 | interaction capability | runs whose exit code matches the outcome: every run of the set |
   | REQ-REP-001 | reliability | pairs of translations that differ by a byte: none |
   | REQ-DGN-005 | reliability | SysML files written for a model with an error: none |
   | REQ-REP-002 | security | network accesses during a translation: none |
   | REQ-ENV-009 | security | lock packages without a SHA-256 hash: none |
   | REQ-ENV-010 | security | base images without a digest: none |
   | REQ-CHK-013 | security | pilot archives unpacked with another hash than the pin: none |
   | REQ-CHK-014 | security | examples archives unpacked with another hash than the pin: none |
   | REQ-REP-006 | security | packages, downloads, images missing from the bill: none |

   The measures are things the existing checks already count; I wrote no new target that a
   current check does not meet. REQ-REF-001 moves from the functional suitability row to
   compatibility only: one characteristic per requirement keeps rule Q5 simple.

2. **New requirement REQ-REP-007 "Code standard gates"** (top level, parent NFR-6, status Draft,
   `Quality: maintainability`): the stage ladder checks the format, ruff with complexity 8 and the
   security rules, mypy, pyright, ty, the constants check and `complexipy` 8, over `src` and
   `tools`, and no `type: ignore` is left. It states what A-54 did, so that the standard cannot
   be dropped by accident. Verified by **TC-REP-007** (new, `test-spec.md`) and the protected check
   `tests/acceptance/devenv/test_code_standard_a56.py` (3 checks); **TR-A56-001** says that the
   expectations come from the standard and that the check fails on a limit of 12, on a ladder
   without `ty` and on a file with `type: ignore`.

3. **`quality.md`:** Maintainability names REQ-REP-007; the open points shrink to your targets
   for Validate and the accepted reasons.

## Protected files the script touches
`specs/snakeoil/test-requirements.md` (TR-A56-001 added), `specs/snakeoil/decomposition.yaml`
(step 1 of N-0 also decides REQ-REP-007), `tests/acceptance/devenv/test_code_standard_a56.py`
(new). Nothing in `stages.yaml`.

## Dry run (copy of the repository, not the working tree)
- Second run of the script: nothing changed (it is safe to run twice).
- `quality_check.py`: 0 errors (was 13). `trace_check.py`: 0 errors, 36 warnings, as before.
- `model_sync --write`: 3 files written, no findings. Fast acceptance checks in the copy: 726
  passed (was 723; the 3 new ones). `ruff` and `mypy` clean on the new check.
- The new check has not run against a planted weakening of the real `stages.yaml`; its own third
  check does that in memory (limit 12, no `ty`, a file with `type: ignore`).

## After the install
Approve REQ-REP-007 in Emacs (it is Draft), run `model_sync --write`, then I commit by path and
re-run the fast checks and the ladder. Setting the heading `approved` follows as for A-52 to A-54.

## Decisions
Taken on 2026-12-21 in the conversation (recommendations of this file): Quality lines on the
requirements above; Maintainability is a requirement (REQ-REP-007); the four `not now` reasons
and the satisfaction target stay as drafted. Your signature below is for the amendment as written.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21
