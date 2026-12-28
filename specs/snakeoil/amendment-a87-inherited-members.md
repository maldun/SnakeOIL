# Amendment A-87: inherited members, one rule for all uses (approved)

Sign with: M-x requirement-sign

Status: approved. Raised by FB-05 and FB-06; F-22 of the third Verify is included. Decided by maldun in chat, 2026-12-26: Python's order plus a warning, and before variant 3. Kind: tighten (FB-05), new requirement (FB-06), test requirement corrected (F-22).

## Why
**FB-05.** Two unrelated general classes may use one name for different things:

```python
class K(Part):
    x: attribute[float]

class L(Part):
    x: P            # a port

class A(K, L): ...  # Python: `A.x` is the one of `K`
```

`connect(a.x, b.y)` takes the port of `L` today and ends with exit code 0. The pilot rejects the result. SysML has no order of general types: `A` inherits both `x`, and the pilot warns about the name even if both are attributes.

**FB-06.** A constraint or a guard sees only the members that the class itself declares:

```python
class G(Part):
    mass: attribute[float]

class A(G): ...

@requirement(id="R1")
def light(a: A) -> bool:
    """The part is light."""
    assert a.mass < 1.0     # today: unknown member 'mass' of part 'A'
    return True
```

Python and mypy accept it. The pilot accepts `a.mass < 1.0` for an inherited `mass` without a warning.

## Rule
| Case | Result |
|---|---|
| `bind`, `connect`, a declared value, a constraint or a guard names an inherited member | the member that Python finds, whatever its kind |
| That member is of the wrong kind (`connect` with an attribute) | error, as for any other wrong member |
| A class inherits one name from two classes and neither of them derives from the other | **warning** (new) at the class; the model is translated |
| The same, but the class declares the name itself | no warning |
| Diamond: `K` and `L` derive from `G`, only `L` declares the name of `G` again | no warning; Python finds the one of `L` |
| Diamond: `K` and `L` both declare the name of `G` again | warning: neither replaces the other |
| A class derived from a class with this warning | no second warning |

"Python finds" means the method resolution order, as for the fix of F-19.

## New requirements (`requirements.md`, priority Must, fixed)

**REQ-SYN-075 – Inherited members in constraints and guards** (group Demand statements, parent FR-1)
- Text: "The SnakeOILSystem shall accept in a constraint or a guard a member that a part inherits from a general type."
- Rationale: A common base class with values is ordinary Python. Example: `assert a.mass < 1.0` with `mass` declared in the general class of `A`.
- Verified by: TC-SYN-075

**REQ-DGN-045 – One name from two general types** (group Problems and diagnostics, parent HR-008)
- Text: "If a part class inherits members with the same name from two general types of which neither derives from the other, and does not declare that name itself, then the SnakeOILSystem shall report a warning naming the class, the member and both general types."
- Rationale: Python takes the first one, SysML has no order and keeps both. Example: `class A(K, L)` with `x` in `K` and in `L`.
- Verified by: TC-DGN-045

## Changed requirements

**REQ-SRD-133 – Resolve ends** (N-2.1, fixed)
- Added to the text: "; of several inherited members with that name it is the one Python finds"
- Verified by, new: also TC-CON-030

**REQ-RQR-014 – Unknown member** (N-2.2)
- Text, new: "If an attribute path names a member that the part neither has nor inherits, then the RequirementReader shall report an error naming the member."

The state reader uses the same code for guards and needs no change of its requirements.

## Scenarios (`test-spec.md`)

**TC-SYN-075 – Inherited members in constraints and guards** (new, REQ-SYN-075)
- Given: a class `G` with `mass: attribute[float]` and a class `A(G)`; one model with a constraint `a.mass < 1.0`, one with a guard that returns `a.mass < 1.0`, and one with a constraint on `a.weight`, which no class declares
- When: each is translated
- Then: the first two end with exit code 0 and hold `a.mass < 1.0`; the third ends with exit code 1, writes no output, and reports one error at that line naming `weight`

**TC-DGN-045 – One name from two general types** (new, REQ-DGN-045)
- Given: classes `K` and `L`, each with an attribute `x`; `class A(K, L)`; and the same model with `x` also declared in `A`
- When: each is translated
- Then: both end with exit code 0; the first reports exactly one warning, at the line of `class A`, naming `A`, `x`, `K` and `L`; the second reports no message

**TC-CON-030 – The inherited member Python finds** (new, REQ-SRD-133)
- Given: `K` with an attribute `x`, `L` with a port `x`, and a `connect` of `a.x` with a fitting port; one model with `class A(K, L)`, one with `class A(L, K)`
- When: each is translated
- Then: the first ends with exit code 1, writes no output, and reports an error at the line of the `connect` naming `a.x`; the second ends with exit code 0, holds the interface, and reports only the warning of REQ-DGN-045

## Test requirement (F-22)

**TR-CON-009 – A warning is counted** (protected)
- Applies to, new: TC-CON-024, TC-CON-025, TC-CON-029, TC-CON-030, TC-DGN-045
- Requirement, new: REQ-SRD-134, REQ-DGN-044, REQ-DGN-045
- Text, new: "The check shall require exactly the warnings that its scenario names, exit code 0 and, where the scenario has one, the written statement. For TC-CON-030 this is the second model."
- The old text asks for one warning and a `bind` line, which fits only TC-CON-024.

## Effect
Tried on 2026-12-26 in a throwaway copy, with a simple form of the lookup and without the warning:

- **Tests:** all unit, acceptance and integration tests without the pilot pass (950 and 1031). No approved test changes.
- **Models:** no model in `examples/`, `specs/` or the OMG ports has a class that inherits one name from two unrelated classes, so none gets the warning.
- **Pilot:** accepts the constraint and the guard with an inherited member.
- **Code:** the order of the classes moves from `reader/connections.py` to `support/`, where the readers of requirements and states can use it (node borders); `support/expressions.py`; the warning in `reader/structure.py`.
- **Documents:** `README.md`, `CHANGELOG.md`, `binding-map.md`, the mirrors `specification.sysml`.
- **SysML output:** does not change for models that translate and that the pilot accepts today.

## To watch in the code
A path can go through an inherited part (`a.engine.speed`). The class of `engine` is the one that the file of the general class means, not a class of the same name in the file of the constraint.

## Limits
- **A member declared again** is still written without `:>>`, so the pilot warns about its name (FB-04). A-87 does not change that.
- **A class body cannot name an inherited member** as an end (`bind(mass, ...)` in `A`), because Python cannot see it there. This stays as it is.

## Install
Nothing is installed yet. After signing: a session of Plan (Sonnet) stages the documents, the tests and the install script in `staging/a87/`; maldun runs the script. Then Sonnet writes the code, until the new tests are green.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-26
