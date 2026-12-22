# Prototype validation: G-OVERLAY.BUILD, round 05

Sign with: M-x requirement-sign

**Validated by:**
**Date:**

Prototype state: branch `prototype/overlay` · Where it ran: worktree `../SnakeOIL-prototype-overlay`; `examples/overlay_sensors/` and the wrong cases in `specs/snakeoil/prototype/rounds/05/try/`

## Outcomes
| Item | What the user tried (Given / When from the outcome) | What was observed | Result (met / partly / not met / not tried) | Finding |
|---|---|---|---|---|
| FR-25 |  |  |  |  |
| FR-24 |  |  |  |  |
| FR-1 |  |  |  |  |
| FR-2 |  |  |  |  |
| FR-13 |  |  |  |  |
| NFR-3 |  |  |  |  |

## Beyond the outcomes
Choices of the agent to agree with or change (`prototype-report.md`, ASM-1 to ASM-7).
- Things noticed:
  - Step 1 (data file and model), maldun, 2026-12-22 (chat): "while this seems unfamiliar to a modeler, the initial goal was to make modelling accessible to Python programmers. For me the code looks fine."
  - Step 2 (plain model), maldun, 2026-12-22 (chat): "yes, this is what I expected"
  - Step 3 (SysML and pilot), maldun, 2026-12-22 (chat): "yes, this is the SysML I would want"
  - Step 4 (fourth sensor), maldun, 2026-12-22 (chat): "yes, the fourth sensor works as I expected"
  - Step 5 (wrong cases), maldun, 2026-12-22 (chat): "could we make the messages more pythonic with an exception. The overlay also would probably benefit from leveraging the pdb"
  - After step 5, maldun, 2026-12-22 (chat): "yes, I approve the suppressions, and read rules at requirement(). However, why i it important to restrict this rule? Isn't it more to point at a Python design flaw than actually a rule that has tobe enforced?" The refusal of a loop variable was removed.

## What this changes
| Finding | Goes to | Change |
|---|---|---|
| Messages as Python exceptions, and a way into pdb (maldun, step 5) | the overlay of this round | Done during the validation: traceback for failing code, `RuleError`, `DefinitionError`, `PlainModelError`, and `--pdb` |
| Rules are read at `requirement()`, and a loop variable is no longer refused (maldun) | FR-2 (proposed wording); `prototype-report.md` ASM-3 | Done during the validation |
