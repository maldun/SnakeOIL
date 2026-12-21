# IF-006 – requirement model, v1

**Owner (provider):** N-2 Reader   **Consumers:** N-3 Writer   **Decided by:** N-0   **Mock complexity:** 2   **Suite:** tests/acceptance/contract/test_if_006_requirement_model.py   **Frozen:** – (not frozen yet)

The requirements of a model as the reader hands them to the writer. Python names in `snakeoil.model`.

| Type | Fields |
|---|---|
| RequirementModel | requirements: list[RequirementDef] |
| RequirementDef | id: str; name: str; prose: str or None; subject: str (a part of the model); parameter: str (name of the constraint parameter); constraint: Expr or None; always: bool; line: int |
| Const | value: int, float, str or bool |
| Path | names: list[str] (members after the parameter, e.g. ["sensor", "limit"]) |
| Compare | op: "<", "<=", "==", "!=", ">=" or ">"; left: Expr; right: Expr |
| BoolOp | op: "and" or "or"; operands: list[Expr] (two or more) |
| Not | operand: Expr |
| BinOp | op: "+", "-", "*" or "/"; left: Expr; right: Expr |
| Neg | operand: Expr |
| Implies | antecedent: Expr; consequent: Expr |

`always(p)` as the outermost expression is not a node: the reader sets `always` of the requirement to True and gives p as the constraint.
Provider functions: `read_requirements(source, file, structure, diagnostics) -> RequirementModel` in `snakeoil.reader`; consumer: `write_structure(model, diagnostics, requirements=None)` in `snakeoil.writer`.
Errors: problems go to the Diagnostics (IF-004); a requirement with errors is left out of the model.
