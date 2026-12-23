# IF-006 – requirement model, v2

**Owner (provider):** N-2 Reader   **Consumers:** N-3 Writer   **Decided by:** N-0   **Mock complexity:** 2   **Suite:** tests/acceptance/contract/test_if_006_requirement_model.py   **Frozen:** – (not frozen yet)

The requirements of a model as the reader hands them to the writer. Python names in `snakeoil.model`.

| Type | Fields |
|---|---|
| RequirementModel | requirements: list[RequirementDef] |
| RequirementDef | id: str; name: str; prose: str or None; subject: str (a part of the model); parameter: str (name of the constraint parameter); constraint: Expr or None; always: bool; line: int; v2, with defaults: conditions: list[Condition] (default empty); values: list[RequirementValue] (default empty); base: str or None (default None; name of the requirement it is a version of) |
| Const | value: int, float, str or bool |
| Path | names: list[str] (members after the parameter, e.g. ["sensor", "limit"]) |
| Compare | op: "<", "<=", "==", "!=", ">=" or ">"; left: Expr; right: Expr |
| BoolOp | op: "and" or "or"; operands: list[Expr] (two or more) |
| Not | operand: Expr |
| BinOp | op: "+", "-", "*" or "/"; left: Expr; right: Expr |
| Neg | operand: Expr |
| Implies | antecedent: Expr; consequent: Expr |
| Condition | expr: Expr; always: bool; line: int (one for each `assert`) |
| RequirementValue | name: str; value: Const; line: int |
| Cond | condition: Expr; then: Expr; otherwise: Expr (`b if a else c`) |
| ValueRef | name: str (`self.<name>`) |

`always(p)` as the outermost expression is not a node: the reader sets `always` of the requirement to True and gives p as the constraint.
Provider functions: `read_requirements(source, file, structure, diagnostics) -> RequirementModel` in `snakeoil.reader`; consumer: `write_structure(model, diagnostics, requirements=None)` in `snakeoil.writer`.
Errors: problems go to the Diagnostics (IF-004); a requirement with errors is left out of the model.

`Cond` and `ValueRef` (v2) are members of `Expr`.

## Rules of v2 (A-70)
- A constraint with one `return` uses `constraint` and `always`, as in v1; `conditions` is empty.
- A constraint with `assert` statements uses `conditions`, in source order; `constraint` is None and `always` False.
- An `assert` under `if` is one Condition whose expression is an Implies.
- Local names do not appear: their expressions stand in their place.
- A version (`base` set) holds only the values given anew, no constraint and no conditions; `subject` and `parameter` are those of the base. The writer writes neither for a version.
- A requirement function is a RequirementDef like any other.
