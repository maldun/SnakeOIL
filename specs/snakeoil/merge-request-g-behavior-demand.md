## SnakeOIL: what a requirement demands is written in plain Python (G-BEHAVIOR.DEMAND)

**Goal:** G-BEHAVIOR.DEMAND (subgoal of G-BEHAVIOR; supervised)   **Branch:** goal/behavior.demand → goal/behavior
**Accepted by:** – (supervised; the person who merges)
**TLS:** specs/snakeoil/top-level-spec.md   **HLS:** specs/snakeoil/high-level-spec.md
**Goal record:** specs/snakeoil/goals/G-BEHAVIOR.DEMAND/goal.md
**Plan:** specs/snakeoil/plan.md (T-52 to T-63, T-72 to T-75)
**Verification reports:** verification-report-g-behavior-demand.md and -2 to -8. Reports 7 and 8 hold: Verified with accepted deviations, signed by maldun 2026-12-26
**Implementation log:** specs/snakeoil/implementation-log.md

### What changes
- Demands: a requirement states its demand in ordinary Python, in a short form (a function) or a long form (a class with values, cases and conditions), and can have stricter versions.
- Helpers: a function that is left out of the model is reported; the mark `unsafe` says that its code stays unchecked.
- Messages: typical mistakes in a demand are errors with their place, and nothing is written.
- Limits: `limits(...)` in the model, `--max-parts` and `--recursion-limit` protect against models that grow or nest too much.
- Overlay: it refuses a requirement function, a rule or a version that it cannot write, in place of leaving it out. Rare forms remain, see below.

### Requirements implemented
The requirements named under "Implements" of each task in `plan.md`; the evidence is in the verification reports.

### Plan amendments
- A-67 to A-76: requirements and findings while planning and after prototype run 07
- A-77: unused local name, type parameters
- A-78, A-80, A-81: limits of the translator, their texts and where they may stand
- A-82: the overlay refuses a requirement that it cannot write

A-79 belongs to `goal/connect.value`.

### Frozen requirements unchanged (goal_check.py --parent-ref)
One finding: **REQ-SRD-077** (frozen by G-MVP, shared by CORE and CORPUS) has changed. Amendment A-75, signed by maldun on 2026-12-24, added one sentence to its rationale and a history entry; the requirement text is the same. The rule asks for a joint amendment at the parent, and there is no entry in "Joint amendments" of `goals/G-MVP/goal.md`. The merge accepts this, or maldun adds the entry.

The other errors of `goal_check.py` (GL5 and a few more) are the known kind that `goal/behavior` reports too; the shared requirements of G-BEHAVIOR are frozen later (decision of 2026-12-23 in its `goal.md`).

### Resolved feedback items
None recorded for this goal.

### Checks
Local runs, accepted by maldun in place of CI (chat, 2026-12-26): there is no CI setup.
- `10f6d0c`, clean checkout by the reviewer of report 8: all 15 stages pass (unit 789 + 2, accept 944 + 59, integrate 21 + 13, smoke 18).
- The commit to be merged gets its own run in a clean checkout, because `merge_gate.py` asks for it. The gate prints the result.

### Known issues / accepted deviations
- The overlay still leaves out some requirements without a message (V-32, V-33, two forms of T-73), and it is slow with many requirement classes. All are listed in `goals/G-OVERLAY/goal.md`, "Findings taken over".
- V-37: some rules of `limits_calls.py` have no test; the code was right where probed.
- V-38: an imported requirement class whose metaclass cannot be hashed ends the overlay with a traceback; nothing is written.
- Secrets scan, bandit, semgrep and pip-audit: deferred to G-CONCEPT.DIST (accepted in report 2). A secret in the history would be public after a push.
- P-14: no user document describes the new forms yet (Deploy). P-8: the validation criterion is not set (Validate).

### Conflict resolutions
None: `goal/behavior` has not moved since the branch point (`b63f62e`), so the merge is a fast-forward. The history is not rewritten, because much of it is already on the remote.

### For the person who merges
```
python3 ~/.claude/skills/dev-workflow/scripts/merge_gate.py --allow-local --approved-by "maldun"
git fetch . goal/behavior.demand:goal/behavior
git push origin goal/behavior.demand goal/behavior
```
The second line moves `goal/behavior` forward and refuses anything but a fast-forward.
