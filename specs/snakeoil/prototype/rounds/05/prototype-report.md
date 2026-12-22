# Prototype report: G-OVERLAY.BUILD, round 05

Sign with: M-x requirement-sign

Status: Prototype (reviewable draft, no product guarantees until parts are `real`) · Location: `specs/snakeoil/prototype/rounds/05/` · Worktree and branch: `../SnakeOIL-prototype-overlay`, `prototype/overlay` · Level: MVP · Date: 2026-12-22
Scope: G-OVERLAY.BUILD (FR-25, part of FR-24, FR-1, FR-2, FR-13, NFR-3) · Budget: one agent session (kept) · Model: Sonnet · Authorization: `rounds/05/run.md` · Status table: `specs/snakeoil/prototype/status.md`

## Question
Can Python code in a model build parts and requirements from a data file, and can the finished rules be written down as a plain model that a person reads and the core translates?

## Hard requirements (top-level only)
"Met?" is the agent's own view; maldun judges in `validation.md`.

| ID | Outcome (short) | Met? |
|---|---|---|
| FR-25 | three sensors in a data file give three parts and requirements, accepted by the pilot; a fourth needs no change to the model | yes |
| FR-24 | a plain model appears beside the model and is exactly what is translated; names through a module are named directly | partly: translating it is a second command; an imported file that needs the overlay must be processed first, by hand; whether the plain models alone are enough elsewhere was only tried for the round 04 pair |
| FR-1 | editors and checkers still work on the model | yes for the sensor model (ruff, mypy strict, pyright, ty); the built definitions do not exist for an editor, only in the plain model |
| FR-2 | the plain model means the same | yes for every case tried; one limit under "Known gaps" (a value changed later) |
| FR-13 | problems point to the place the programmer wrote | yes for failing code and refused rules; an error in a built part points to the statement that built it, not to the data row |
| NFR-3 | nothing written on a failure | yes; a plain model from an earlier run stays where it is |

## The first task: the finished rule (R-16)
| Way | Holds? | Where it fails |
|---|---|---|
| Call the rule with a recording object | **no** | Silently wrong: `isinstance(s.value, float) or s.value < 1` came back as `s.value < 1`; `s.value is not None` as `True`; an f-string as the object's address. Refused: `and`, `not`, `0 <= x <= 5`, `in`, `abs()` |
| Syntax tree of the rule, with the captured values put in | **yes** | Needs the source (a rule made by `eval` is refused). Two lambdas on one line are told apart by the column positions of the code |

The second is built: every part of a rule that does not mention the subject is computed, the rest stays as written. The rule is read when `requirement(...)` is called (maldun, during the validation), so it takes the values of that moment and a rule made in a loop keeps the value of its round. `implies` and `always` must really be those of snakeoil.

## What was built
- `src/snakeoil/overlay/` (command `python -m snakeoil.overlay MODEL.pyoil`): `run.py` runs the model statement by statement, `rules.py` finishes the rules, `emit.py` writes built classes, `plain.py` assembles the plain model, `build.py` has the command.
- Statements that the plain model can hold are **copied as written**; only building code is replaced by what it built. So hand-written parts, actions, state machines and wiring keep their form.
- The plain model is checked by the core before it is written; if the core refuses it, nothing is written and the message names the place in the model.
- Changes in the core: `.pure` is left out of the module name; an import of `engine` takes `engine.pure.pyoil` if it is there.
- Change in the language (`vocabulary.py`): the marks `abstract`, `private`, `public`, `usage` are now recorded on the class; members that are only annotated exist at run time (finding below).
- Example `examples/overlay_sensors/`, three wrong cases in `rounds/05/try/`, tests in `tests/unit/test_overlay_round05.py`.

