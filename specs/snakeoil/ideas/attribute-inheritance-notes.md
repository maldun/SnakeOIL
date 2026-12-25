# Notes: inheritance between attribute definitions

Status: wanted by maldun (2026-12-25), **not planned yet**: no goal, no requirement, no amendment. It should work in the final version of SnakeOIL.

## What maldun wants
Basic inheritance between attribute definitions. Found in `concept/development_workflow.pyoil` of the repository SnakeOILSalesmanSkill:

```python
class Code(Attribute):
    """A meta class for code"""


class SnakeOILCode(Code):
    """Code written in SnakeOIL."""
```

Expected SysML v2 (`:>` as for parts, `class Y(X)` is `part def Y :> X`):

```
attribute def Code { ... }
attribute def SnakeOILCode :> Code { ... }
```

`SnakeOILCode` then counts as a known type everywhere, for example in `Port[Out, SnakeOILCode]`.

## Today (tried 2026-12-25 with the source of `goal/connect`, `b45229d`)
| Tried | Result |
|---|---|
| `class SnakeOILCode(Code)` | "unsupported base class 'Code' of 'SnakeOILCode'"; each use of it is then a second error, "undefined type" |
| The same in Python and `mypy --strict` | accepted |
| Pilot 2026-09.1, `attribute def S :> Code`, also with members in both | accepted |
| Pilot, a port that carries `S` connected to one that expects `Code` | accepted |

Where: `classify_other` in `src/snakeoil/reader/structure.py` accepts only `Attribute` itself as a base; `AttributeType` in `src/snakeoil/model.py` has no field for a base, so the interface IF-002 and the writer are affected too.

## Until then
Derive every class directly from `Attribute`. The model translates, but the relation to `Code` is lost.

## Open questions (from the agent, not decided)
1. The same between port definitions (`class B(A)` with `A(PortDef)`) and between unit types (`class D(C)` with `C(float)`)? Both are refused today; the pilot accepts `port def Q :> P`.
2. Several bases (`class X(A, B)`)?
3. May a derived class redefine an inherited member, with `redefines` as for parts?
