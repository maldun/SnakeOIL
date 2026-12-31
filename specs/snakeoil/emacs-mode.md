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
| `C-c C-a`, `C-c C-k` | accept or reject a suggestion (`C-c C-a` only while one is pending; otherwise it is left to a derived mode) |
| `C-c C-l` | show all of a long suggestion in a window of its own, where it scrolls; the same two keys answer it there, `q` closes the window |
| `C-c C-d` | draw the part at point with its inner parts, ports and connections (`snakeoil-draw`) |
| `C-c C-d` with a region | draw only the inner parts marked by the region ; with CUA mode hold Shift on both keys (`C-S-c C-S-d`), else a slow `C-c` copies the region and `C-d` deletes a character |

In the picture: click two ports to connect them; click a line to see its statement marked in the model (delete it there to remove the connection); click a box's name to open it; `C-` wheel, `+`, `-`, `0` zoom; wheel, `S-` wheel and arrows scroll; `u` up, `c` connect by name, `g` draw again, `q` close.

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
| REQ-EMC-017 | When `snakeoil-draw` is called in a model buffer, the mode shall show the innermost part at point that has inner parts, nested or not, else the first part with inner parts, as a picture: each inner part a box, its ports on the edges of the box with their names, and each connection a line with right angles between its two ports. |
| REQ-EMC-018 | The picture shall be made from the text of the buffer each time it is drawn, saved or not; it shall not be kept on its own. |
| REQ-EMC-019 | Where Node is installed, the mode shall lay out the picture with ELK (`elkjs`, a pinned copy in `tools/emacs/elk/`); where it is not, `snakeoil-draw` shall stop with a message that names Node. |
| REQ-EMC-020 | If the reader reports problems with the model, then the picture shall list them below it. |
| REQ-EMC-021 | When the person clicks one port and then another, the mode shall propose `NAME = connect(A.p, B.q)` and add that line to the class of the drawn part only after the person agrees; it shall save nothing. |
| REQ-EMC-022 | If two clicked ports cannot be connected, then the mode shall say why and change nothing: the same part, two inputs or two outputs, different types, a port definition without its conjugate, or a connection that is already there. |
| REQ-EMC-023 | When the person clicks a connection, the mode shall show the model buffer with the whole statement of the connection as the active region, without asking anything. |
| REQ-EMC-024 | A derived mode shall be able to refuse a new connection with a reason (`snakeoil-draw-connect-functions`) and to give a part's box a color (`snakeoil-draw-part-color-function`). |
| REQ-EMC-025 | Each connection shall end in an arrowhead at the port that receives: for `Port[Out, T]` to `Port[In, T]` at the input; for a port definition at the end its `Out` ports point to, at both ends if it has `Out` and `In` ports. |
| REQ-EMC-026 | When `snakeoil-draw` is called with an active region, the mode shall draw only the inner parts whose lines lie in the region, with their ports and the connections between them, inside the innermost part that holds the region; redrawing shall keep that choice. |
| REQ-EMC-027 | When the person clicks the name of a box whose part has inner parts, the mode shall draw that part; `u` shall draw the part around the drawn one. |
| REQ-EMC-028 | The mode shall not remove a connection itself: the person removes it by deleting the statement marked after REQ-EMC-023 (changed 2026-12-29: a question before jumping and removing slowed the work). |
| REQ-EMC-029 | The person shall be able to zoom the picture about the point under the mouse (`C-` with the wheel, `+`, `-`, `0`) between a smallest and a largest size, its clickable areas following, and to scroll it with the wheel, `S-` with the wheel and the arrow keys; drawing again shall keep the size. |
| REQ-EMC-030 | If a suggested text has more lines than `snakeoil-suggest-lines`, then the mode shall show only its beginning below the item and the whole text in a window of its own, where the person can scroll through it and accept or reject it. |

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
