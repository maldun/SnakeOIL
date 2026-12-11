# Changelog

Versions follow Semantic Versioning.

## [0.1.0] - not released yet

First compiler: models written in the Python dialect (`.pyio`) translate into SysML v2 text.

### Added
- `python -m snakeoil translate`: reads a model without executing it and writes SysML v2 text; problems are reported with file, line, column and name.
- Structure: parts, attributes, ports, unit types, attribute and port definitions, typed and conjugated ports, nested parts, interfaces.
- Requirements with prose (documentation, with a warning that it is not verified) and a constraint subset.
- Actions: definitions, usages, parameters, succession flows, performs.
- State machines with entry and exit actions and guarded transitions.
- Specialization, abstract definitions, multiplicity, references, subsetting, redefinition.
- Library imports, public imports, aliases, comments, documentation from docstrings, visibility.
- Requirement derivation: derivation definitions, part usages, `satisfy`, derivation connections.
- Reference check with the pinned OMG pilot implementation (release 2026-09.1) in podman or docker, fetch of the OMG examples, corpus run, `./dev` script.

### Known limits
- Not covered: actions with bodies, `do`, accept triggers, composite and parallel states, formal checks.
- Not yet an error (A-26 closed the rest): `@private @private` repeats lose nothing silently; the action check of TC-SRD-115 still exempts the action in its protected code.
- Where the dialect differs from the OMG forms: `docs/deviations.md`.
