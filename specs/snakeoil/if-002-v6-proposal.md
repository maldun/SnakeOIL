# Proposal: IF-002 v6 (package forms of slice 8)

For maldun: apply to the protected `contracts/IF-002-structure-model.md` (title `v6`) with `staging/slice8/patch-if-002-v6.sh`, when the acceptance tests of slice 8 are installed. Written 2026-11-29. All additions have defaults, so v5 tests keep passing (stage rule of REQ-RDR-015).

Rows to change or add in the table:

| Type | Fields |
|---|---|
| StructureModel | add: doc: list[str] (default empty, v6; the lines of the module docstring); imports: list[ImportDecl]; aliases: list[AliasDecl]; comments: list[CommentDecl] (all three default empty, v6) |
| PartDef, AttributeType, PortDefinition | add: doc: list[str] (default empty, v6; the lines of the class docstring); visibility: "private", "public" or None (default None, v6) |
| ImportDecl (v6) | package: str (the SysML library package, `ISQ`); name: str (`TorqueValue`); line: int; public: bool (default False) (from `from snakeoil.lib.isq import TorqueValue`, public by `public_import`) |
| AliasDecl (v6) | name: str; target: str (a definition name as written, or the qualified library name `ISQ::TorqueValue`); line: int; doc: list[str] (default empty); comments: list[list[str]] (default empty; the lines of each comment about the alias) |
| CommentDecl (v6) | text: list[str] (the lines); line: int; name: str or None (default None; the variable of `Comment1 = comment(...)`); about: str or None (default None; a definition name) (a comment about an alias is in the alias, not here) |
| AttributeDef | unchanged; `type` may be a qualified library name (`ISQ::TorqueValue`) |

Rules added: imports, aliases and comments keep the source order; every element has a line; an alias target names a definition of the model or a library member; a comment `about` names a definition of the model; a name that is a module alias (`import snakeoil.lib.isq as isq`) adds no ImportDecl. Writer: documentation, standard import, imports, definitions as before, aliases, comments (REQ-SWR-053); names are camel-cased by the writer as before, a qualified library name is written as it is.
