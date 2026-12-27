# Prototype validation: G-CHECK.NEWTON, round 08

Sign with: M-x requirement-sign

**Validated by:**
**Date:**

Prototype state: branch `prototype/newton` · Where it runs: worktree `.claude/worktrees/prototype-newton`; `PROVER_LIBS=/var/opt/claude/snakeoil-third_party python3 walkthrough.py STEP` in `try/`

## Outcomes
| Item | What the user tries (step of the walkthrough) | What was observed | Result (met / partly / not met / not tried) | Finding |
|---|---|---|---|---|
| FR-28 | `good`: the model, its claims, the table for rounding | 4 of 4 proved, with what was assumed, the prover and library, and the table | met | |
| FR-13 | `formula`, `gap`, `missing`: the messages | The file and line of the model, what changed, the false `assert` with numbers, the lemma that no longer fits | met | The counterexample search tries few numbers and can find nothing |
| NFR-3 | `formula`, `gap`, `missing`, `assumptions`, `accuracy` | A claim without a valid proof ends the run with an error; no guess is passed off as a result | met | |
| NFR-14 | `harm`: two hostile proofs | Both refused with what they tried, also the one with good proofs; marker unchanged, listener not reached | met | Judged with the watch added during the validation |

## Beyond the outcomes
- Things noticed:
  - Verdicts: maldun, 2026-12-27 (chat): "all as you say, remove the out-of-place line first, make a note and commit", on
    the agent's view "met" for FR-28, NFR-3, FR-13 and NFR-14 with the limit named for FR-13. maldun ran `good`,
    `formula` and `harm` in the session; `gap`, `missing`, `assumptions` and `accuracy` were run by the agent.
  - maldun, after `formula` (chat): "can we fix the faults?", "change "holds" to "no result" first"
  - maldun (chat): "could we find a way to to fullfil FR-13?", "could we break up the proof in lemmas for the
    model/code segments to locate the problem better?", "yes, try watching the proof with strace"
  - With a hostile proof the line "No counterexample was found" was out of place under each claim; removed.

## What this changes
| Finding | Goes to | Change |
|---|---|---|
| Step `formula`: `converges` was true of a wrong formula | claim of the model | Done during the validation: limited on both sides |
| Step `formula`: the table said `holds` for a claim about a result that never came | table | Done during the validation: `no result` |
| Step `formula`: heading for "proved" with nothing proved; messages repeated | output | Done during the validation |
