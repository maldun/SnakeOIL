# IF-002 – structure model, v2

**Owner (provider):** N-2 Reader   **Consumers:** N-3 Writer   **Decided by:** N-0   **Mock complexity:** 2   **Suite:** tests/acceptance/contract/test_if_002_structure_model.py   **Frozen:** – (not frozen yet, owner decision 2026-11-16)

The data the reader hands to the writer. Python names in `snakeoil.model`.

| Type | Fields |
|---|---|
| StructureModel | module: str; unit_types: list[UnitType]; parts: list[PartDef]; attribute_types: list[AttributeType]; port_defs: list[PortDefinition] (both default to empty lists, v2) |
| UnitType | name: str; base: str (int, float, bool or str); line: int |
| PartDef | name: str; line: int; members: list[AttributeDef, PartUsage, PortDecl, SignaturePort, PortUsage, NestedPart or Interface] |
| AttributeDef | name: str; type: str; default: int, float, str, bool or None; line: int |
| PartUsage | name: str; type: str; line: int |
| PortDecl | name: str; direction: "in" or "out"; type: str; line: int |
| SignaturePort | name: str; inputs: list[tuple[str, str]] (name, type); output: str or None; line: int |
| AttributeType (v2) | name: str; line: int (an attribute definition, `class X(Attribute)`) |
| PortDefinition (v2) | name: str; features: list[PortDecl]; line: int (a port definition, `class X(PortDef)`) |
| PortUsage (v2) | name: str; type: str (a port definition of the model); conjugated: bool; line: int |
| NestedPart (v2) | name: str; line: int; members: list (as PartDef; a class nested in a part class, name as written) |
| Interface (v2) | name: str; ends: tuple of two (nested part name, port name); line: int |

Rules: lists keep the source order; every element has a line; type names are scalar names (int, float, bool, str), unit type names, attribute definition names or part names of the model; a port usage names a port definition. Version 2 only adds: version 1 models stay valid.
Provider functions: `read_source(source, file, diagnostics) -> StructureModel` and `read_model(path, diagnostics) -> StructureModel` in `snakeoil.reader`.
Errors: problems go to the Diagnostics (IF-004); a model with errors is still returned, as far as it could be read.
