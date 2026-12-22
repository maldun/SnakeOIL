# Prototype validation: G-OVERLAY.BUILD, round 05

Sign with: M-x requirement-sign

**Validated by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22

Prototype state: branch `prototype/overlay` · Where it ran: worktree `../SnakeOIL-prototype-overlay`; `examples/overlay_sensors/` and the wrong cases in `specs/snakeoil/prototype/rounds/05/try/`

## Outcomes
| Item | What the user tried (Given / When from the outcome) | What was observed | Result (met / partly / not met / not tried) | Finding |
|---|---|---|---|---|
| FR-25 | Steps 1 to 4: the sensor model and its data file, the plain model, the SysML; a fourth row added to a copy of the data | Three parts and three requirements with the numbers of the data, accepted by the pilot; the fourth sensor appears with the model unchanged | met | Parts and requirements only; a name from the data must be a Python name |
| FR-24 | Step 2: `sensors.pure.pyoil` read, then translated | A plain model a person can read appears beside the model and is what is translated | partly | Translating is a second command; an imported file that needs the overlay is processed by hand |
| FR-1 | Not shown in the walkthrough; the agent ran the checkers on the model | ruff, mypy strict, pyright and ty pass | met | Definitions built by code exist for an editor only in the plain model |
| FR-2 | Steps 2 and 4, and the rule made in a loop | The rules hold the numbers of the data; each rule of a loop keeps its own | met | A rule has the values of its declaration; model code that calls it later can see others |
| FR-13 | Step 5: the wrong cases; after it the new messages | File, line and reason of the model; traceback for failing code and refused rules | met | `DefinitionError` and `PlainModelError` have no traceback |
| NFR-3 | Step 5: the wrong cases | Nothing is written | met | A plain model of an earlier run stays, and nothing says it is outdated |

## Beyond the outcomes
Choices of the agent to agree with or change (`prototype-report.md`, ASM-1 to ASM-7).
- Things noticed:
  - Step 1 (data file and model), maldun, 2026-12-22 (chat): "while this seems unfamiliar to a modeler, the initial goal was to make modelling accessible to Python programmers. For me the code looks fine."
  - Step 2 (plain model), maldun, 2026-12-22 (chat): "yes, this is what I expected"
  - Step 3 (SysML and pilot), maldun, 2026-12-22 (chat): "yes, this is the SysML I would want"
  - Step 4 (fourth sensor), maldun, 2026-12-22 (chat): "yes, the fourth sensor works as I expected"
  - Step 5 (wrong cases), maldun, 2026-12-22 (chat): "could we make the messages more pythonic with an exception. The overlay also would probably benefit from leveraging the pdb"
  - After step 5, maldun, 2026-12-22 (chat): "yes, I approve the suppressions, and read rules at requirement(). However, why i it important to restrict this rule? Isn't it more to point at a Python design flaw than actually a rule that has tobe enforced?" The refusal of a loop variable was removed.
  - Results, maldun, 2026-12-22 (chat): "I agree" to the results the agent proposed (FR-24 partly, the others met).

## What this changes
| Finding | Goes to | Change |
|---|---|---|
| Messages as Python exceptions, and a way into pdb (maldun, step 5) | the overlay of this round | Done during the validation: traceback for failing code, `RuleError`, `DefinitionError`, `PlainModelError`, and `--pdb` |
| Rules are read at `requirement()`, and a loop variable is no longer refused (maldun) | FR-2 (proposed wording); `prototype-report.md` ASM-3 | Done during the validation |
