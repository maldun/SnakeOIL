# IF-002 – structure model, v6

**Owner (provider):** N-2 Reader   **Consumers:** N-3 Writer   **Decided by:** N-0   **Mock complexity:** 2   **Suite:** tests/acceptance/contract/test_if_002_structure_model.py   **Frozen:** – (not frozen yet, owner decision 2026-11-16)

The data the reader hands to the writer. Python names in `snakeoil.model`.

| Type | Fields |
|---|---|
| StructureModel | module: str; unit_types: list[UnitType]; parts: list[PartDef]; attribute_types: list[AttributeType]; port_defs: list[PortDefinition] (both default to empty lists, v2); action_defs: list[ActionDef]; action_usages: list[ActionUsage] (both default to empty lists, v3); state_machines: list[StateMachineDef] (default empty list, v4); doc: list[str] (default empty, v6; the lines of the module docstring); imports: list[ImportDecl]; aliases: list[AliasDecl]; comments: list[CommentDecl] (all three default empty, v6) |
| UnitType | name: str; base: str (int, float, bool or str); line: int |
| PartDef | name: str; line: int; members: list[AttributeDef, PartUsage, PortDecl, SignaturePort, PortUsage, NestedPart, Interface or Perform (Perform: v3)]; abstract: bool (default False, v5); general_types: list[str] (default empty, v5; part class names in source order); doc: list[str] (default empty, v6; the lines of the class docstring); visibility: "private", "public" or None (default None, v6) |
| AttributeDef | name: str; type: str; default: int, float, str, bool or None; line: int |
| PartUsage | name: str; type: str; line: int; reference: bool (default False, v5); lower: int and upper: int or None (v5; the multiplicity, default 1 and 1 meaning none written; `Many[P]` is 0 and None, written `[*]`); subsets: str or None (v5; the member name as written in the source); redefines: str or None (v5; the member name as written in the source) |
| PortDecl | name: str; direction: "in" or "out"; type: str; line: int |
| SignaturePort | name: str; inputs: list[tuple[str, str]] (name, type); output: str or None; line: int |
| AttributeType (v2) | name: str; line: int; members: list[AttributeDef] (default empty, v5; the attribute usages of the attribute definition; a `default` is kept as in a part) (an attribute definition, `class X(Attribute)`); doc: list[str] (default empty, v6; the lines of the class docstring); visibility: "private", "public" or None (default None, v6) |
| PortDefinition (v2) | name: str; features: list[PortDecl]; line: int (a port definition, `class X(PortDef)`); doc: list[str] (default empty, v6; the lines of the class docstring); visibility: "private", "public" or None (default None, v6) |
| ImportDecl (v6) | package: str (the SysML library package, `ISQ`); name: str (`TorqueValue`); line: int; public: bool (default False) (from `from snakeoil.lib.isq import TorqueValue`, public by `public_import`) |
| AliasDecl (v6) | name: str; target: str (a definition name as written, or the qualified library name `ISQ::TorqueValue`); line: int; doc: list[str] (default empty); comments: list[list[str]] (default empty; the lines of each comment about the alias) |
| CommentDecl (v6) | text: list[str] (the lines); line: int; name: str or None (default None; the variable of `Comment1 = comment(...)`); about: str or None (default None; a definition name) (a comment about an alias is in the alias, not here) |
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
| StateMachineDef (v4) | name: str; subject: str (a part class of the model); states: list[StateDef]; transitions: list[TransitionDef]; line: int (a module-level class derived from StateMachine) |
| StateDef (v4) | name: str; initial: bool; actions: list[StateAction]; line: int (a class nested in the machine, derived from State) |
| StateAction (v4) | name: str; kind: "entry" or "exit"; body: str; line: int (a method of a state under `@on_entry` or `@on_exit`; line of the `def`; body: the body statements as `ast.unparse` gives them (formatting normalized), joined with `; `, a docstring left out) |
| TransitionDef (v4) | name: str; source: str; target: str (state names as written); guard: Expr or None; trigger: Expr or None; line: int (a method of the machine under `@transition(Source, Target)`; line of the `def`; guard from its single return, trigger from the lambda; both are expressions of IF-006 whose paths start after the first parameter, the subject) |

Rules: lists keep the source order; every element has a line; type names are scalar names (int, float, bool, str), unit type names, attribute definition names or part names of the model; a port usage names a port definition. Version 3 adds the action types and the fields above, with the same rules (source order, a line on every element); a flow end and an interface perform name members as written in the source; the type of a parameter is an attribute definition or unit type of the model. Version 4 adds the state machine types: states and transitions keep source order; a transition names its source and target states as written, in the machine. Version 5 adds the structure forms: a general type names a part class of the model; `subsets` names a part member of the same class, `redefines` a part member of a general type (the reader checks both, REQ-SRD-068, REQ-SRD-070); `lower <= upper`; the type of an AttributeDef may be an attribute definition of the model (REQ-SRD-060); the writer camel-cases the member names. Version 6 adds the package forms: imports, aliases, comments and documentation; imports, aliases and comments keep the source order; an alias target names a definition of the model or a library member; a comment `about` names a definition of the model; a module alias (`import snakeoil.lib.isq as isq`) adds no ImportDecl; the type of an AttributeDef may be a qualified library name. Versions 2 to 6 only add: version 1 to 5 models stay valid.
Provider functions: `read_source(source, file, diagnostics) -> StructureModel` and `read_model(path, diagnostics) -> StructureModel` in `snakeoil.reader`.
Errors: problems go to the Diagnostics (IF-004); a model with errors is still returned, as far as it could be read.
