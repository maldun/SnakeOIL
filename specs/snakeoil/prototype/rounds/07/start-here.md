# Try the prototype (round 07)

All commands run from the worktree `.claude/worktrees/prototype-demand`. In Claude Code, put `! ` in front.

All seven outcomes at once (or name some, for example `... check.sh 4 6`):
`bash specs/snakeoil/prototype/rounds/07/try/check.sh`
The script shows the results and what to look for; the verdicts are yours. The single steps:

1. Translate (change the name: `forms`, `clock`, `mistakes`, `edges`):
   `PYTHONPATH=src ../../../.venv/bin/python -m snakeoil translate specs/snakeoil/prototype/rounds/07/try/clock.pyoil -o /tmp/clock.sysml && cat /tmp/clock.sysml`
2. Check with the pilot:
   `PYTHONPATH=src ../../../.venv/bin/python -m snakeoil.refcheck check /tmp/clock.sysml`
3. Misspelt name, without the translator:
   `cp specs/snakeoil/prototype/rounds/07/try/typo.pyoil /tmp/typo_model.py && MYPYPATH=src ../../../.venv/bin/mypy --strict /tmp/typo_model.py`
4. Existing examples:
   `PYTHONPATH=src ../../../.venv/bin/python -m snakeoil translate examples/overlay_sensors/sensors.pyoil`

Then write your own model, and record what you see in `validation.md`.
