# Notes: the structure of a SnakeOIL package

2026-12-29. Wished for by maldun in the project SnakeOILSalesmanSkill; the wording is the agent's. These are
notes, not requirements. maldun: the package structure should be part of the language.

## Wish
- **A folder is a package.** `__init__.pyoil` defines it and imports the other model files of the folder.
  The package is named after the folder. This also settles which file is the main one.
- **`__meta__.pyoil` holds the metadata** of the package: dictionaries and lists of literals, data only,
  no model. The double underscores mark it as a special file of the language, with a function of its own.
- **One file is enough for a very small package.** Then that file holds the model and the members of
  `__meta__` (the same dictionaries) as well.
- **A package says where its source lies:** a link to a local folder or a repository (git, Subversion,
  Mercurial). Git is assumed for now. Whoever reuses a part pulls its code from there, as a submodule
  when the part itself still changes, otherwise as a subtree.

## What the metadata holds (the list is open and will change)
- what each part provides, its interfaces, the requirements it fulfils and the evidence for them;
- maturity and other metrics;
- which code files implement a part;
- the licence (pulling a GPL part into a product under another licence may be a problem);
- the records of the development workflow: decisions, open points, the states of requirements and
  parts, and the gate with its hash chain (each closing or reopening, the agreement to the tests of the
  must-haves and the integration gate, each with a 16-digit key over its content and the key before it).

## Why
- In the development workflow, Emacs shows the state of the gate for the whole project (open red, ready
  yellow, closed green) and closes it with the name and date of the person. It reads all of this from one
  known file.
- A reused part has to describe itself without the workflow that built it.

## Related
- `cross-file-imports-notes.md`: today the translator takes one file and writes one package named after
  the file. Imports between `.pyoil` files are ignored, and their types are undefined. `__init__.pyoil`
  needs those imports.
- `metadata-notes.md`: SysML metadata on elements. The metadata of a package could become SysML metadata
  on the package, or stay data in `__meta__.pyoil`; not decided.

## Open
- How `__init__.pyoil` imports the others: `from .engine import Engine`, `import engine`, or all files of
  the folder implicitly.
- Whether a package may contain sub-packages (folders with their own `__init__.pyoil`). The parts that go
  through a process of their own would fit there.
- What the translator writes: one SysML package per folder, or one per file within a root package.
- How the one-file form marks its metadata, so that tools find it without running the model.
