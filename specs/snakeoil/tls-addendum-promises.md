# Top-Level Specification, addendum: code in models and its promise

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-22
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`: new top-level items FR-21 and FR-22. On approval they move into `top-level-spec.md`; until then this file is the draft. Drafted by the agent from the discussion of 2026-12-22.

Approved by: Mal'Dun Finsterschreck, 2026-12-28

## 1. Context
A model says what a step changes. Most steps fit a small part of the language that can be checked. Some need ordinary program code (saving a file, for example), which cannot be checked. Without a rule, one such piece could change anything, and no check of the model would mean anything any more. Sketch: `ideas/pomodoro-sketch.pyoil`.

Decided by maldun (2026-12-22):
- Program code in a model is allowed ("practicality beats purity"), but enclosed and marked.
- Uncheckable code without a promise is an error, not a warning.
- Descriptions can be taken from another model package that was already verified.

## 2. Top-level requirements
- FR-21: The system shall accept code it cannot check only where it is marked as such and states its promise: what it may change and what holds afterwards.
  - Outcome: Given a model with a marked piece of code that lacks either half of the promise, when translated, then the user is told which half is missing, with file and line, and no result is written; given the full promise, then the model is accepted and the promise is listed as not proven.
- FR-22: The system shall let a model rely on the promise of an imported definition without looking inside it, and shall show for each promise whether it was checked here, checked earlier in its own module, or only stated.
  - Outcome: Given a module whose countdown was verified and whose save step is only promised, when another model uses both, then its rules are checked against the two promises, the report shows the countdown as checked earlier and the save step as only stated, and after any change to the module the countdown no longer counts as checked until it is verified again.

## 3. Open questions
| Question | Impact | Default until decided |
|---|---|---|
| Which goal builds FR-21 (the marked code itself)? G-IMPORT.PROMISE needs it | High | Proposed: G-BEHAVIOR, subgoal UNSAFE |
| Who may call a module verified, and what record proves it? | High | Plan of G-IMPORT.PROMISE; the record names the exact content of the module |
| Does a module that uses a module with a stated-only promise pass that on to its own importers? | Medium | Yes, the report shows it through the whole chain |
| Is a promise public although the definition's inside is hidden (FR-15)? | Medium | Yes: whoever may name a definition sees its promise |
