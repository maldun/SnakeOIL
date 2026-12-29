## SnakeOIL: a member declared again replaces the inherited one (G-REDEFINE)

Sign with: M-x requirement-sign

**Goal:** G-REDEFINE (iteration goal; supervised)   **Branch:** goal/redefine → main
**Accepted by:** – (supervised; the person who merges, `M-x requirement-sign` on the line of `goal.md`)
**TLS:** specs/snakeoil/top-level-spec.md   **HLS:** specs/snakeoil/high-level-spec.md
**Goal record:** specs/snakeoil/goals/G-REDEFINE/goal.md
**Plan:** specs/snakeoil/plan.md (T-88 to T-91; T-92 to T-95 follow A-96 to A-99)
**Verification report:** specs/snakeoil/verification-report-g-redefine.md, six runs. Verdict: verified with accepted deviations, decided by maldun 2026-12-29 (`9e1d46f`)
**Implementation log:** specs/snakeoil/implementation-log.md

### What changes
- A member declared again: an attribute, a part or a port that replaces an inherited one is written as a redefinition (`attribute :>> power : Integer default = 100;`), over two unrelated general classes as `:>> A::m, B::m`.
- Every plain value is written `default =` (T-88), so that a class below may state another one. A formula or a bound end stays `=`. This changes the output of existing models.
- What cannot replace an inherited member is an error: another kind, a type that does not fit, a port written `Port[...]` or `@port`, a new value for a formula or a bound end. A relation with the name of an inherited one gets a warning. A model that was accepted before may need a new name.
- `redefines(Class.member)` may name a class that inherits the member. The name written for a mark is the plain name only if it reaches the marked declaration; else it names the class, from the root (`$::`) if a member hides the class.

### Requirements implemented
- New: REQ-STR-048, REQ-STR-049, REQ-STR-050, REQ-DGN-052, REQ-DGN-053, REQ-DGN-054, REQ-DGN-055, REQ-SRD-138, REQ-SWR-072.
- Changed: REQ-SWR-006, REQ-SRD-070, REQ-SWR-043.

The tasks that implement them are in `plan.md` and `implementation-log.md`; the evidence is in the verification report.

### Plan amendments
All approved by maldun.

| Amendment | Decides | Date |
|---|---|---|
| A-92 | a member declared again (new requirements, `default =`) | 2026-12-27 |
| A-94 | `redefines` may name a class that inherits the member | 2026-12-28 |
| A-95 | `redefines` over two general types is written `:>>` | 2026-12-28 |
| A-96 | a name declared again below a class that renamed it | 2026-12-28 |
| A-97 | a mark that names a class above the one that renamed the member; record of the third model of TC-SWR-093 decided 2026-12-29 | 2026-12-28 |
| A-98 | the plain name in a mark has to reach the part from the declaration the mark names | 2026-12-28 |
| A-99 | a class that renamed one of two declarations; a class hidden by a member | 2026-12-29 |

### Frozen requirements unchanged (goal_check.py --parent-ref)
Not applicable: an iteration goal without a parent.

### Resolved feedback items
- FB-04 (a member declared again is not written as a redefinition): Implemented.
- FB-01 is not resolved by this branch: G-IMPORT.PAIR (T-86) resolved it and it is on `main`. A-94 answers finding F-3 of the Verify of that goal.

### Known issues / accepted deviations
Accepted by maldun with the verification report; details and proposed fixes in `known-issues.md`.
- KI-01 (F-17, major): two different classes of the same name, from two files, below one class that renamed the member of one: a mark below gets the plain name. The pilot rejects the text, or, if the other member is a part, accepts it and redefines the wrong member. Exit code 0. No `.pyoil` file of the repository has this shape.
- KI-02 (F-18, low): below a class that renamed one member, a declaration is now written `:>> engine` instead of naming both; no test pins either form.
- KI-03 (F-19, low): two checks of A-99 are missing.
- KI-04 (F-6, low): nine new requirements have no place in the node tree (`decomp_check.py`: 9 errors).
- F-16 is closed by a unit test (`9726be5`), which no second session has verified.

### Conflict resolutions
`main` (`1119f6c`) was merged into the branch (`ed94127`); the branch is pushed, so it was not rebased.
- One conflict, `CHANGELOG.md`: this goal's three lines are the section "Added: a member declared again (G-REDEFINE)" in `main`'s "Unreleased" layout. The other lines of the branch's old list are not repeated, because `main` already has them. The summary line under "Unreleased" does not name this goal; the release notes can add it.
- Every other file merged without a conflict (`README.md` was changed on both sides).

`git show --remerge-diff ed94127` shows the resolution.

### Checks
Local runs, not CI (there is no CI setup). Clean clone of the merge commit `ed94127`, clean tree, `run_stages.py --stages stages.yaml --keep-going`, 2026-12-29: **all 15 steps pass**.

| Stage | Step | Result |
|---|---|---|
| 0 | format | pass (358 files) |
| 1 | lint, types, pyright, ty, constants, complexity, node-borders | pass |
| 1 | unit | 1145 passed, 2 deselected |
| 1 | accept | 1130 passed, 87 deselected |
| 1 | integrate | 21 passed, 13 deselected |
| 4 | unit-pilot | 2 passed |
| 4 | integrate-pilot | 13 passed |
| 4 | accept-pilot | 87 passed (702 s) |
| 4 | smoke | 18 passed |

Stage 1 took 132 s against a budget of 120 s (a warning). `third_party` is linked from the main checkout; there `omg-ports` resolves to the main checkout's `omg-examples`, whose files were the same as the clone's.

Merge gate (`merge_gate.py --allow-local`, on `ed94127`, without an approval): every required step of stages 1 and 4 is "ok, pass on this commit"; result **BLOCKED: 1 approval(s) by a person needed, 0 given**.

Not run in this Commit: `trace_check.py`, `goal_check.py`, the other document checks.

### History
The history is not rewritten. Proposal of the agent: keep it and merge with a merge commit.
- The branch is pushed, and the verification report, the amendments, the log and the known issues name commits by their hash. A squash or rebase breaks these references.
- Plan amendment commits (with the red tests) stay separate from the task commits, as they should.
- Against a squash: the rule "one commit per task" is not fully met. T-93 and T-94 have two commits each, and T-93 to T-95 have no `Task:` and `Requirements:` lines. A squash would tidy this and lose the order of test and code.

| Choice | maldun |
|---|---|
| Keep the history, merge commit (proposed) | [x] Mal'Dun Finsterschreck |
| Squash into one commit | [ ] |

### For the person who merges
The gate counts the runs for exactly the commit that is merged, and the commits after `ed94127` change documents only. So bring the clone to the tip, run the stages up to 3 again (the stage 4 runs are reused), then ask the gate:
```
cd /tmp/claude-1000/commit-redefine/clone && git pull --ff-only && python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml --upto 3 && python3 ~/.claude/skills/dev-workflow/scripts/merge_gate.py --allow-local --approved-by "maldun"
cd /home/maldun/prog/Skills/SnakeOIL && git switch main && git merge --no-ff goal/redefine && git push origin main goal/redefine
```
G-BEHAVIOR.EFFECT waits for this merge.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-29
