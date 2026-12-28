# Emacs mode for model files (development aid)

Draft, not yet reviewed. Written on 2026-12-15 from the existing code (`ee2c1be`), not before it.
**Code:** `tools/emacs/snakeoil-mode.el`

## Purpose
Help a person carry out manual test M-B (`manual-tests.md`, outcome OC-2 of G-MVP) in Emacs.

It is not part of the SnakeOIL product and not part of the G-MVP scope. Its requirements are
kept in this file only, outside `requirements.md` and the traceability check. OC-2 is about an
ordinary editor, so the mode is an aid for the test and not evidence that OC-2 holds.

## Use
    M-x load-file RET tools/emacs/snakeoil-mode.el

Needs `ruff` and `mypy`, in the repository's `.venv` or on the path.

| Key | Effect |
|---|---|
| `C-c C-v` | check the current model file (`snakeoil-check`) |
| `M-g n`, `M-g p` | go to the next or previous finding |
| `M-n`, `M-p`, `M-l` | next item, previous item, list of all items |
| `C-c C-a`, `C-c C-k` | accept or reject a suggestion |
| `C-c C-d` | draw the part at point with its inner parts, ports and connections (`snakeoil-draw`) |

Snippets (key then `TAB`): `Pre impso Part apart attri attrdef pdef Port Con Act Flow smach State Entry Exit Trans Trig Req reqdef`. The snippet keys are also offered first among the completions, so that a popup such as Corfu shows them. A key that is a word, or the start of one, begins with a capital, so that TAB after an ordinary word does not expand it.
Tests: the command at the top of `tools/emacs/snakeoil-mode-tests.el`.

## Requirements
| ID | Requirement |
|---|---|
| REQ-EMC-001 | When a file ending in `.pyoil` is opened after the mode is loaded, the mode shall use `snakeoil-mode` for it. |
| REQ-EMC-002 | When the mode is loaded, it shall switch every open buffer of a `.pyoil` file to `snakeoil-mode`. |
| REQ-EMC-003 | The mode shall derive highlighting and indentation from `python-mode`, adding none of its own. |
| REQ-EMC-004 | When `snakeoil-check` is called, the mode shall offer to save the unsaved model buffers, then run `ruff check` and `mypy --strict` on the current file. |
| REQ-EMC-005 | The mode shall run both checkers even if the first reports findings, and the check shall fail if either fails. |
| REQ-EMC-006 | The mode shall show the output in the buffer `*snakeoil-check*`, from which Emacs can jump to each finding. |
| REQ-EMC-007 | The mode shall use a checker from the repository's `.venv/bin` if it is there, else the one on the path. |
| REQ-EMC-008 | If the buffer has no file, then `snakeoil-check` shall stop with an error message. |
| REQ-EMC-009 | The mode shall offer to go to the next and previous item of the model and to list all items, each with its kind, ID and maturity. |
| REQ-EMC-010 | Where YASnippet is installed, the mode shall offer snippets for the forms of the language; each snippet with its defaults shall be part of a model that translates. |
| REQ-EMC-011 | When the requirement snippet is expanded, the mode shall propose the ID after the highest one of the same prefix in the file and its folder. |
| REQ-EMC-012 | When an agent suggests a text, the mode shall show it below its item and change the buffer only when the person accepts it; it shall save nothing. |
| REQ-EMC-013 | If the item was changed after the suggestion, then the mode shall refuse to replace it. |
| REQ-EMC-014 | The only optional dependencies shall be claude-code-ide, for the tools of the agent, and YASnippet, for the snippets; without them the rest of the mode shall work. |
| REQ-EMC-015 | A mode derived from `snakeoil-mode` shall inherit its commands, menu and snippets; a change of the major mode shall keep the suggestions that wait for an answer. |
| REQ-EMC-016 | A derived mode or library shall be able to add kinds of items (`snakeoil-item-kinds`) and its own snippets. |
| REQ-EMC-017 | When `snakeoil-draw` is called in a model buffer, the mode shall show the part at point, else the first part with inner parts, as a picture: each inner part a box, its ports on the edges of the box with their names, and each connection a line with right angles between its two ports. |
| REQ-EMC-018 | The picture shall be made from the text of the buffer each time it is drawn, saved or not; it shall not be kept on its own. |
| REQ-EMC-019 | Where Node is installed, the mode shall lay out the picture with ELK (`elkjs`, a pinned copy in `tools/emacs/elk/`); where it is not, `snakeoil-draw` shall stop with a message that names Node. |
| REQ-EMC-020 | If the reader reports problems with the model, then the picture shall list them below it. |
| REQ-EMC-021 | When the person clicks one port and then another, the mode shall propose `NAME = connect(A.p, B.q)` and add that line to the class of the drawn part only after the person agrees; it shall save nothing. |
| REQ-EMC-022 | If two clicked ports cannot be connected, then the mode shall say why and change nothing: the same part, two inputs or two outputs, different types, a port definition without its conjugate, or a connection that is already there. |
| REQ-EMC-023 | When the person clicks a connection, the mode shall show its line in the model buffer. |
| REQ-EMC-024 | A derived mode shall be able to refuse a new connection with a reason (`snakeoil-draw-connect-functions`) and to give a part's box a color (`snakeoil-draw-part-color-function`). |

## Design
- `snakeoil-mode` is defined with `define-derived-mode` from `python-mode`.
- The repository root is found from the location of the mode file. It gives `.venv/bin` and
  `src`, which is passed to mypy as `MYPYPATH`, so a model file may lie outside the repository.
- ruff reads `.pyoil` files as Python (`--extension pyoil:python`) and uses the configuration it
  finds for the model file.
- The check is a compilation (`compile.el`), which provides the jumping.

## What was checked
By the agent on 2026-12-15 with GNU Emacs 31.1. The throwaway scripts are not in the
repository, so there is no automated test.

| Requirement | Checked |
|---|---|
| 001, 003 | a `.pyoil` file opens in `snakeoil-mode` with keyword highlighting |
| 002 | a buffer in Fundamental mode switches when the mode is loaded |
| 004 to 006 | `examples/snake.pyoil` passes; a copy with a misspelled type fails in both checkers; the jump reaches line 22 |
| all | the file byte-compiles without warnings |

Not checked: saving before a check, a failure of only one checker, 007 without a `.venv`, 008.
The owner reported that highlighting works in their Emacs.

## Known limits
- Emacs only, and only after the file is loaded.
- The third-party `python-mode` package defines a `python-mode` of the same name as the
  built-in one. The mode was not tested with a full user configuration by the agent.
