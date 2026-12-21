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

## Spike results (2026-12-21, throwaway; files in the job's tmp dir, not committed)
Phase 1 spike, nothing in `src` or `specs` besides this note changed.

**Translator (reproduced).** `from engine import Engine` and `import engine; engine.Engine`
both: warning "not part of the model, ignored", then error, exit 1. The package name is the
file name as written (`my-engine.pyoil` gives `package 'my-engine'`), so the target of an
import line is already known from the file name alone.

**Reference check today.** `python -m snakeoil.refcheck check engine.sysml car.sysml` runs one
JVM per file; `car.sysml` (hand-written, `private import engine::Engine;`) is REJECTED
("Couldn't resolve reference to Membership 'engine::Engine'"), although `engine.sysml` is
ACCEPTED. So any translated multi-file model would fail the check as it is built.

**What the pilot does (run with `tools/Check.java` in the `snakeoil-dev` container).**
| Case | Result |
|---|---|
| `engine.sysml`, then `car.sysml`, in one JVM (one `SysMLInteractive` session) | both ACCEPTED: the session keeps earlier files |
| `car.sysml` first, then `engine.sysml` | `car.sysml` REJECTED: order matters, imported files first |
| import of a member that does not exist (`engine::Missing`) | REJECTED, so a wrong import is caught |
| both packages in one file, importer first | ACCEPTED: order does not matter inside one file |
| two packages that import each other, in one file | ACCEPTED: SysML allows the cycle |

**Consequences for the design (not decided).**
1. The reference check needs a new mode: one JVM, files in dependency order (a topological
   sort of the imports). `Check.java` already loops over several files in one session, so
   the Java side may need no change; `runner.py` (one file per run, one copy in `/input`)
   and `cli.py` do.
2. Cycles cannot be checked file by file in one session (whichever file comes first fails).
   Either forbid cycles between files, or check the files concatenated into one text. Pick
   by whether a cycle between files is something we want to allow in `.pyoil`.
3. The `import` line itself is easy: `private import <package>::<Name>;` with the package
   from the file name. The open part is finding the file (next to the importer, search
   paths) and deciding what the translator writes: one `.sysml` per file is the natural
   fit, since every file is already one package.
4. Not tried yet: `import engine::*` for `from engine import *`; aliases (`as`);
   re-export (`public import`); names with a hyphen in the module path (not a valid Python
   module name, so `from my-engine import ...` cannot be written; a rule is needed).

**Suggested next step.** Decide questions 2 and 4 with maldun, then Phase 1 proper (a short
interview, a candidate goal, TLS entry) before any requirement is written.
