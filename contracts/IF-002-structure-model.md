# IF-002 – structure model, v3

**Owner (provider):** N-2 Reader   **Consumers:** N-3 Writer   **Decided by:** N-0   **Mock complexity:** 2   **Suite:** tests/acceptance/contract/test_if_002_structure_model.py   **Frozen:** – (not frozen yet, owner decision 2026-11-16)

The data the reader hands to the writer. Python names in `snakeoil.model`.

| Type | Fields |
|---|---|
| StructureModel | module: str; unit_types: list[UnitType]; parts: list[PartDef]; attribute_types: list[AttributeType]; port_defs: list[PortDefinition] (both default to empty lists, v2); action_defs: list[ActionDef]; action_usages: list[ActionUsage] (both default to empty lists, v3) |
| UnitType | name: str; base: str (int, float, bool or str); line: int |
| PartDef | name: str; line: int; members: list[AttributeDef, PartUsage, PortDecl, SignaturePort, PortUsage, NestedPart, Interface or Perform (Perform: v3)] |
| AttributeDef | name: str; type: str; default: int, float, str, bool or None; line: int |
| PartUsage | name: str; type: str; line: int |
| PortDecl | name: str; direction: "in" or "out"; type: str; line: int |
| SignaturePort | name: str; inputs: list[tuple[str, str]] (name, type); output: str or None; line: int |
| AttributeType (v2) | name: str; line: int (an attribute definition, `class X(Attribute)`) |
| PortDefinition (v2) | name: str; features: list[PortDecl]; line: int (a port definition, `class X(PortDef)`) |
| PortUsage (v2) | name: str; type: str (a port definition of the model); conjugated: bool; line: int |
| NestedPart (v2) | name: str; line: int; members: list (as PartDef; a class nested in a part class, name as written) |
| Interface (v2) | name: str; ends: tuple of two (nested part name, port name); line: int; perform: tuple (action usage name, flow name as written) or None (v3, default None) |
| ActionDef (v3) | name: str; line: int; members: list[ActionParam, NestedAction or ActionFlow] (a module-level class derived from Action) |
| NestedAction (v3) | name: str; line: int; members: list (as ActionDef; a class nested in an action class, name as written) |
| ActionParam (v3) | name: str; direction: "in" or "out"; type: str or None (None for a bare In or Out); line: int |
| ActionFlow (v3) | name: str; ends: tuple of two (nested action name, parameter name); line: int (a succession flow, `x = flow(A.p, B.q)`) |
| ActionUsage (v3) | name: str; type: str (an action definition of the model); line: int (`x = X()` at module level) |
| Perform (v3) | usage: str (action usage name); action: str (nested action name as written); bindings: list[PerformBinding]; line: int (`perform(u.A, p=port.f)` in a part) |
| PerformBinding (v3) | name: str (parameter of the action); direction: "in" or "out" (the direction of the parameter); port: str (port of the same part); feature: str (feature of that port) |

Rules: lists keep the source order; every element has a line; type names are scalar names (int, float, bool, str), unit type names, attribute definition names or part names of the model; a port usage names a port definition. Version 3 adds the action types and the fields above, with the same rules (source order, a line on every element); a flow end and an interface perform name members as written in the source; the type of a parameter is an attribute definition or unit type of the model. Versions 2 and 3 only add: version 1 and 2 models stay valid.
Provider functions: `read_source(source, file, diagnostics) -> StructureModel` and `read_model(path, diagnostics) -> StructureModel` in `snakeoil.reader`.
Errors: problems go to the Diagnostics (IF-004); a model with errors is still returned, as far as it could be read.
