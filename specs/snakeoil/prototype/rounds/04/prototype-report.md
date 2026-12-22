# Prototype report: G-IMPORT.PAIR, round 04

Sign with: M-x requirement-sign

Status: Prototype (reviewable draft, no product guarantees until parts are `real`) · Location: `specs/snakeoil/prototype/rounds/04/` · Worktree and branch: `../SnakeOIL-prototype-import`, `prototype/import` · Level: MVP · Date: 2026-12-22
Scope: G-IMPORT.PAIR (FR-14, FR-17 same folder, FR-19, FR-23, NFR-8) · Budget: one agent session (kept) · Authorization: `rounds/04/run.md` · Status table: `specs/snakeoil/prototype/status.md`

## Question
Can two model files be translated into results that the OMG pilot accepts together, with Python's import rules, a clear stop for every wrong import, and names through a module?

## Hard requirements (top-level only)
"Met?" is the agent's own view; maldun judges in `validation.md`.

| ID | Outcome (short) | Met? |
|---|---|---|
| FR-14 | car uses the engine of another file, origin visible, accepted together | yes, for parts, attribute and port definitions and unit types; other kinds are refused with a message |
| FR-17 | only named places are searched (here: the same folder) | yes; a link inside the folder is followed (NFR-9, G-IMPORT.PACKAGES) |
| FR-19 | first problem stops, file, line, reason, chain, nothing written | yes |
| FR-23 | `so.Part`, `e.Engine` give the same result as single names | yes |
| NFR-8 | same results in another folder or machine | yes for another folder; a second machine was not tried |

## What was built
- `src/snakeoil/model_set.py`: finds, orders and reads the files; all import messages.
- `src/snakeoil/module_names.py`: turns `so.Part` and `e.Engine` into plain names before the readers run.
- `src/snakeoil/support/imports.py`: what a file gets from other files (data only).
- Small changes in the readers (imported names count like those of the library), `translate.py` (one result per file) and `refcheck` (`check --together`, new file `together.py`).
- Example `examples/import_pair/` (both forms), wrong cases in `rounds/04/try/`, 21 tests in `tests/unit/test_import_pair_round04.py`.

Try it: `rounds/04/try/try.sh`. All parts are `working`, none is `real`.

## Findings
- The central risk R-14 is settled: the pilot accepts both files in one session, imported file first, and rejects the car alone. The check finds the order itself.
- Also accepted by the pilot: a class derived from an imported part, `redefines` on an imported member, imported port definitions and `Conjugate`, attribute definitions, an alias of an imported part, a state machine about an imported part, a constraint path over three files, a module named with a SysML keyword (`part.pyoil`).
- `engine = Engine()` beside `from engine import Engine` is normal Python, but the pilot rejects the result: the usage hides the package. The prototype refuses it with a message.
- FR-19 and the approved check TC-SYN-002 pull in different directions: FR-19 says a missing file stops the run, TC-SYN-002 expects `import os` to end with exit code 0. The prototype ignores Python's own modules with a warning, as today, and stops for every other name.
- The first version broke `tools/probe_library_features.py`, which uses a function of `translate.py`; the fast checks did not show it, the large one did. Fixed.

## Known gaps
- **Two files with a class of the same name.** If the car file defines its own `Sensor` and the imported engine has a different `Sensor`, a constraint such as `c.motor.sensor.hot` is looked up in the wrong one and a correct model is refused. Plan has to say how a type reference carries its file (IF-002).
- If writing fails part-way through a set (full disk), results already written stay.
- `node_boundary_check` reports nothing about the new top-level files; Plan assigns them to a node.

## Assumptions and choices the prototype made
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-1 | With `-o out/car.sysml` the engine's result goes beside it as `out/engine.sysml` | a folder option; one combined result (FR-18, later) | assumed |
| ASM-2 | Without `-o` only the car's result is printed, with a note | print all | assumed |
| ASM-3 | Everything importable can be imported unless marked `@private` | only what is marked `@public` (FR-15) | agreed by maldun 2026-12-22, FR-15 has a new text; the `__` prefix and `Engine.Valve` come with G-IMPORT.HIDING |
| ASM-4 | Actions, requirements, state machines cannot be imported yet | all kinds at once (R-15) | assumed |
| ASM-5 | `from m import *`, `import X as Y`, relative and dotted imports stop with a message | support them | OQ-7, OQ-17, G-IMPORT.PACKAGES |
| ASM-6 | Python's own modules (`import os`) stay a warning | an error | TC-SYN-002 |
| ASM-7 | The same name from two modules in one file is refused, also as `e.X` and `f.X` | write qualified names | assumed |

## Modules (the agent's split) and specification written during the run
| Module (sub-node) | Interfaces | Why it is its own unit | State |
|---|---|---|---|
| Model set (`model_set.py`) | calls the readers per file; gives files in dependency order | folders, search paths and hiding will change it | working |
| Module names (`module_names.py`) | syntax tree in, syntax tree out | independent of files; also serves the language's own names | working |
| Joint check (`refcheck/together.py`) | files in, one verdict per file | the combined result (FR-18) will reuse it | working |

No high-level spec, requirement or architecture drafts were written in this run; the tables above are the input for Plan.

## Proposed TLS changes (the agent only proposes; the owner decides)
| Item | Why | Proposal |
|---|---|---|
| FR-19 | Python's own modules are not model files | Add: an import of a module of Python itself is ignored with a warning, or say that it is an error too |

## Prototype tests
| Question | Command (repeatable) | Result |
|---|---|---|
| FR-14, FR-17, FR-19, FR-23, NFR-8 | `PYTHONPATH=src .venv/bin/python -m pytest -q tests/unit/test_import_pair_round04.py` | pass, 21 tests, 2026-12-22 |
| R-14, the pair on the real pilot | `rounds/04/try/try.sh`, part B | pass, both ACCEPTED, 2026-12-22 |
| Nothing old broke, fast | `PYTHONPATH=src .venv/bin/python -m pytest -q` | pass, 1253, 2026-12-22 |
| Nothing old broke, real pilot | `PYTHONPATH=src .venv/bin/python -m pytest -q -m large` | pass, 89, 2026-12-22 (run in four parts) |

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Model set, module names, joint check | `src/snakeoil/` | adapt | Works; module names move to the overlay, and two classes of the same name in different files can be mixed up |
| Messages for wrong imports | `model_set.py` | adopt | Read one by one by maldun, clear after two improvements |
| Example pair and wrong cases | `examples/import_pair/`, `rounds/04/try/` | adopt | Can become the accepted cases |
| Choices ASM-1 to ASM-7 | above | adapt | ASM-1 and ASM-3 agreed; ASM-6 (`import os`) depends on the overlay; the rest is reviewed in Plan |

**Decided by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22

## Effect on the TLS
R-14 answered. OQ-8 (a module reached twice) works as one module. OQ-7 stays as it was: no `*`, no renamed single name.
