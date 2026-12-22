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
