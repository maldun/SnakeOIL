# Notes: a document from a SnakeOIL package

2026-12-29. Wished for by maldun in the project SnakeOILSalesmanSkill; the wording is the agent's. These are
notes, not requirements. maldun: the model part of the documentation belongs to SnakeOIL, the workflow
part stays with the skills.

## Wish
- **A package can be turned into a document** for a person to read, here first for review: Markdown on
  disk, the same package always gives the same text (no date in it), so a review sees only what changed.
- **The model part, for SnakeOIL:** each requirement with its ID, name, docstring, condition as written,
  and its place (`file:line`); the parts as a tree with their docstrings (first paragraph), marks
  (`@unsafe`, none, `@verify`), ports with their types and directions, and the connections; port
  definitions with their ports.
- **The workflow part, for the skills:** the gate and its chain of signatures, must-haves and the parts on
  their way, evidence, back translations, open points, gaps, the states of requirements and parts, and
  what changed since the last closing. It is read from `__meta__.pyoil` (see `package-structure-notes.md`).

## How the skills do it now
- `tools/doc.py FOLDER` in SnakeOILSalesmanSkill writes `review.md` in the folder of the package; when the
  gate is ready to close, the page that the person reads before signing is this document.
- It reads the model with its own walk over the syntax tree (classes, docstrings, `@requirement`); the
  architecture comes from its check of the architecture. That is the part SnakeOIL could provide, as a
  function that returns the elements in order, so that no tool walks the model on its own.
- Emacs shows the Markdown read-only as Org (headings fold, a place is a link into the model). It was written
  anew; requirement-mode, which does the same for its specifications, is GPL-3.0.

## Open
- Whether SnakeOIL writes Markdown itself or only gives the elements in order, for others to write.
- Diagrams in the document (the drawing of `snakeoil-mode` writes SVG).
- State machines and actions: they are not in the document yet.
