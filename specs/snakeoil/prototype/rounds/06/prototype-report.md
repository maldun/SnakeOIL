# Prototype report: G-OVERLAY.RULES, round 06

Sign with: M-x requirement-sign

Status: Prototype (reviewable draft, no product guarantees until parts are `real`) · Location: `specs/snakeoil/prototype/rounds/06/` · Worktree and branch: `.claude/worktrees/prototype-overlay`, `prototype/overlay` · Level: MVP · Date: 2026-12-22
Scope: G-OVERLAY.RULES (NFR-13, NFR-2, NFR-3, NFR-7, NFR-9, FR-13; FR-25 keeps working) · Budget: one agent session (kept) · Model: Sonnet · Authorization: `rounds/06/run.md` · Status table: `specs/snakeoil/prototype/status.md`

## Question
Can the code of a model of someone else be run so that it is held to the six rules of the addendum?

## Short answer
Rules 1 to 3, 5 and 6 hold in every case tried. The wall of the operating system cannot stop a program from reading the clock. **During the validation maldun decided that time and chance are allowed**, and are refused only on request (`--strict`), as a test and not as a protection. This is a prototype; nothing here is verified and it must not be called secure.

## Hard requirements (top-level only)
"Met?" is the agent's own view; maldun judges in `validation.md`.

| ID | Outcome (short) | Met? |
|---|---|---|
| NFR-13 | a forbidden act is told with its place, nothing is written, nothing outside changes | yes for reading, deleting, writing, network, programs; time and chance are allowed now (maldun), so the text of NFR-13 no longer fits there |
| NFR-2 | same model and data give the same plain model, twice and in two folders | yes for a model without time and chance; with chance the noted seed makes it again; with the clock it does not |
| NFR-3 | nothing written when a rule is broken | yes |
| NFR-7 | no network | yes: the box has no network but its own empty loopback |
| NFR-9 | only named places | yes for the folder of the model and Python's libraries; "places the project names" means only that folder (ASM-A) |
| FR-13 | the message points to the place the programmer wrote | yes for the forbidden acts tried |
| FR-25 | the sensor model still gives its plain model | yes, accepted by the pilot (`-m large`) |
| Goal OC-3 | an outdated or hand-edited plain model is told | yes (rules 5 and 6); outdated is a warning |

## The first task: the separation (R-17)
`try/separation.py` runs the same hostile acts under three ways and judges them from outside (was the file removed, did the listener receive something). Measured on this machine (kernel 7.3.8, Landlock ABI 11, bubblewrap 0.13.1, Python 3.12):

| Act | A: check in Python | B: Landlock | C: bubblewrap |
|---|---|---|---|
| read a file outside | stopped | stopped | stopped |
| write outside, write in the model folder | stopped | stopped | stopped |
| change the mode of a file outside | stopped | **allowed** | stopped |
| delete outside | stopped | stopped | stopped |
| delete outside through `ctypes` | **allowed** | stopped | stopped |
| TCP to a listener on this machine | stopped | stopped | stopped |
| UDP to a listener on this machine | stopped | **allowed** | stopped |
| start a program | stopped | **allowed** | **allowed** (inside the box) |
| time of day, chance | **allowed** | **allowed** | **allowed** |

Chosen: **bubblewrap is the wall; a check in Python gives the message** (and alone stands against time and chance); **a second run** of the model must give the same plain model. Landlock or a seccomp filter as a second wall was not built.

