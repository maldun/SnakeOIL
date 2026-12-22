# Start here: round 05, G-OVERLAY.BUILD

For the agent of the fresh session. maldun runs this round on **Sonnet** (their decision of 2026-12-22, for this round; the rule in `CLAUDE.md` says Opus for Explore and stays).

## Read first, in this order
1. `run.md` beside this file: what you may do, what not, when to stop. Signed by maldun.
2. `specs/snakeoil/goals/G-OVERLAY.BUILD/goal.md`: the three outcomes.
3. `specs/snakeoil/tls-addendum-overlay.md`: the decisions, the six rules, what was already tried (section 6). NFR-12 there is NFR-13 in the top-level spec.
4. `../04/prototype-report.md` and `../04/validation.md`: form and tone of the two documents you write at the end.

## Set up already
- Worktree `../SnakeOIL-prototype-overlay`, branch `prototype/overlay`, from `prototype/import` with `goal/behavior` merged. `.venv` and `third_party` are links to the main tree: do not commit them.
- Run with `PYTHONPATH=$PWD/src .venv/bin/python -m snakeoil translate MODEL.pyoil -o OUT.sysml`, from the worktree root. Without `PYTHONPATH` the main tree's code may be used.
- OMG pilot: `PYTHONPATH=$PWD/src .venv/bin/python -m snakeoil.refcheck check --together A.sysml B.sysml` (podman image `snakeoil-dev`).
- Fast tests: `PYTHONPATH=$PWD/src .venv/bin/python -m pytest -q` (seconds). The suites marked large start the pilot and take minutes: run them at the end.

## The example
A data file with three sensors (name, unit, limit). `sensors.pyoil` builds a part and a requirement (value at most the limit) for each. The overlay writes `sensors.pure.pyoil`; the core translates it. A fourth sensor in the data file must need no change to the model.

## First task: the finished rule (risk R-16)
Measured: a class made at run time gives back name, bases, docstring and annotations. `inspect.getsource` of a rule gives only `s.value <= rows[0]["limit"]`, not `s.value <= 80.0`. Compare at least two ways before building the rest, and write down where each fails:
- **Call the rule with a recording object:** `s.value` returns an object that notes every operation, so the result is the finished expression. Known weak spots: `and`, `or`, `not`, `if` and chained comparisons (`0 <= x <= 5`) ask for a truth value and cannot be recorded; the vocabulary classes may get in the way.
- **Take the syntax tree of the rule and put in the captured values** (closure, defaults, globals). Known weak spots: several lambdas on one line, functions without source, and which names are values and which belong to the model.
A rule that cannot be read back must be refused with file, line and reason; never written wrongly.

## Known spots in the code
- `src/snakeoil/constants.py`, `SUFFIX`; `model_set.py`, `file_of`: a file `engine.pure.pyoil` is accepted today, but its package becomes `'engine.pure'` and an import of `engine` does not find it.
- `src/snakeoil/module_names.py`: names through a module, rewritten before the readers. Reuse it, do not rebuild it.
- The core must stay free of running code: put the overlay into its own package, with its own command.

## Rules that are easy to miss
- Work only in the worktree. Run only models written by you or maldun for this round.
- Protected paths and the code standard: `CLAUDE.md`. All checks of its table must pass (complexity 8, constants in constants modules).
- Say "maldun" in documents. Commit by path; no push.
- Never fill in a signature, a date beside it, or a verdict of maldun. Never edit a Status line of an approved item.
- Give maldun commands as one single line starting with `!`.

## At the end
1. `prototype-report.md` (carry-over decisions and signature empty) and `validation.md` (verdicts empty) in this folder; rows in `../../status.md` as `working`.
2. Tell maldun plainly what works, what does not and what was not tried.
3. Then the validation: **one step at a time, slowly, in plain words, showing the files in the chat**; not a script that prints everything. Order: data file and model, plain model, SysML and the pilot's verdict, a fourth sensor, the wrong cases. Wait for maldun after each step and enter their verdict.
