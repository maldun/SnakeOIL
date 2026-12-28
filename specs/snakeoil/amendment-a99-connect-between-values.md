# Amendment A-99: connect between values (proposed)

Status: proposed. Raised in Plan of G-CONNECT.LINK (2026-12-28). Nothing here is in force until maldun approves it.

## Why
REQ-SYN-083 (variant 6, OC-3 of G-CONNECT.LINK) accepts `speed_link = connect(motor.speed, gearbox.input_speed)`. Two approved requirements speak of ports only:
- REQ-SRD-020 makes an end of `connect` that is not a port an error.
- REQ-LIB-016 says `connect` takes two port references.

The approved REQ-SYN-016 ("an interface between two ports") stays as it is: a `connect` of two ports is still an interface. REQ-LIB-019 (`Param[D, T]`) keeps its text; that `Param[D, T]` is the type T for a type checker is the new REQ-LIB-046.

## Change of REQ-SRD-020
- Old: "If an end of connect is not a port of a nested part or of a single part member that is declared in the same part class before the connect assignment, then the StructureReader shall report an error naming the end and its line."
- New: "If an end of connect is neither a port nor a value of a nested part or of a single part member that is declared in the same part class before the connect assignment, then the StructureReader shall report an error naming the end and its line."
- Rationale added: "A value as an end is A-99 (G-CONNECT.LINK); a connect of a value and a port is REQ-DGN-067."

## Change of REQ-LIB-016
- Old: "The LanguageLib shall provide the function connect(first, second) that takes two port references."
- New: "The LanguageLib shall provide the function connect(first, second) that takes two ports or two values."

## Effect on checks
Searched 2026-12-28 in all protected tests of the line of work (`tests/acceptance`, `tests/unit`) for `connect(`, `flow(` and `Param[`:
- TC-SRD-019, TC-SRD-020 (`test_read_structure_slice4.py`) stay valid: `Person.nothing` names nothing, so it is still an error.
- TC-LIB-016, TC-LIB-019 and TC-LIB-020 (`test_vocabulary_slice5.py`) stay valid: they pass ports, and `Param[Out, Light]` as an annotation passes strict mypy when `Param` is a type alias (tried 2026-12-28 with `examples/lamp_actions.pyoil`).
- The action flows of A-29 (`test_read_structure_a29.py`, `test_write_structure_a29.py`) stay valid: `flow` in an action class is unchanged.
- The message "connect of 'x' needs two ports" (`reader/structure.py`) changes for two values only; no protected test expects it for values.

No protected file changes.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28
