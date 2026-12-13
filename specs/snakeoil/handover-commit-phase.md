# Handover: commit phase of G-MVP (2026-12-13)

For the session that runs `commit-phase`. History is in `handover.md`; the review is
`review-before-commit-phase.md`.

## State
- **Read first:** `verification-report-g-mvp-3.md` proposes *Not verified* (blockers B-1, B-2). The commit phase may draft documents, nothing merges before a verdict. Its findings replace the list C-1 to C-7 as the source of open issues; H-1 is fixed (`3e63680`), for H-2 the stages `unit` and `unit-pilot` are installed (all 10 pass locally).
- Branch `goal/mvp`, 279 commits and more ahead of `main`; `main` has nothing that is not in it, so no conflicts are expected.
- Nothing pushed since `origin/goal/mvp` (over 40 commits), no CI, no release tag.
- All 8 project stages passed locally on `8648c04`, pilot included.

## Before a merge (not the agent's to decide)
1. Verification: close B-1 and B-2 of `verification-report-g-mvp-3.md` and give verdicts on it and on the A-24 to A-27 reports.
2. Goals: `M-x requirement-agree-goal` for CORPUS, GL5 records, goal acceptance (C-2).
3. CI, or a written decision that local runs count (C-3).
4. Draft requirements: many are still `Draft`, among them the 77 set back on 2026-12-12. Do **not** run `requirement-approve-drafts` on the N-2 files unless all of them are meant.
5. Older owner items in `handover.md` (review log entries, tags of A-26 and A-27, PRT declarations, backup of `third_party/omg-ports/`), not rechecked today.

## Agent's work (drafting needs none of the above)
1. Update `CHANGELOG.md`: it predates most of A-22 to A-27 (errors for constructs that were dropped silently are under no heading).
2. Update `merge-request-g-mvp.md` and `release-notes-v0.1.0.md`; take their open issues from `verification-report-g-mvp-3.md`.
3. Update `deployment/current-state.md`.
4. History: do **not** rewrite it (the `plan-baseline-*` tags point into it); propose a merge as it is.
5. Optional, test first: C-6, C-7.

## Never
Merge, tag, push; set Approved, Verified or Validated; edit protected paths (stage them in
`specs/snakeoil/staging/<name>/` with an install script). Use "maldun" in documents.

## Run
    python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml
The skill's extra tools are pinned in `~/.claude/skills/dev-workflow/assets/static-tools.txt`.
