# Notes: a strict core compiler and an overlay for Python features

Decided in direction by maldun on 2026-12-22 (chat, during the try-out of G-IMPORT.PAIR). No goal, no requirements yet.

## What maldun said
- The core compiler strictly compiles `.pyoil` to SysML.
- A smart overlay (like a preprocessor or preparser) works with Python language features and gives proper `.pyoil` files, which the compiler turns into SysML cleanly.
- Reason: the reverse goal (SysML back to `.pyoil`) cannot be reached if the core allows imports of Python modules, because nothing in the SysML text says how to resolve them.

## What follows (agent's reading, to be confirmed)
- Core rule: everything the core accepts has a place in the SysML result. The overlay may accept more, but its output is plain `.pyoil`.
- `import os` in a core model: today ignored with a warning, so it is lost in the result. A strict core would refuse it. The approved check TC-SYN-002 expects exit code 0 for such a model and would need an amendment.
- Names through a module (FR-23, `so.Part`, `e.Engine`): the SysML result is the same as with single names, so the reverse way gives single names back. The prototype already does this as a step of its own before the reader (`module_names.py`); it could be the first piece of the overlay.
- High-level spec DR-6 (a preparser is an escape hatch, unused) would change.

## Open questions
1. RESOLVED 2026-12-22 by maldun: names through a module (FR-23) belong to the overlay. Open: FR-23 is in the scope of G-IMPORT.PAIR; it moves when the overlay has a goal.
2. RESOLVED 2026-12-22 by maldun: both. Modules written in SnakeOIL are described, modules written in Python need promises.
3. RESOLVED 2026-12-22 by maldun: it runs Python code, with rules, so that a model can for example build classes from JSON files. Its output is a stricter file for the compiler, suggested name `.pure.pyoil`.

Next: `tls-addendum-overlay.md` (draft requirements and rules) and `goals/G-OVERLAY/goal.md`.

## Connections built by code (maldun, 2026-12-25)

maldun wants `connect_all(edges)` in the overlay: parts in a list, connections as pairs, one `connect` (later `bind`, `>>`) per pair. maldun's proposal: an object stores what a connection was called with, and the overlay writes it as text in the right namespace.

Tried 2026-12-25 (source of `goal/connect.value`): refused today, because `connect` returns an `Interface` that keeps nothing, and a built definition may hold only annotated scalar values.

Needed: `Interface` keeps its two ends; an end keeps its owner and name (`p1.c1`); the overlay finds the owner among the members of the enclosing class and stops if it is none; names for the connections are generated or come from a dictionary.

## Libraries in the overlay, e.g. networkx (maldun, 2026-12-25)

maldun asked whether the overlay can import `networkx`, load edges and build the connections from the graph.

Tried 2026-12-25 (source of `goal/connect.value`, `networkx` 3.4, pure Python):
- Possible today: a copy in `lib/` next to the model, and `sys.path.insert(0, str(Path(__file__).parent / "lib"))` in the model. A part per graph node was built.
- A plain `import` of an installed package or of a package next to the model fails: the box starts Python with `-S -P`.
- Drawbacks: a copy in the project; every library file gets its own `overlay-input` line (559 in a file of 568 non-empty lines); no version is named.
- Not yet possible: the connections (G-OVERLAY.BUILD OC-4). Not tried: compiled libraries such as `numpy`.

A possible convenience, not decided: the project names allowed libraries with pinned versions, they are mounted read-only into the box, and the plain model records one line per library. It would belong to G-OVERLAY.RULES, which governs the box.