## What was built
- `overlay/sandbox.py`: the box (own file system with Python's libraries and the model folder, both read-only; no network, no other processes, no terminal, empty environment), and the passing of messages, typed input and the result. No box: nothing runs.
- `overlay/child.py`: runs inside the box, gives back the text of the plain model. The process outside treats it as untrusted: it checks its form, checks it with the core and alone writes the file.
- `overlay/guard.py`: names the broken rule and the line (`ForbiddenError`); a model that catches the exception is refused all the same.
- `support/stamp.py`: the plain model ends with a fingerprint of each file read and of itself. `translate` and the overlay warn when it is outdated or was edited; the overlay does not overwrite an edited one, one without fingerprints, or a link.
- Model files are loaded from their source only (a compiled file beside them could hold other code); control characters of the model do not reach the terminal.
- Tests: `tests/unit/test_overlay_round06.py`; two debugger tests of round 05 now type into the debugger. Walkthrough: `try/walkthrough.py`.

- Changed during the validation (maldun, step 5: "This should be a user decision, maybe someone wants to generate a series of models" and "we allow chance and time by default, but can enforce them for testing"): time and chance are allowed. `--seed N` starts chance from N; without it a seed is chosen and, if chance was used, noted in the plain model. A model that used chance and not the clock is run a second time, and a warning says when it cannot be made again. `--strict` refuses time, and chance without a given seed, and compares two runs. `-o OUT.pure.pyoil` names the plain model (`overlay/options.py`). The rules for files, network and programs cannot be switched off.

All parts are `working`, none is `real`.

## Findings
- **A planted file runs outside the box without `-P`** (tried): `python -m snakeoil.overlay` given from inside a stranger's folder puts that folder on Python's search path, and a `json.py` there runs unprotected. The same holds for `translate` (rule 1). With `-P` it does not happen; the usage line says so. A lasting fix is an installed command (distribution).
- **Libraries read the clock while they load** (`logging`): refused at first, now allowed for library code during an import, still refused for model files.
- **`print` of the model** now comes out on the error stream.

## Known gaps: what does not hold
- **`--strict` is a test, not a protection:** a model can switch the check off (`walkthrough.py around`).
- **Not watched:** facts of the machine (host name, processor count), file times, the order of a folder listing. They can make plain models differ between machines.
- The code can read **everything below the model's folder**, hidden files included, and can copy it into the plain model. A model that lies in the home folder sees the home folder. It also reads `/usr/lib` and `/usr/lib64`.
- **No limits** on running time, memory or printed output (ASM-E): a model can hang or fill the memory.
- **Not tried:** another machine or system, a system that forbids user namespaces, a socket or named pipe inside the model folder (a read-only folder probably does not stop connecting to it), Ctrl-C, flaws of the kernel or of bubblewrap.
- The core, outside the box, follows a link in the model folder that names a model file elsewhere, as before.
- **The noted seed reaches the functions of `random`**, not `os.urandom`, `uuid4`, `secrets`, an unseeded `random.Random()` or `random.seed()` without a number. The second run tells of this, but not when the clock was read too. The clock of the box is UTC.
- `-o` must name a `.pure.pyoil` file in the folder of the model. A series is one call for each plain model.
- The fingerprints tell of changes; a person can rewrite them. A file the model only asked about and did not find is not noted.
- Third-party Python packages (of `.venv`) can no longer be imported by a model. Plain models made by round 05 have no fingerprint and must be deleted once.
- In the debugger there is no line editing (arrow keys), since the box has no terminal.

## Assumptions and choices the prototype made
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-A | The code reads only the model folder and Python's libraries | the project names more places | built as assumed |
| ASM-B | Linux only; else the overlay refuses | another box per system | built as assumed |
| ASM-C | Time and chance are allowed, refused only with `--strict` | refuse them | decided by maldun (step 5) |
| ASM-D | `--pdb` and `breakpoint()` work, with the input passed into the box | give the box the terminal | tried on a terminal |
| ASM-E | No limits | limits | none built |
| ASM-8 | An outdated plain model is a warning, translation goes on | an error | decided by maldun (validation, step 8) |
| ASM-9 | The overlay chooses a seed when none is given, and notes it if chance was used | note nothing; refuse unseeded chance | proposed by the agent, agreed by maldun (chat: "yes, build it that way") |
| ASM-10 | A second run only with `--strict`, or to check that a noted seed is enough | run every model twice | assumed |

## Proposed TLS changes (the agent only proposes; the owner decides)
| Item | Why | Proposal |
|---|---|---|
| Rule 4, NFR-13 to NFR-2 | maldun decided to allow time and chance | Strike "or use the time of day or chance" from the outcome of NFR-13. In NFR-2: "the same model, data and seed give the same plain model, unless it read the clock or used chance that no seed repeats, which the plain model says; on request time and chance are refused" |
| NFR-13 / rule 2 | Only one place exists today | Name it: the folder of the model, until a project can name places |

## Prototype tests
| Question | Command (repeatable) | Result |
|---|---|---|
| Rules, messages, fingerprints, debugger | `PYTHONPATH=$PWD/src .venv/bin/python -m pytest -q tests/unit/test_overlay_round05.py tests/unit/test_overlay_round06.py` | pass, 82, 2026-12-22 |
| Nothing old broke, fast tests | `PYTHONPATH=$PWD/src .venv/bin/python -m pytest -q` | pass, 1335, 2026-12-22 |
| R-17 comparison | `.venv/bin/python specs/snakeoil/prototype/rounds/06/try/separation.py` | table above |
| The options, time and chance allowed | `PYTHONPATH=$PWD/src .venv/bin/python -m pytest -q tests/unit/test_overlay_round05.py tests/unit/test_overlay_round06.py` | written red (30 failed), then pass, 108, 2026-12-22 |
| Quick stages with it | `run_stages.py --stages stages.yaml --upto 1` | 11 of 11 pass, 2026-12-22; the real-pilot stages were not run again |
| All stages, real pilot included, before the options | `python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml` | 15 of 15 pass, 2026-12-22 (before the commit; after it only comments of the two suppressions changed) |

Suppressions, approved by maldun (2026-12-22, chat: "yes, I approve both suppressions"): `overlay/sandbox.py` `S603` (starts bubblewrap with our own arguments, no shell); `overlay/child.py` `T100` (the debugger, moved here from `build.py`, where it was approved).

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| The box and the passing of text | `overlay/sandbox.py`, `child.py` | adapt | Held in every case tried; Plan adds limits and tries other systems |
| The check that names the rule | `overlay/guard.py` | adapt | Good messages; its time and chance part is now only a test |
| Second run and comparison | `overlay/build.py` | adapt | Used only for `--strict` and to check a noted seed |
| Fingerprints | `support/stamp.py`, `translate.py` | adapt | Works; a missing file that was only asked about is not noted |
| Walkthrough and comparison scripts | `rounds/06/try/` | adopt | Can become accepted cases |

The table was filled as the agent had suggested: maldun, 2026-12-22 (chat): "fill the carry-over table as you suggest".

**Decided by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22

## Effect on the TLS
R-17 answered: an operating system box (bubblewrap). Rule 4 cannot be had from it.
