# Changelog

Versions follow Semantic Versioning.

## [0.2.1] - 2026-12-29

The tag v0.2.0 was set and pushed on 2026-12-29 on commit `e9dc9a5`, before the status records of G-REDEFINE were written; v0.2.1 is the release with them. The code is the same: nothing in `src/`, `tests/` or `tools/` changed apart from the version.

### Changed (records only)
- The requirements of G-REDEFINE (REQ-STR-048 to 050, REQ-DGN-052 to 055, REQ-SRD-070, REQ-SRD-138, REQ-SWR-006, REQ-SWR-043, REQ-SWR-072) and FB-04 are Verified (maldun, 2026-12-29).
- The Explore and the Plan documents of G-BEHAVIOR.EFFECT (one step changes the data of a model) reached `main` early, at `fed4c52`: specifications only, its requirements are drafts, no code. The goal itself merges later, after its Verify.

## [0.2.0] - 2026-12-29

Requirements written in plain Python, values and ports connected in a part class, models split into two files, and a member declared again written as a redefinition (G-REDEFINE, FB-04). Known issues of the last one: KI-01 to KI-04 in `specs/snakeoil/known-issues.md`; the major one, KI-01, is wrong output for two classes of the same name from two files below a class that renamed a member of one.

### Added: requirements in plain Python (G-BEHAVIOR.DEMAND)
- Guide: writing requirements (`docs/requirements.md`).
- Short form: a function marked `@requirement` with one parameter; its docstring is the prose.
- Long form: a class with `constraint(self, c)`, values of its own (`longest = 60.0`, reached as `self.longest`) and versions: a subclass is a stricter version, written `:>` with the redefined value. `always(...)` and `implies(a, b)` in a demand.
- Several demands and cases: each `assert` of a constraint that ends with `return True` becomes a `require constraint` of its own, together with its case.
- Mistakes in a demand are errors with file, line and column (for example `the constraint demands nothing`); a version without its own id, with another subject or with a constraint of its own is refused.
- A function at the top level without a mark is left out with a warning; `@unsafe` marks unchecked helper code on purpose and still warns.
- Limits for large models: `limits(max_parts=N)` and `limits(recursion=N)` in the file, `--max-parts` and `--recursion-limit` on the command line.

### Added: a member declared again (G-REDEFINE)
- A member declared again (A-92, FB-04): an attribute, a part or a port that replaces an inherited one is written as a redefinition (`attribute :>> power : Integer default = 100;`), and every plain value is written `default =`. Before, the text held two members of one name.
- What cannot replace an inherited member is an error: another kind of member, a type that is neither the old one nor derived from it, any port written `Port[...]` or `@port`, and a new value for a formula or a bound end. A relation with the name of an inherited one gets a warning that both hold. A model that was accepted before may need a new name.
- `redefines(Class.member)` may name a class that inherits the member: `redefines(Sport.engine)`, where `Sport` derives from `Car` and `Car` declares `engine` (A-94).

### Added: values and ports connected (G-CONNECT.VALUE)
- A relation or a formula inside a method or a function is an error, and the overlay follows a renaming of `assert_constraint`, `Expression` or `bind` inside building code.
- Checks of relations and formulas (A-89): a relation and a condition are truth values, arithmetic takes numbers, a value has the kind of its attribute; a relation that is always true is an error, one that can never hold a warning; `always` in a declared value is refused; the docstring of a relation is written as `doc`. A member named like a feature of a constraint (`result`, `that`, ...) is refused in a relation.
- Related values: `assert_constraint` (a lambda or a method with `self`) asserts a relation, `Expression(lambda g: ...)` gives an attribute its value by a formula (A-88). Example `examples/relations.pyoil`.
- Connecting values and ports in a part class: `bind(first, second)` for two values or two ports, a value declared from a value of a part (`x: attribute[float] = motor.speed`), an own port handed on to a part inside, and `connect` to a port of a part defined on its own (`connect(A.p, member.port)`). Wrong ends, missing values, types that do not fit and opposite directions are errors. Example `examples/irrigation.pyoil`.
- `bind` and declared values compare type and port definitions by the file they are in, not by name; a port written `Port[...]` or `@port` fits only the same port of the same class and cannot be an own end; a `subsets` or `redefines` member named as an end is an error; the overlay stops at a `bind` in building code instead of dropping it.
- `connect` checks its two ports: two different ports of one definition that are both or neither conjugated are an error; ports of different definitions give a warning and the interface is written.
- Constraints and guards see the members a part inherits. Everywhere a member is named, the one Python finds is taken, whatever its kind; a class that inherits one name from two unrelated classes gets a warning (A-87).
- With several general classes (a diamond), the value or port that `bind`, `connect` or a declared value names is the one Python finds.

