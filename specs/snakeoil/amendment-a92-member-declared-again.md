# Amendment A-92: a member declared again (approved)

Sign with: M-x requirement-sign

Status: approved. Raised by FB-04, goal G-REDEFINE (`goals/G-REDEFINE/goal.md`). Kind: new requirements, and a changed written form of every plain value.

## Why

```python
class Lamp(Part):
    power: attribute[int] = 60

class BrightLamp(Lamp):
    power: attribute[int] = 100
```

Python replaces the value. The SysML text holds a second `power`, and the pilot warns about it. Writing `:>>` alone is refused ("Cannot override a binding feature value"), because `= 60` says "is 60, always". With `default = 60` in `Lamp` the pilot accepts it.

## Rule

"Inherited" is what `support/inheritance.py` finds (A-87): the member Python takes.

| Case | Result |
|---|---|
| A plain value (number, truth value, text), wherever an attribute is written | `default =`, also if nothing replaces it |
| A formula or a bound end (`= motor.speed`) | `=`, as today |
| An attribute, part or port declares an inherited name again, and fits | `:>> name` |
| The same, and the name comes from two general types of which neither derives from the other | `:>> A::name, B::name`, A and B the direct general types |
| The new member is of another kind (attribute, part, port, relation, ...) | error |
| Its type is neither the old type nor derived from it | error |
| The inherited member has a formula or a bound end | error |
| A relation has the name of an inherited relation | both are kept, warning |

"Fits", by kind:

- **Attribute:** the same type, or `int` for `float`. A unit type fits the type it derives from. Attribute definitions do not derive from one another yet (FB-02).
- **Part:** the same part class or a class derived from it.
- **Port with a port definition:** the same definition, conjugated or not (the first example of FB-04).
- **Port declared in place** (`Port[...]` or a method): never fits, because each gets a port definition of its own. **Agent's reading of the rule, please check.**

## New requirements (priority Must, fixed)

**REQ-STR-048 – A member declared again** (top, parent FR-2)
- Text: "The SnakeOILSystem shall write an attribute, part or port that replaces an inherited member as a redefinition of that member."
- Rationale: Python replaces the member. Example: `attribute :>> power : Integer default = 100;` in `part def BrightLamp :> Lamp`.
- Verified by: TC-STR-048

**REQ-STR-049 – Declared again over two general types** (top, parent FR-2)
- Text: "If the replaced name is inherited from two general types of which neither derives from the other, then the SnakeOILSystem shall write the member as a redefinition of both."
- Rationale: One member stands for both. Example: `attribute :>> A::m, B::m : Real default = 3.0;`.
- Verified by: TC-STR-049

**REQ-STR-050 – A plain value is a default** (top, parent FR-2)
- Text: "The SnakeOILSystem shall write the plain value of an attribute as a default value."
- Rationale: A subclass, also one in a later file, may state another value. Example: `attribute power : Integer default = 60;`. Formulas and bound ends keep `=` (REQ-SWR-069, REQ-SWR-071).
- Verified by: TC-STR-050

**REQ-DGN-052 – A replacement of another kind** (top, parent FR-13)
- Text: "If a member declares an inherited name with another kind of member, then the SnakeOILSystem shall report an error naming the class, the member and the general type."
- Rationale: Example: `x: attribute[float]` in the general class, `x: P` (a port) below.
- Verified by: TC-DGN-052

**REQ-DGN-053 – A type that does not fit** (top, parent FR-13)
- Text: "If the type of a member that replaces an inherited one is neither the inherited type nor derived from it, then the SnakeOILSystem shall report an error naming the member and both types."
- Rationale: The pilot accepts `engine: Banana` over `engine: Engine` without a warning.
- Verified by: TC-DGN-053

**REQ-DGN-054 – Replacing a formula** (top, parent FR-13)
- Text: "If a member replaces an inherited attribute that has a formula or a bound end, then the SnakeOILSystem shall report an error naming the member and the general type."
- Rationale: `=` holds always, and the pilot refuses to redefine it.
- Verified by: TC-DGN-054

**REQ-DGN-055 – A relation with an inherited name** (top, parent HR-008)
- Text: "If a relation has the name of an inherited relation, then the SnakeOILSystem shall report a warning that both relations hold."
- Rationale: Python drops the old one; the pilot refuses to redefine a constraint. Both are written, as today.
- Verified by: TC-DGN-055

**REQ-SRD-138 – What is replaced** (N-2.1)
- Text: "If a part class declares a member that replaces an inherited one, then the StructureReader shall record the general types from which it is replaced."
- Verified by: TC-SRD-138
- IF-002 v14: `replaces`, a list of names, empty by default, on attributes, parts and ports.

**REQ-SWR-072 – Write a redefinition** (N-3.1)
- Text: "The StructureWriter shall write a member with one replaced type as `:>> name`, and with several as `:>> A::name, B::name`."
- Verified by: TC-SWR-091

## Changed requirements

**REQ-SWR-006 – Attribute usages**
- Text, new: "The StructureWriter shall write each attribute as a SysML attribute usage with its type and its plain value as a default value."
- Example and TC-SWR-006: `attribute width : Integer default = 20;`, and the same for the other three lines.

REQ-SYN-066, REQ-SWR-069 and REQ-SWR-071 (formulas, bound ends) do not change.

