# Notes: importing a part or another object from a different `.pyoil` file

Idea note, 2026-12-21, written by the agent after a question of maldun. Not decided; no
requirements interview yet. maldun: "we make this another time".

## What happens today (tried with the real translator)
`engine.pyoil` holds `class Engine(Part)`; `car.pyoil` has `from engine import Engine` (or
`import engine` and `engine.Engine`) and a member of that type:
- `warning: the import of 'engine' is not part of the model and is ignored`
- then `error: undefined type 'Engine'` (or `unsupported type expression for 'motor'`), exit 1.

The reader understands only `snakeoil` and the library modules (`from snakeoil.lib.isq import
TorqueValue`, REQ-SYN-030 to 032). The translator takes one file and writes one package named
after the file. No requirement, goal or note mentions imports between model files.

## What it would take (questions, not answers)
- **SysML side:** several packages and `import Engine::Engine;` (the pilot resolves it when the
  files are checked together).
- **Resolution:** find `engine.pyoil` next to the importing file; search paths, relative
  imports, cycles, a name that exists twice.
- **Output:** one `.sysml` per `.pyoil` with import lines, or one combined file; the `-o` option
  and exit codes (REQ-TRN) would change.
- **Reference check:** the pilot has to read the files together (`refcheck check` takes files
  one by one today), and the comparison with the OMG originals (`model_graph.py`) too.
- **Other objects** than parts (aliases, constants, requirements, state machines): the same rule
  for all, or part by part.
- **The language:** what `from engine import *` and re-exports mean; visibility
  (REQ-SYN-033) across files.
- **Safety:** the translator reads more files than the one it is given: a hostile model could
  name a path (THR-001, THR-003 in `threat-model.md` would need a new entry).

## How I would go about it
Phase 1: a short exploration with the OMG examples (how do the ports and the training models
split into files?). Phase 2: a goal (it touches reader, writer, command and reference check),
requirements, a new interface or an extension of IF-002 and IF-003. Not an amendment of a
frozen requirement: it is new behaviour.
