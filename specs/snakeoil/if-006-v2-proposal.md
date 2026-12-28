# Proposal: IF-006 v2 (demand forms of G-BEHAVIOR.DEMAND)

Status: In review

To apply to `contracts/IF-006-requirement-model.md` (title `v2`) once decided. Written 2026-12-23. All additions have defaults, so code and tests that use v1 keep working (not yet run).

## Rows to add or change

| Type | Fields |
|---|---|
| RequirementDef | v1 fields unchanged; add: conditions: list[Condition] (default empty); values: list[RequirementValue] (default empty); base: str or None (default None; name of the requirement it is a version of) |
| Condition | expr: Expr; always: bool; line: int (one for each `assert`) |
| RequirementValue | name: str; value: Const; line: int |
| Cond | condition: Expr; then: Expr; otherwise: Expr (`b if a else c`) |
| ValueRef | name: str (`self.<name>`) |

`Cond` and `ValueRef` are new members of `Expr`.

## Rules added
- A constraint with one `return` uses `constraint` and `always`, as in v1; `conditions` is empty.
- A constraint with `assert` statements uses `conditions`, in source order; `constraint` is None and `always` False.
- An `assert` under `if` is one Condition whose expression is an Implies.
- Local names do not appear: their expressions stand in their place.
- A version (`base` set) holds only the values given anew, no constraint and no conditions; `subject` and `parameter` are those of the base. The writer writes neither for a version.
- A requirement function is a RequirementDef like any other.
