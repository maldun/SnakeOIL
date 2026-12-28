# Top-Level Specification, addendum: names through a module

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-22
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`: new top-level item FR-23, part of the goal G-IMPORT. On approval it moves into `top-level-spec.md`; until then this file is the draft. Drafted by the agent at maldun's request of 2026-12-22.

Merged into `top-level-spec.md` on 2026-12-22 (item, open questions). This file stays as the record and for section 4 (notes for Plan), which is not part of the top-level spec.

Approved by: maldun

## 1. Context
A Python programmer may import a module as a whole, often under a short name, and write its contents through that name: `import snakeoil as so`, then `so.Part`. Today only `from snakeoil import Part` works; `so.Part` and `snakeoil.Part` are rejected as base classes. A few class marks are known through the literal name `snakeoil`, and the library under `snakeoil.lib` has its own `as` form.

## 2. Top-level requirements
- FR-23: The system shall let a model import a module as a whole, under its own name or a name the model chooses, and use everything it may import from that module through that name, with the same meaning as when the single name is imported.
  - Outcome: Given one model written with names imported singly, and the same model written with the language's own building blocks and another model file's definitions reached through a module name (`so.Part`, `e.Engine`), when both are translated, then the results are identical; and given a name the module does not have or does not publish, then the user is told the module, the name, the file and the line, and no result is written.

## 3. Open questions
| Question | Impact | Default until decided |
|---|---|---|
| Which subgoal of G-IMPORT builds FR-23? | Medium | Proposed: G-IMPORT.PAIR. This changes the default of OQ-7 (only named imports in PAIR) |
| Renaming a single name (`from m import Engine as E`): also wanted? | Low | Not part of FR-23; stays with OQ-7 |
| Is a plain `import m`, with no `as`, included? | Low | Yes, as in Python |

## 4. Notes for Phase 2 (technology, not part of the outcomes)
- The module name has to work wherever the single name works: base classes, type expressions, marks (decorators) and calls such as `connect`.
- The part for the language's own module needs no model file imports and could be built on its own.
