# Amendment A-88: related values, variant 3 of G-CONNECT.VALUE (proposed)

Sign with: M-x requirement-sign

Status: approved. Plan of variant 3 (OC-3, OC-4, OC-8). Kind: tighten (new requirements). Decided by maldun in chat before this text: the name `assert_constraint` (2026-12-25), a formula at a declaration (2026-12-25), and on 2026-12-27: the name of a constraint is optional, the longer form is a method with `self`, the formula at a declaration is `Expression(lambda g: ...)`; the string and symbol forms are an idea only.

## What a model can say
```python
class Geared(Part):
    motor: Motor
    gearbox: Gearbox
    ratio: attribute[float]
    chassis: attribute[float]
    total: attribute[float] = Expression(lambda g: g.chassis + g.motor.speed)

    geared = assert_constraint(lambda g: g.gearbox.input_speed == g.ratio * g.motor.speed)
    assert_constraint(lambda g: g.ratio > 0.0)

    @assert_constraint
    def limited(self) -> bool:
        if self.ratio > 1.0:
            assert self.motor.speed < 10.0
        return True
```

```sysml
attribute total : Real = chassis + motor.speed;
assert constraint geared { gearbox.input_speed == ratio * motor.speed }
assert constraint { ratio > 0.0 }
assert constraint limited { (ratio > 1.0) implies (motor.speed < 10.0) }
```

The pinned pilot accepts this text, also a constraint in a part that specializes `Geared` (tried 2026-12-27).

## New requirements (priority Must, fixed)

**Language**
- **REQ-SYN-076 – Asserted relation** (parent HR-005). "The SnakeOILSystem shall accept in a part class `assert_constraint(lambda g: formula)`, alone or assigned to a name, as a relation that holds for every such part."
- **REQ-SYN-077 – Longer form** (HR-005). "The SnakeOILSystem shall accept in a part class a method with the parameter `self` under `@assert_constraint` as a relation with the name of the method, written with the statements that a constraint function of a requirement allows."
- **REQ-SYN-078 – Formula at a declaration** (HR-005). "The SnakeOILSystem shall accept `Expression(lambda g: formula)` as the value of an attribute of a part class as the value that the attribute always equals."
- **REQ-LIB-043 – Names of the language** (HR-005, FR-1). "The LanguageLibrary shall provide `assert_constraint` and `Expression` such that the example of this amendment runs in Python and gets no report from ruff, mypy --strict, pyright and ty."

**Reading** (StructureReader)
- **REQ-SRD-135 – Read a relation** (REQ-SYN-076, 077). "The StructureReader shall read an asserted relation as a member of the part with its optional name, its formula and its line, in the order of the source."
- **REQ-SRD-136 – Read a formula** (REQ-SYN-078). "The StructureReader shall read the value `Expression(...)` of an attribute as the formula of that attribute."
- **REQ-SRD-137 – Members in a formula** (REQ-SYN-076 to 078). "The StructureReader shall resolve each path in a formula from the part itself through the members that a part has or inherits, the member being the one that Python finds (A-87)."

**Writing** (StructureWriter)
- **REQ-SWR-070 – Write a relation** (REQ-SYN-076). "The StructureWriter shall write an asserted relation as `assert constraint name { formula }`, without the name if it has none."
- **REQ-SWR-071 – Write a formula** (REQ-SYN-078). "The StructureWriter shall write the formula of an attribute as its value: `attribute name : Type = formula;`."

**Faults** (error: the run stops and writes nothing)
- **REQ-DGN-046 – Wrong member** (HR-008). "If a path in a formula names a member that the part neither has nor inherits, or does not end at an attribute, then the SnakeOILSystem shall report an error naming the member."
- **REQ-DGN-047 – Types that do not fit** (HR-008). "If a formula compares a text with a number, or gives a value whose type does not fit the attribute it is declared for, then the SnakeOILSystem shall report an error naming both."
- **REQ-DGN-048 – A value from itself** (HR-008). "If the formula of an attribute names that attribute, then the SnakeOILSystem shall report an error naming the attribute."
- **REQ-DGN-049 – Wrong place or shape** (NFR-3). "If `assert_constraint` or `Expression` stands at another place or with other arguments than the language defines, then the SnakeOILSystem shall report an error at that line."
- **REQ-DGN-050 – The overlay does not lose it** (NFR-3). "If building code that the overlay runs calls `assert_constraint` or `Expression`, then the overlay shall stop with an error at that line."