### Added: two files, one model (G-IMPORT.PAIR)
- Guide: splitting a model into files (`docs/imports.md`).
- A requirement with the name or id of an imported definition, or the id of an imported module, is an error. Before, it was translated and the pilot rejected the result.
- An error that is found while an imported file is written also says which files import it; so does the message that an imported file is nested too deeply.
- A dotted module of Python (`import os.path`) is refused with a hint that it needs the overlay, which runs it (A-91).
- `redefines(Class.member)` means the class of that file, not one of the same name in another file: a wrong model is refused and a valid one translates (FB-01).
- A definition of another file has to be imported to be named: as a subject, as the parameter of a requirement, in `Ref[...]` and `Many[...]`. Before, a file that was only reached through an import was enough.
- `from engine import *`, `from engine import Engine as E`, dotted and relative imports of model files are refused with "not supported yet" and what to write instead.

### Prototype: the overlay
- `python -P -m snakeoil.overlay model.pyoil` runs a model that builds parts or requirements by code once, in a box without network and with a read-only file system (Linux, `bwrap`), and writes a plain model beside it to translate (`docs/requirements.md`, `examples/overlay_sensors/`). It is a living prototype: its goals (G-OVERLAY.*) are proposed, not verified.

### Repository
- The ports of ten OMG SysML v2 examples are in `omg-examples/` under their own licence (EPL-2.0); `tools/link_examples.sh` links them to `third_party/omg-ports/`.
- The bill of materials lists the ports; `tools/pilot_backup.sh` keeps the pinned pilot and OMG release as a private container image, pinned by digest in `tools/pins.toml`, and restores them.

## [0.1.0] - 2026-12-21

First compiler: models written in the Python dialect (`.pyio`) translate into SysML v2 text.

Licence: MPL-2.0 (before the first release the repository was under LGPL-3.0-or-later).

### Added
- `python -m snakeoil translate`: reads a model without executing it and writes SysML v2 text; problems are reported with file, line, column and name.
- Structure: parts, attributes, ports, unit types, attribute and port definitions, typed and conjugated ports, nested parts, interfaces.
- Requirements with prose (documentation, with a warning that it is not verified) and a constraint subset.
- Actions: definitions, usages, parameters, succession flows, performs.
- State machines with entry and exit actions and guarded transitions.
- Specialization, abstract definitions, multiplicity, references, subsetting, redefinition.
- Library imports, public imports, aliases, comments, documentation from docstrings, visibility. The class marks are also read as `snakeoil.abstract`, `snakeoil.private`, `snakeoil.public` and `snakeoil.usage`.
- Requirement derivation: derivation definitions, part usages, `satisfy`, derivation connections.
- The SysML text keeps the order of the model file, after the documentation and the imports.
- Names that hide an element used in a body are an error in every body (A-34, A-35): written names, inherited members, `satisfy` and derivation members, `perform` bindings, definitions of the package named like a library type in use (`Real`, `ISQ`), transitions of a state machine and ends of a derivation definition. A name that the pinned pilot reads as a feature of the library (`start`, `done`, `self`, `result`, ...) is an error in the places where it does (A-35, A-36): the start of a `satisfy` path, a `ref`, a `perform`, the action of an interface, the port of a binding, the type of a member and the subject of a requirement; each place has its own list (`tools/probe_library_features.py`). Package definitions named `ScalarValues`, `RequirementDerivation`, `derivation`, `original`, `derive`, like an alias, or `ISQ` beside an alias or import of an ISQ type are errors when the package is used. A member that was accepted before may need a new name.
- `python tools/model_compare.py a.sysml b.sysml`: do two SysML files mean the same? The pilot resolves both and the compared trees keep the place of documentation and comments, the order of parameters, of multiplicity bounds and of the ends of unnamed connections, the targets of a succession without ends and the paragraphs of a text; `[1]` and `[1..1]` are the same. Unnamed elements are told apart by their content with references, parameter order and place (A-36).
- Example `snake_game.pyio`: the whole Snake game with board, growth, the order of one step and its rules as requirements.
- Reference check with the pinned OMG pilot implementation (release 2026-09.1) in podman or docker, fetch of the OMG examples, corpus run, `./dev` script.

- The SysML text is written in UTF-8, to a file and to standard output, whatever the locale. The package name is taken from the file name read as UTF-8.
- The output file is written into, so it keeps its owner, group, mode and links. If writing fails, the old content is put back; a killed process can leave a part of the text.

### Errors instead of silent loss
A construct that the model has no place for is an error at its line, not left out of the output:
- a member of a part or usage context that would hide an element used in its body (SysML would take the member);
- classes without a base class, unknown decorators, class keywords, extra members of requirements, machines and states, methods without their mark;
- type parameters, a base class named twice, assignment targets that are not plain names;
- repeated or wrongly annotated `initial` and `subject`, arguments of `@on_entry` and `@on_exit`, extra arguments of `@requirement`;
- signatures of guards, constraints, actions and `trigger=` lambdas with defaults, extra parameters or other annotations;
- defaults of port method parameters and values of port members;
- integers the pilot cannot read (beyond -2147483647 to 2147483647).

### Known limits
- Not covered: actions with bodies, `do`, accept triggers, composite and parallel states, formal checks.
- Accepted with at most a pilot warning: a requirement id equal to a part definition name, the same method name for an entry and an exit action, a wrongly typed default, a non-boolean constraint, a guard that returns a string.
- Statements in the body of a `@port` method are not read. A repeated mark (`@private @private`) is read once, without a message.
- Where the dialect differs from the OMG forms: `docs/deviations.md`.
