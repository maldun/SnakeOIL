# Current-state deployment: SnakeOIL (slice 1)

Not a release: no tag. Refreshed after every green task merge; this record is for commit `goal/mvp.core` at the date below.

- **State:** slice 1 reference check on branch `goal/mvp.core` (T-01 to T-06 done; amendments A-01 and A-02 applied, see implementation-log.md)
- **Date:** 2026-11-16

## Try it
```bash
./dev venv                      # once: Python 3.12 virtual environment in .venv
./dev image                     # once: build the development image (JDK 21, Python 3.12)
PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck fetch                  # download the OMG examples into third_party/ (untracked)
PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck check specs/snakeoil/prototype/rounds/02/thermostat.sysml   # accepted or rejected by the OMG pilot
PYTHONPATH=src .venv/bin/python -m snakeoil.refcheck corpus list.txt        # one verdict per file in the list
```
The first `check` downloads the pinned pilot kernel (126 MB, about two minutes) into `third_party/pilot/`. Exit codes: 0 accepted, 1 rejected, 2 the pilot failed to run.

## What it covers and what not (see prototype/status.md)
- Covered: REQ-ENV-001 to 008 (container recipe, pins, `./dev` commands, venv recipe, dry run, missing engine); REQ-CHK-001 to 011 (check, fetch, corpus).
- Not working yet: the translator itself (slices 2 to 4).
- Real runs on 2026-11-16: Flashlight example accepted; the thermostat and Snake expected SysML accepted; a file with an undefined type rejected with line and column.