**Public examples**
- **REQ-STR-047 – Statements of the OMG examples** (HR-012, FR-10). "The SnakeOILSystem shall translate the two statements of `vehicle1` and `vehicle2` of `Derivation Constraints`, written in the language, to statements that mean the same."

## Scenarios (`test-spec.md`)
| ID | Given → When | Then | Verifies |
|---|---|---|---|
| TC-CON-031 | the example above → translated, run in Python, checked by the four tools | the four statements as shown, in source order; no report | SYN-076 to 078, LIB-043, SRD-135, 136, SWR-070, 071 |
| TC-CON-032 | a relation and a formula over members of a general class and of an inherited part → translated | exit code 0, both written | SRD-137 |
| TC-CON-033 | one model each: unknown member; path ending at a part; path through a port → translated | one error at the line, naming the member; no output | DGN-046 |
| TC-CON-034 | one model each: text `==` number; a text formula for a `float` → translated | one error naming both; no output | DGN-047 |
| TC-CON-035 | `total` whose formula names `total` → translated | one error naming `total` | DGN-048 |
| TC-CON-036 | one model each: at module level; in a requirement; two arguments; no lambda; `Expression` as an argument of `bind` → translated | one error at the line | DGN-049 |
| TC-CON-037 | a building model that calls each of the two → run with the overlay | error at the line, no file | DGN-050 |
| TC-CON-038 | `vehicle1` and `vehicle2` in the language → translated, checked with the pilot | equal to the golden file; 0 errors, 0 warnings | STR-047 |

## Test requirements (protected)
- **TR-CON-012 – Expected text written by hand.** The expected statements are written from the requirement texts and the SysML of the examples, never taken from the output of the translator.
- **TR-CON-013 – One fault for each model.** Each faulty model holds exactly one fault; the check requires exactly one error and no output file.
- **TR-CON-014 – The tools are run.** TC-CON-031 runs Python and the four tools on the model file, with the pins of the lock.

## Design (for the plan)
- **Model:** IF-002 v12 with a new member `AssertConstraint(name, formula, line)` and `AttributeDef.formula`. The formulas are the expression types of IF-006.
- **Reader:** the statements of the longer form are read by `BodyReader` (`reader/demand.py`, node N-2.2). The structure reader (N-2.1) does not import its sibling: N-2 wires it in, as it does the state reader.
- **Writer:** the rendering of expressions of the requirement writer, with paths from the part and no parameter name.
- **Tasks:** T-76 language names; T-77 lambda relation, reader to writer; T-78 formula at a declaration with the type check; T-79 longer form; T-80 faults and overlay; T-81 example, OMG statements, documents.

## Please check
1. **The longer form** takes all statements of a constraint function (`assert`, `if` around it, local names, `return True`); several `assert`s become one relation joined with `and`. HR-005 says "one formula per `assert_constraint`", which I read as one relation.
2. **Types:** only number, text and truth value are told apart. Units and unrelated value types in arithmetic are not checked.
3. **`Expression`** is only the value of an attribute. It is not an end of `bind` or `connect` and not an argument of `assert_constraint`.
4. **The overlay** stops at both names; it does not build them (that would belong to G-OVERLAY).

## Effect
- No model of today uses the two names; the SysML text of existing models does not change.
- Statement and OC-2 of the goal gain "a formula at the declaration"; VAL-005 stays postponed.
- **Not done yet:** the checks of the requirement pipeline (`req_lint`, `trace_check`), the mirrors and the binding map follow with the staging. Nothing is installed.

## Install
After signing: the documents, the red tests and the install script are staged in `staging/a88/`; maldun runs the script.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-27
