# Notes: a name in front of `bind`

Status: wanted by maldun (2026-12-26), **not planned yet**: no goal, no requirement, no amendment.

## What maldun wants
Setting a variable to `bind` should simply be ignored by the overlay in the future. Read as: the **name** is ignored, the binding itself counts. Found in `concept/development_workflow.pyoil` of the repository SnakeOILSalesmanSkill, where it was written like the `connect` lines around it:

```python
give_feedback = bind(QASkill.feedback, feedback)    # allowed, means the same as
bind(QASkill.feedback, feedback)
```

SysML v2 for both: `bind QASkill.feedback = feedback;`

**Only in the overlay (decided by maldun, 2026-12-26):** the core language should mirror SysML; convenience belongs in the overlay. REQ-DGN-039 therefore stays as it is for the core language.

Why it comes up: `check = connect(...)` needs a name, so the same is easily written for `bind`.

## Today (tried 2026-12-26 with the source of `goal/connect`, `e6cba4b`)
"bind must be a statement of its own in a part class, with two ends: 'give_feedback = bind(QASkill.feedback, feedback)'"

This is intended there: REQ-DGN-039 (Approved, fixed) covers "an assigned result" in its rationale. Where: `statement` in `src/snakeoil/reader/connections.py`. `bind_call` already finds the assigned form.

## Until then
Write `bind(...)` without a name.

## Open questions (from the agent, not decided)
1. Silently, or with a hint that the name has no effect?
2. What if the name is used later (`subsets`, another `bind`)? Proposal: an error, because the name stands for nothing.

## Related
- `subsystem-boundary-notes.md`: `bind` of an own port to a port inside.
- Also left to the overlay by maldun (2026-12-26): the value of a port that `bind` names (`feedback: Verdict = Verdict()`), so that `feedback: Verdict` is enough.
