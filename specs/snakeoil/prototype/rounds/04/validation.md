# Prototype validation: G-IMPORT.PAIR, round 04

Sign with: M-x requirement-sign

**Validated by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22

Prototype state: branch `prototype/import` · Where it ran: worktree `../SnakeOIL-prototype-import`; `specs/snakeoil/prototype/rounds/04/try/try.sh` runs parts A to D and the wrong cases 1 to 6

## Outcomes
| Item | What the user tried (Given / When from the outcome) | What was observed | Result (met / partly / not met / not tried) | Finding |
|---|---|---|---|---|
| FR-14 | Step by step with the agent: `car.pyoil`, `engine.pyoil` and both results read in Emacs; verdicts of the pilot shown by the agent. Changing `engine.pyoil` and translating again was not tried | `car.sysml` is what maldun expects, the origin is visible (`import engine::Engine`); the pilot accepts both together and rejects the car alone | met | – |
| FR-17 | `engine.pyoil` lies only in the folder `elsewhere`; the car is translated | Not found, the message names the folder of the car; the other file is not opened (test with a broken file there) | met | – |
| FR-19 | Missing file, wrong name, cycle, file name `my-engine`, a missing file one step further down; the messages read one by one | Each stops with file, line and reason, the last one with the chain; no result is written | met | Two better messages asked for and made: the folder is named by its file, a wrong name lists what the file has |
| FR-23 | The car written with `e.Engine` and `so.Part`, compared with the one of FR-14. Case 6 (a wrong name through the module) follows with the wrong cases | Both results identical | met | Belongs to the overlay (below) |
| NFR-8 | The pair copied to a folder with another name and translated there | Both results identical byte for byte; a second machine was not tried | partly | Second machine: with G-CONCEPT.DIST |

## Beyond the outcomes
Choices of the agent to agree with or change (`prototype-report.md`, ASM-1 to ASM-7), above all:
- ASM-1: the engine's result is written beside the car's. **Agreed by maldun, 2026-12-22 (chat): write both files.**
- ASM-3: everything not marked `@private` can be imported. **Agreed by maldun, 2026-12-22 (chat), FR-15 has a new text.**
- Things noticed:
  - maldun, 2026-12-22 (chat): "We want to import Python for snakeoil as well. But maybe we move this to an overlay". Not decided; affects ASM-6 (`import os` is ignored with a warning) and the proposed change of FR-19.
  - maldun, 2026-12-22 (chat): the try-out script does not say what each part is meant to show.

## What this changes
| Finding | Goes to | Change |
|---|---|---|
| Visibility (maldun, 2026-12-22, chat): everything a module defines can be used unless it is private; `Engine.Valve` reaches what stands inside a class; private is `__` or `@private` | FR-15 (new text, approved); G-IMPORT.HIDING; `ideas/visibility-notes.md` | Nothing changes in this round: ASM-3 agrees with it |
| Strict core and an overlay for Python features (maldun, 2026-12-22, chat) | `ideas/overlay-notes.md` (on `goal/behavior`); ASM-6; the proposed change of FR-19 | A goal of its own; the core compiles `.pyoil` to SysML strictly |
| FR-23 belongs to the overlay, not to the core (maldun, 2026-12-22, chat) | `ideas/overlay-notes.md`; scope of G-IMPORT.PAIR; `module_names.py` | Moves to the goal of the overlay once there is one |
