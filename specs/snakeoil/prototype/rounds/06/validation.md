# Prototype validation: G-OVERLAY.RULES, round 06

Sign with: M-x requirement-sign

**Validated by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22

Prototype state: branch `prototype/overlay` · Where it runs: worktree `.claude/worktrees/prototype-overlay`; `try/walkthrough.py STEP` in this folder

## Outcomes
| Item | What the user tries (step of the walkthrough) | What was observed | Result (met / partly / not met / not tried) | Finding |
|---|---|---|---|---|
| FR-25 | `sensors`: the sensor model, its plain model, the SysML | The sensor model, run inside the box, gives a plain model with three parts and three requirements, and its SysML | met | |
| NFR-13 | `read`, `delete`, `network`; `options`, `time`, `chance` (with `--strict`); `around` for what does not hold | Reading, deleting and network access are refused with the line and nothing is written; time and chance are allowed by default and refused with `--strict` | met | Judged without time and chance; the text of NFR-13 still names them |
| NFR-7 | `network` | A connection to a listener on this machine is refused with the line; the listener is not reached, nothing is written | met | The box has no network of its own |
| NFR-9 | `read`, `delete` | Reading and deleting a file outside the folder of the model are refused with the line; no plain model, marker file unchanged | met | Only one place exists today: the folder of the model |
| FR-13 | the messages of the steps above | The refusals of a forbidden read and of the date under `--strict` name the file, the line and its text | met | The read shows its line twice (traceback and refusal); the date has no traceback |
| NFR-2 | `twice`: the same model twice and in two folders | The sensor model twice and in two folders gives identical plain models; with chance the noted seed makes the plain model again | met | A plain model that read the clock cannot be made again |
| NFR-3 | `outdated`, `edited` | An outdated plain model is warned about by `translate`; a hand-edited one is not overwritten | met | A warning is enough for an outdated one (maldun) |

## Beyond the outcomes
Choices of the agent to agree with or change (`prototype-report.md`, ASM-8 to ASM-10, and the proposed TLS changes).
- Things noticed:
  - Step 1 (sensor model), maldun, 2026-12-22 (chat): "met, the sensor model gives what I expected"
  - Step 2 (read outside), maldun, 2026-12-22 (chat): "met, reading outside the folder is refused as expected"
  - Step 3 (delete outside), maldun, 2026-12-22 (chat): "met, this settles NFR-9 too"
  - Step 4 (network), maldun, 2026-12-22 (chat): "met, the network is refused as expected"
  - Step 5 (time and chance), maldun, 2026-12-22 (chat): "Should we really forbid these things in the overlay?" and "This should be a user decision, maybe someone wants to generate a series of models."; then "Could we switch the flags? we allow chance and time by default, but can enforce them for testing?" and "yes, build it that way, test first"
  - NFR-13, maldun, 2026-12-22 (chat): "met, without time and chance NFR-13 holds"
  - Step 6 (messages), maldun, 2026-12-22 (chat): "met, the messages point to the place I wrote"
  - Step 7 (same input), maldun, 2026-12-22 (chat): "met, the same input gives the same plain model"
  - Step 8 (outdated, edited), maldun, 2026-12-22 (chat): "met, a warning is enough for an outdated plain model"

## What this changes
| Finding | Goes to | Change |
|---|---|---|
| Whether a model may use time or chance is the decision of the person who runs it, e.g. to generate a series of models (maldun, step 5) | rule 4, NFR-2, NFR-13 (proposed wording) | Done during the validation: time and chance allowed, `--seed`, `--strict`, `-o`. The text of NFR-13 and NFR-2 is maldun's to change |
