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

## Requirements
| ID | Requirement |
|---|---|
| REQ-EMC-001 | When a file ending in `.pyoil` is opened after the mode is loaded, the mode shall use `snakeoil-mode` for it. |
| REQ-EMC-002 | When the mode is loaded, it shall switch every open buffer of a `.pyoil` file to `snakeoil-mode`. |
| REQ-EMC-003 | The mode shall derive highlighting, indentation and editing from `python-mode`, adding none of its own. |
| REQ-EMC-004 | When `snakeoil-check` is called, the mode shall offer to save the unsaved model buffers, then run `ruff check` and `mypy --strict` on the current file. |
| REQ-EMC-005 | The mode shall run both checkers even if the first reports findings, and the check shall fail if either fails. |
| REQ-EMC-006 | The mode shall show the output in the buffer `*snakeoil-check*`, from which Emacs can jump to each finding. |
| REQ-EMC-007 | The mode shall use a checker from the repository's `.venv/bin` if it is there, else the one on the path. |
| REQ-EMC-008 | If the buffer has no file, then `snakeoil-check` shall stop with an error message. |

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
