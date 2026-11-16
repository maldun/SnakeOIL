# IF-002 – structure model, v1

**Owner (provider):** N-2 Reader   **Consumers:** N-3 Writer   **Decided by:** N-0   **Mock complexity:** 2   **Suite:** tests/acceptance/contract/test_if_002_structure_model.py   **Frozen:** – (not frozen yet, owner decision 2026-11-16)

The data the reader hands to the writer. Python names in `snakeoil.model`.

| Type | Fields |
|---|---|
| StructureModel | module: str; unit_types: list[UnitType]; parts: list[PartDef] |
| UnitType | name: str; base: str (int, float, bool or str); line: int |
| PartDef | name: str; line: int; members: list[AttributeDef, PartUsage, PortDecl or SignaturePort] |
| AttributeDef | name: str; type: str; default: int, float, str, bool or None; line: int |
| PartUsage | name: str; type: str; line: int |
| PortDecl | name: str; direction: "in" or "out"; type: str; line: int |
| SignaturePort | name: str; inputs: list[tuple[str, str]] (name, type); output: str or None; line: int |

Rules: lists keep the source order; every element has a line; type names are scalar names (int, float, bool, str), unit type names or part names of the model.
Provider functions: `read_source(source, file, diagnostics) -> StructureModel` and `read_model(path, diagnostics) -> StructureModel` in `snakeoil.reader`.
Errors: problems go to the Diagnostics (IF-004); a model with errors is still returned, as far as it could be read.
