# Top-Level Specification, addendum: a strict core and an overlay that may use Python

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-22
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`: new top-level items FR-24 to FR-27 and NFR-12. On approval they move into `top-level-spec.md`; until then this file is the draft. Drafted by the agent from maldun's answers of 2026-12-22.

Approved by: owner

Merged into `top-level-spec.md` on 2026-12-22. **NFR-12 of this file is NFR-13 there**: the number 12 was already planned for distribution (G-CONCEPT.DIST). This file stays as the record, for the rules of section 3 and for the notes of sections 4 and 6.

## 1. Context
The language gets two parts. The **overlay** lets a programmer use Python freely, for example to build definitions from a data file. It writes a **plain model**. The **core** turns plain models into SysML and does nothing else. Only the plain model has to be found again when SysML is translated back (FR-8).

Decided by maldun (2026-12-22, chat):
- The overlay may run Python code, but with rules; classes built at run time from data files are the driving example.
- Modules written in SnakeOIL are described (they are models, as in FR-14); modules written in Python need promises.
- The overlay's output is a file the core can process. Its name is maldun's suggestion: `engine.pyoil` gives `engine.pure.pyoil`, so there is no additional file type.
- Names through a module (FR-23) belong to the overlay.
- The six rules of section 3 are right.
- Only functions used in the behavior of the modelled system need a promise; functions that only help to build the model need none.
- A model that is already plain keeps its name and goes straight to the core.
- The goal is split into four subgoals: BUILD, RULES, PLAIN, PROMISE.

## 2. Top-level requirements
- FR-24: The system shall turn a model that uses Python features into a plain model that people can read, and shall translate exactly that plain model.
  - Outcome: Given a car model that reaches the engine through a module name, when it is processed, then a plain model appears beside it that names the engine directly; and when only the plain models are handed to someone else and translated there, then the result is the same.
- FR-25: The system shall let a model build its definitions by running Python code, also from data files of the project.
  - Outcome: Given a data file with three sensors (name, unit, limit) and a model that builds one part and one requirement for each, when it is processed, then the plain model holds three parts and three requirements with the numbers of the data file, and the reference tooling accepts the result; and given a fourth sensor in the data file, then processing again adds it without a change to the model.
- FR-26: The system shall let the behavior of a model use a function of a Python module only together with its promise (FR-21), and shall keep that promise in the plain model.
  - Outcome: Given a step that uses a square root from a Python module, when no promise is stated for it, then the user is told the function, the file and the line, and nothing is written; given the promise, then the result shows the function with its promise, listed as not proven.
- FR-27: The system shall translate a plain model without running anything in it, and shall refuse whatever has no place in the result.
  - Outcome: Given a plain model with an import of a Python module or a loop that builds parts, when it is translated, then the user is told file, line and that this needs the overlay, no result is written, and nothing of the model has run.
- NFR-12 (Safety, reproducibility): Python code of a model runs only by the rules of section 3.
  - Outcome: Given a model whose code tries to read a file outside the project, to delete a file, to reach the network, or to use the time of day or chance, when it is processed, then the user is told what was tried and where, no plain model is written, and nothing outside has changed.

## 3. Rules for running Python (decided by maldun, 2026-12-22)
| # | Rule | Reason |
|---|---|---|
| 1 | Code runs only when the user asks for the overlay; translating a plain model never runs anything | A model from someone else can be translated without risk (DR-5 stays true for the core) |
| 2 | Code may read files in the places the project names, nothing else; it writes nothing, the overlay writes the plain model | NFR-9 |
| 3 | No network | NFR-7 |
| 4 | Same model and same data give the same plain model: no time of day, no chance | NFR-2, NFR-8 |
| 5 | The plain model says what it was made from, and an outdated one is reported | Otherwise an old plain model is translated unnoticed |
| 6 | A plain model made by the overlay is not edited by hand; the overlay does not overwrite one that was | A hand edit would be lost silently |

Note (2026-12-22, maldun, round 06): rule 4 no longer holds as written. Time and chance are allowed, and refused on request; see NFR-2 in `top-level-spec.md`.

Rules 2 and 3 cannot be enforced by Python itself: code that runs in Python can get around checks made in Python. They need a separation provided by the operating system. How is a question for the prototype and for Plan.

## 4. What it touches
| Item | Effect |
|---|---|
| DR-5, REQ-SYN-002 (a model is never executed) | Stay for the core. The overlay needs its own wording, an amendment in Plan |
| DR-6 (preparse step, unused) | Becomes the overlay |
| FR-8 (SysML back to the language) | Gives the plain model, not the Python code that built it |
| FR-1 (editors and style checkers) | Editors do not see definitions that exist only at run time; they see them in the plain model |
| FR-23 | Moves from G-IMPORT.PAIR to this goal; the prototype of round 04 (`module_names.py`) is its first piece |
| `import os` in a plain model | Today a warning, exit code 0 (TC-SYN-002, protected); FR-27 makes it an error, an amendment |

## 5. Open questions
| Question | Impact | Default until decided |
|---|---|---|
| Does FR-26 mean the behavior of the modelled system, while functions that only help to build the model (reading the data file) need no promise? | High | RESOLVED 2026-12-22 by maldun: yes, they leave no trace in the plain model except their result |
| Must a hand-written strict `engine.pyoil` be renamed to `engine.pure.pyoil`? | Medium | RESOLVED 2026-12-22 by maldun: no, the core accepts every plain model, whatever its name |
| If `engine.pyoil` and `engine.pure.pyoil` both exist, which one does an import of `engine` mean? | Medium | For the core the plain one; it is reported if it is outdated |
| Are plain models kept under version control? | Low | Yes, they are what is reviewed and translated |

## 6. Notes for Phase 2 (technology, tried on 2026-12-22)
- A class built at run time (`type(...)`, from JSON) can be read back completely: name, kind, text and fields.
- A rule inside such a class cannot: Python gives back only its source text (`s.value <= rows[0]["limit"]`), not the finished rule (`s.value <= 80.0`). The overlay has to get the finished rule another way, for example by calling the rule with recording objects. This is the main technical risk.
- The compiler accepts the file name `engine.pure.pyoil`, but names the package `'engine.pure'`, and an import of `engine` does not find the file. `.pure` has to be left out of the module name.
- `ideas/patterns-goal-notes.md` (families of parts, templates, models from data) describes the same need. Its question 1 (may a model itself compute?) is answered by maldun's decision: yes, in the overlay.