## Scenarios

**TC-STR-048** (REQ-STR-048)
- Given: a general part with an attribute, a part and a conjugable port; a derived part declaring each again (a smaller value, a derived part class, the port conjugated)
- When: it is translated and checked with the pilot
- Then: exit code 0, no message; the three members of the derived part begin `attribute :>> `, `part :>> `, `port :>> `; the pilot accepts it without a warning

**TC-STR-049** (REQ-STR-049)
- Given: classes `A` and `B`, each with `m: attribute[float]`, and `class L(A, B)` declaring `m` again
- When: it is translated and checked with the pilot
- Then: exit code 0; `part def L` holds `attribute :>> A::m, B::m : Real default = 3.0;`; no warning from the translator or the pilot

**TC-STR-050** (REQ-STR-050)
- Given: in one file a class with a number and a bound end; in a second file a subclass declaring the number again
- When: each file is translated and both results are checked together with the pilot
- Then: the number is written `default =`, the bound end `=`; the pilot accepts both without a warning

**TC-DGN-052** (REQ-DGN-052)
- Given: an attribute declared again as a port
- When: translated
- Then: exit code 1, no output, one error at the line of the new member naming the class, the member and the general class

**TC-DGN-053** (REQ-DGN-053)
- Given: one model each: a part with an unrelated class; a `float` attribute declared `str`; a port with another definition; a `float` declared `int` (which fits)
- When: each is translated
- Then: the first three end with exit code 1, no output, one error naming the member and both types; the fourth ends with exit code 0 and no message

**TC-DGN-054** (REQ-DGN-054)
- Given: a general part with an attribute bound to a part's value, and one with a formula; each declared again
- When: each is translated
- Then: exit code 1, no output, one error at the line naming the member and the general class

**TC-DGN-055** (REQ-DGN-055)
- Given: a named relation in the general part and a relation of the same name in the derived one
- When: translated
- Then: exit code 0; both relations are in the text; exactly one warning at the line of the second, naming it

TC-SRD-138 and TC-SWR-091 are unit-level checks of the reader's record and the writer's two forms.

## Test requirement (new, protected)

**TR-RDF-001 – Both sides of a replacement are seen**
- Applies to: TC-STR-048, TC-STR-049, TC-STR-050
- Requirement: REQ-STR-048, REQ-STR-049, REQ-STR-050
- Text: "The check shall require that the pilot reports no warning."
- Rationale: The pilot accepts today's text too, with a warning; a check on acceptance alone passes without the change.

The isolation and counting rules of TR-CON-009 and TR-CON-010 apply to these checks as well.

## Effect

Tried on 2026-12-27 in a throwaway copy with only `default =` written (no `:>>` yet):

- **Tests:** 2068 pass, **10 fail**, all without the pilot: `test_tc_ifc_003`, `test_tc_trn_001`, `test_tc_rqt_002`, `test_tc_wrt_004`, `test_tc_swr_006`, `test_tc_swr_011`, `test_tc_int_007` (two cases), `test_tc_int_013`, and the unit test `test_f6_default_in_attribute_member_is_kept`. The pilot tests under `tests/acceptance/reference` were **not run**; some assert `= value` too.
- **Golden files:** 3 lines in `thermostat.sysml` and `thermostat_structure.sysml`.
- **Comparison with the OMG examples:** the comparison tools do not look at whether a value is a default.
- **Meaning:** every plain value in every translated model now says "unless stated otherwise".
- **Code:** `model.py`, `support/inheritance.py`, `reader/structure.py`, `writer/structure.py`.

## Limits

- A nested part or an interface declared again is written as today.
- A wider multiplicity is not checked; the pilot warns about it.
- A change between `part` and `ref part` is written as declared.
- A subclass that gives only the annotation, without a value, is written as a redefinition without a value.

## Tasks (after signing)

| Task | What | Green when | Depends on |
|---|---|---|---|
| T-88 | plain values written `default =`; golden files and expected texts | TC-SWR-006, the 10 tests above, all stages | A-92 |
| T-89 | IF-002 v14, the reader records what is replaced, the writer writes `:>>` | TC-STR-048, -049, -050, TC-SRD-138, TC-SWR-091 | T-88 |
| T-90 | the errors and the warning; README, CHANGELOG | TC-DGN-052 to -055, all stages | T-89 |

G-IMPORT.PAIR also concerns redefined members (REQ-IMP-018, 019): T-89 is not built at the same time.

## Install

Nothing is installed yet. After signing, a session of Plan stages the documents, the red tests and the install script in `staging/a92/`; maldun runs the script.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-27

## Record after the signature (F-6, 2026-12-29)
IF-002 v14 above (`replaces` on attributes, parts and ports) also changed two protected checks of the IF-002 fields, which this amendment does not name:
- `tests/acceptance/contract/test_if_002_slice4.py`
- `tests/acceptance/contract/test_if_002_slice7.py`

maldun installed them in `146e4fb` ("test: IF-002 v14, the field checks know replaces (A-92)"), together with T-89, using the script in `staging/redefine-t89/`. That folder was only in the main checkout until 2026-12-29 and is now on this branch too. The change follows from IF-002 v14 and weakens no check (first run of `verification-report-g-redefine.md`, F-6).