- Added during the validation (maldun): failures read as in Python. Failing code of the model keeps its traceback; refusals are shown like a `SyntaxError` with the exception `RuleError`, `DefinitionError` or `PlainModelError` (all `OverlayError`, `overlay/problems.py`). `--pdb` starts the debugger in the frame of the model where its code failed; `breakpoint()` in a model works too. A refused rule is raised inside `requirement(...)`, so it has a traceback and `--pdb` shows the values at that line; refusals made after the run (a definition, the core's check) have none.
- Changed during the validation (maldun): rules are read at `requirement(...)`. A rule that reads a loop variable is no longer refused; only one declared **after** its loop is warned about, since it has the last value of the loop. The messages of `translate` keep their old form.

All parts are `working`, none is `real`.

## Findings
- **Accepted models could not be run as Python.** `connect(Person.request_port, ...)` names a member that is only annotated; Python has no such attribute. Four of the example models failed this way. No one had noticed, because nothing runs a model. The overlay has to run them, so the vocabulary now provides such members at run time only; type checkers see no change. This is a decision about the language (below).
- **The plain core gives an empty result for a model that needs the overlay.** `translate sensors.pyoil` warns that the loop is ignored and writes an empty package with exit code 0. That is what FR-27 is to end (not in this round).
- A rule with a refused call, such as `isinstance`, is refused by the core's check of the plain model, not by the overlay; the core's readers are the one place that says what a plain model may hold.
- A mark or `doc(...)` applied by building code would have been lost without a word; it is now refused.

## Known gaps
- **NFR-13 is not enforced.** The code of the model, and of the model files it imports, can do anything Python can. Only our own models may be processed.
- A rule has the values of the moment of `requirement(...)`. Model code that calls the rule later would see a later value, so there the two differ. Rules made in a loop and declared after it have the last value of the loop (warning).
- Only parts and requirements can be built by code. Built attribute types, ports, actions, states and part usages are refused.
- A name from the data must be a Python name: a sensor "Room Temperature" is refused.
- A hand-written requirement whose rule uses a value is rewritten as a whole; comments inside it are lost. Comments between statements are not copied, those at the head of the file are.
- Rule 5 and 6 (an outdated or hand-edited plain model) are not built. Only a file without the overlay's first line is protected from being overwritten.
- Helper modules in Python beside the model cannot be imported. Not tried: a second machine, large data files.
- `node_boundary_check` reports nothing about the new package; Plan assigns it to a node.

## Assumptions and choices the prototype made
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-1 | A definition belongs to the model if the module holds it under its own name (`globals()[name] = ...`) | the overlay collects every class that is created | assumed |
| ASM-2 | A built definition without such a name is an error | leave it out | assumed |
| ASM-3 | A rule takes the values at `requirement(...)`; declared after its loop, it is warned about | refuse a rule that reads a loop variable | decided by maldun (chat): read at `requirement()`; the warning is the agent's |
| ASM-4 | Written statements are copied; only building code is replaced | write the whole plain model new from the run | tried: all examples come out unchanged |
| ASM-5 | A model that is plain already is left alone and no file is written | write the plain model anyway | decided by maldun (addendum, section 1) |
| ASM-6 | Names from data are used as they are, no rewriting | turn "Room Temperature" into `Room_Temperature`; quoted SysML names | assumed |
| ASM-7 | The command is `python -m snakeoil.overlay`, without options | a sub-command of `snakeoil`; `-o` | assumed |

## Modules (the agent's split) and specification written during the run
| Module | Interfaces | Why it is its own unit | State |
|---|---|---|---|
| Run (`run.py`) | model in; statements with what each defined | the rules of NFR-13 will enclose it | working |
| Rules (`rules.py`) | a function in, a finished expression out | the risk R-16; testable alone | working |
| Emit (`emit.py`) | a class in, source text out | grows with each kind of definition | working |
| Plain model (`plain.py`) | a run in, text and line map out | rules 5 and 6 go here | working |

No high-level spec, requirement or architecture drafts were written in this run; the tables above are the input for Plan.

## Proposed TLS changes (the agent only proposes; the owner decides)
| Item | Why | Proposal |
|---|---|---|
| FR-24 or a new item | Accepted models did not run as Python | State that every plain model is also valid to run as Python |
| FR-2 | Python looks a value of a rule up late | Say that a rule takes the values it has when the requirement is declared |

## Prototype tests
| Question | Command (repeatable) | Result |
|---|---|---|
| FR-25, FR-2, FR-13, NFR-3 | `PYTHONPATH=src .venv/bin/python -m pytest -q tests/unit/test_overlay_round05.py` | pass, 2026-12-22 |
| The sensor result and a built imported engine on the real pilot | `refcheck check --together` | ACCEPTED, 2026-12-22 |
| Nothing old broke, fast | `PYTHONPATH=src .venv/bin/python -m pytest -q` | pass, 1294, 2026-12-22 |
| Nothing old broke, real pilot | `PYTHONPATH=src .venv/bin/python -m pytest -q -m large` | pass, 89, 2026-12-22 (one run; later changes inside `overlay/`, which these tests do not use) |
| Code standard | format, lint, mypy, pyright, ty, constants, complexity, node borders | pass, with three suppressions approved by maldun (T100, S102, S307; `implementation-log.md`), 2026-12-22 |

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Reading back rules from the syntax tree | `overlay/rules.py` | adapt | Works; a rule without source is refused, and Plan has to say which forms are accepted |
| Running, writing built classes, assembling | `overlay/` | adapt | Works; only parts and requirements can be built, and running is not restricted (NFR-13) |
| Members that exist at run time, recorded marks | `vocabulary.py` | adapt | Needed to run accepted models; a decision about the language |
| `.pure` in the core | `support/source.py`, `model_set.py`, `translate.py` | adapt | Works; an outdated plain model is not yet reported |
| Sensor example and wrong cases | `examples/overlay_sensors/`, `rounds/05/try/` | adopt | Can become the accepted cases |
| Choices ASM-1 to ASM-7 | above | adapt | ASM-3 and ASM-5 decided; the others are reviewed in Plan |

The table was filled after the signature, as the agent had suggested: maldun, 2026-12-22 (chat): "fill the carry-over table as you suggested".

**Decided by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22

## Effect on the TLS
R-16 answered: the syntax tree with the captured values. The open question on FR-26 is not touched.
