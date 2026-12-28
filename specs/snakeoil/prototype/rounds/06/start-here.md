# Start here: round 06, G-OVERLAY.RULES

For the agent of the fresh session. Prototype runs are built on **Sonnet** (`CLAUDE.md`). Start only when `run.md` carries maldun's signature.

## Read first, in this order
1. `run.md` beside this file: what you may do, what not, the assumptions, when to stop.
2. `specs/snakeoil/goals/G-OVERLAY.RULES/goal.md`: the three outcomes.
3. `specs/snakeoil/tls-addendum-overlay.md`, section 3: the six rules. NFR-12 there is NFR-13 in the top-level spec.
4. `../05/prototype-report.md` and `../05/validation.md`: what exists, its known gaps, and the form of the two documents you write at the end.

## Set up
- Worktree `.claude/worktrees/prototype-overlay` in the main project folder, branch `prototype/overlay`; `goal/behavior` is merged (2026-12-22). `.venv` and `third_party` are links to the main tree: do not commit them.
- `PYTHONPATH=$PWD/src .venv/bin/python -m snakeoil.overlay [--pdb] MODEL.pyoil`; `-m snakeoil translate MODEL.pure.pyoil -o OUT.sysml`; `-m snakeoil.refcheck check --together A.sysml B.sysml` (podman image `snakeoil-dev`).
- Fast tests: `PYTHONPATH=$PWD/src .venv/bin/python -m pytest -q`. The `-m large` suite takes about 11 minutes: run it at the end.

## What round 05 left open
| Item | Where |
|---|---|
| The code of a model, and of the model files it imports, can do anything | `overlay/run.py` |
| An old plain model stays after a failed run, and `translate` does not notice it is outdated (rule 5) | `overlay/build.py`, core |
| Only a file without the overlay's first line is protected from overwriting; a hand edit below it is lost (rule 6) | `overlay/build.py` |
| `dict` order is stable, but the order of a `set` of texts changes from run to run (rule 4) | hash seed |
| `translate` on an unbuilt model gives an empty result (FR-27, goal PLAIN; not this round) | core |

## First task: the separation (R-17)
Checks written in Python can be got around by Python. The operating system has to separate.

Measured on 2026-12-22 with `bwrap --unshare-all`, only `/usr` and one folder bound read-only, system Python 3.15 (the project uses 3.12, whose environment must be bound too):

| Tried by the code | Result |
|---|---|
| read a file outside | stopped |
| write into the bound folder | stopped |
| reach the network | stopped |
| time of day, `random`, `os.urandom` | **allowed** |
| start-up cost | about 0.01 s |

On this machine `bwrap`, `podman`, `unshare` and `systemd-run` are there, `firejail` and `nsjail` are not; the kernel lists `landlock`. Only `bwrap` was tried.

Compare at least two ways before building, and write down where each fails. Questions the choice has to answer:
- **Time and chance.** A namespace does not stop them. `OC-1` asks that code using them is stopped; `OC-2` asks that two runs give the same result. Running twice finds only some cases. Say plainly what cannot be had.
- **What goes inside.** Run, rule reading and writing of the classes happen in the model's process (`requirement()` reads rules at once). A likely cut: that process returns text, and the process outside checks it with the core and writes the file (rule 2). Treat what comes back as untrusted.
- **Errors and debugging.** `OverlayError` and its traceback have to come back across the border, and maldun asked for `--pdb` and `breakpoint()`. A shared terminal can be a way out: check it.
- **The message.** A stopped act has to name the line of the model, which a bare `OSError` inside a box does with a traceback but without saying which rule was broken.
- **No separation available:** refuse to run, never run unprotected.

## Rules that are easy to miss
- Hostile tests touch only what they made themselves (`run.md`).
- A new suppression (`noqa`) needs maldun's approval before the commit; ask, do not add it quietly.
- Protected paths and the code standard: `CLAUDE.md`. Complexity 8, constants in constants modules.
- Say "maldun" in documents. Commit by path; no push.
- Never fill in a signature, a date beside it, or a verdict of maldun.
- Give maldun commands as one single line starting with `!`.

## At the end
1. `prototype-report.md` (carry-over decisions and signature empty) and `validation.md` (verdicts empty) in this folder; a row in `../../status.md` as `working`.
2. Tell maldun plainly what works, what does not and what was not tried. Do not call it secure.
3. Then the validation, one step at a time, in plain words, showing the files in the chat. Wait after each step and enter the verdict. Open the documents for signing with `emacsclient -n`.
