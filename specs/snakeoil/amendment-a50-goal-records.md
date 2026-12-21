# Amendment A-50 (proposed 2026-12-20): the goal records of G-MVP describe the work as it was done (finding M-4)

Draft for maldun. This file changes nothing. After your decision I stage a script that edits
the goal files (not protected; staged because the changes touch state words and a signed
agreement line, which only you change), as for A-42.

## Why
`verification-report-g-mvp-4.md`, M-4: the goal records say something other than the work.
Before any `Accepted by` can be signed (maldun, 2026-12-20) the records have to be true.

## What the records say, and what happened
| | Record | Work |
|---|---|---|
| G-MVP.CORE | Status *In progress*; Flashlight; line of work `goal/mvp.core`; scope excludes FR-10 and the slice 7 items | slices 1 to 3 merged into `goal/mvp` (2026-11-19); slices 4 to 9, the fixes and A-01 to A-49 were committed on `goal/mvp`. Slices 7 to 9 are the corpus forms of CORPUS; A-42 froze the 66 requirements both goals hold (GL5) |
| G-MVP.CORPUS | Status *Proposed*; Plan `open`, Implement `open`, Verify `open`; "belong to this goal alone"; Agreement row `[x] Mal'Dun Finsterschreck` | the six examples translate and the pilot accepts them; the nine ports are reviewed (A-49); report 4 verified the whole goal |
| G-MVP.SNAKE | Status *Agreed*; Plan `in progress`, the rest `open`; line of work `goal/mvp.snake` | `examples/snake.pyoil` and `snake_game.pyoil` (A-33), the state machines (REQ-SWR) are built, verified (report 4: guards agree on all 32 cases) |
| Branches | `goal/mvp.snake`, `goal/mvp.corpus` named as lines of work | do not exist; `goal/mvp.core` exists and ends at slice 3. Everything after is on `goal/mvp` |
| Agreement table | CORE and SNAKE: `Stefan Reiterer`; CORPUS: `[x] Mal'Dun Finsterschreck` | the sign tool writes the second form everywhere else; project documents use the nickname, not the real name |
| `Accepted by` | `–` in all four goals | the acceptance is signed at the merge into `main` |

## Decisions (my recommendation first; if you sign without a remark, the recommendations are taken)
1. **Structure.**
   - **A (recommended): keep the three subgoals and describe the delivery.** The frozen table, the scopes and the agreements stay (nothing for `goal_check` to relearn); the Phases and Status say what happened: the work of CORE, SNAKE and CORPUS was done in the line `goal/mvp`, verified as one goal, and awaits the merge.
   - B: dissolve the subgoals (Status `Dropped`) and move scope, frozen table and agreement into G-MVP. Cleaner at the end, but it rewrites 66 frozen rows and the scope of four goals for no gain at the merge.
   - C: change nothing, carry M-4 as a known issue into the release.
2. **State words under A.** G-MVP.CORPUS: Status `Agreed`; Phases Plan, Implement, Verify `done`, Commit `in progress` with the sentence "worked in the line of G-MVP; verified with the whole goal (report 4); merged with G-MVP". G-MVP.SNAKE: the same, Status stays `Agreed`. G-MVP.CORE: Status unchanged (*In progress*), Commit row names the same merge. G-MVP: Plan and Implement `done`, Verify stays `done`, Commit `in progress`. (Status *In progress* is not used for the subgoals: no line of work was ever started for them; *Agreed* is true.)
3. **Lines of work.** The names `goal/mvp.snake` and `goal/mvp.corpus` stay in the records (GL9 needs the form), with one added sentence in the Commit row of each: "no branch; the work is on `goal/mvp`".
4. **Names in the Agreement table.** The two `Stefan Reiterer` rows and the `[x] Mal'Dun Finsterschreck` row become the same form, `Mal'Dun Finsterschreck` (the name `requirement-sign` writes), with the original date; the tick `[x]` is removed. It is your signed field, so it changes only with this signature and with the script you run.
5. **Acceptance.** `Accepted by` of G-MVP.CORE, SNAKE, CORPUS and G-MVP is not touched by the script. You sign all four together at the merge of `goal/mvp` into `main` (`commit-phase`), on the merge request and the report; the order is CORE, SNAKE, CORPUS, then G-MVP.

## What this does not settle
- GL1 (G-MVP and G-SNAKE both open): ends with the merge, as the goal tables already say.
- VAL-001 and VAL-002: the goal files describe them (Flashlight plus six; Snake), `test-spec.md` has only VAL-001, with another meaning (the owner trusts the check verdict). That is a question for Phase 7, not for the records of the work; carried in the report as M-4 (d).
- GL11 warnings (large scope without subgoals) for CORE, CORPUS, SNAKE and G-SNAKE.
- The branch history: no new branch is made after the fact.

## Cost
One script for four goal files (about 30 lines changed), its dry run, one log entry. No requirement, check or protected file changes. I check afterwards: `goal_check` (GL1, GL10, GL11 only), `model_sync`, `spec-form`.
