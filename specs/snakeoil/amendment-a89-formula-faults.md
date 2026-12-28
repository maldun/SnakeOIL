h * Amendment A-89: formulas that make no sense, and the docstring of a relation (proposed)

Sign with: M-x requirement-sign

Status: proposed. From the fourth verification of G-CONNECT.VALUE (`verification-report-g-connect-value-4.md`): F-27, F-30, F-31, F-32. Kind: tighten. F-25, F-26 and F-33 needed no amendment and are fixed.

## Today
Each of these is written without a message (the docstring with a warning):

```python
assert_constraint(lambda g: g.speed + 1.0)                        # no truth value
total: attribute[float] = Expression(lambda g: g.label + g.speed)  # a text plus a number
assert_constraint(lambda g: True)                                  # says nothing
assert_constraint(lambda g: False)                                 # can never hold

@assert_constraint
def holds(self) -> bool:
    """It moves."""                                                # not written
    return self.speed > 0.0
```

## Rule
| Case | Result |
|---|---|
| A relation whose formula is a number or a text | error (new) |
| A text in arithmetic; a condition of `if`/`and`/`or`/`not` that is a number or a text | error (new) |
| The two branches of `a if c else b` of different kinds | error (new) |
| A relation that is the constant `True` | error "demands nothing", as the longer form says for `return True` |
| A relation or an `assert` that is constantly `False` | warning (new), as for a requirement; the model is translated |
| `always(...)` around the formula of an `Expression` | error (new): a value holds at no special time |
| Docstring of a method under `@assert_constraint` | written as `doc` inside the constraint (the pilot accepts it, tried 2026-12-27) |
| Two formulas that name each other | no message: both equations are written as stated |

Only number, text and truth value are told apart, as before. Where a kind is not known (a library type such as `TorqueValue`), there is no message.

## Changed requirements

**REQ-DGN-047 – Types that do not fit in a formula**
- Text, new: "If a formula compares or combines values of kinds that do not fit, or gives a value of a kind that does not fit its place, then the SnakeOILSystem shall report an error naming them."
- Rationale, new: The kinds are number, text and truth value. A relation and a condition need a truth value, arithmetic needs numbers, and a declared value needs the kind of its attribute.

**REQ-SRD-080 – Docstring reading** (N-2.1)
- Added to the list of elements: "relation".

**REQ-SWR-049 – Documentation block** (N-3.1): unchanged text; it covers the new element.

## New requirement (`requirements.md`, priority Must, fixed)

**REQ-DGN-051 – Relations that say nothing** (parent HR-008)
- Text: "If an asserted relation is constantly true, then the SnakeOILSystem shall report an error, and if it is constantly false, a warning, naming the relation."
- Rationale: Such a relation is a mistake; a requirement gets the same warning today.
- Verified by: TC-DGN-051

## Also to be said in a requirement
**REQ-DGN-049** gets the sentence in its rationale: "A nested part class and a `@usage` class are such other places." The code does this already.

## Scenarios
| ID | Given → When | Then | Verifies |
|---|---|---|---|
| TC-CON-039 | one model each: a number as relation; a text as relation; `label + speed`; `if g.speed:`; `1.0 if g.open else g.label`; `Expression(lambda g: always(g.speed))` → translated | one error at the line, no output | DGN-047 |
| TC-CON-040 | a method under `@assert_constraint` with a docstring → translated, checked with the pilot | the `doc` inside the constraint, no message; the pilot reports no error and no warning | SRD-080, SWR-049 |
| TC-DGN-051 | a relation `True`; one `False`; an `assert False` in the longer form → translated | the first: one error, no output; the others: exit code 0 and one warning naming the relation | DGN-051 |

## Effect
- **Models:** `examples/relations.pyoil` and the approved test models have none of these; their output does not change.
- **Interface:** IF-002 v13: `AssertConstraint` gets `doc: list[str]`, default empty. The field list of v12 (`name`, `formula`, `line`) is in a protected test and changes with it.
- **Test requirements:** TR-CON-012 and TR-CON-013 also apply to the new scenarios.

## Not in this amendment
F-28 (the overlay and a local alias), F-29 (a call inside a `@port` method or a helper function) and F-34 (records): minor, left as they are unless you want them in.

## Install
After signing: tests, documents and an install script are staged in `staging/a89/`; maldun runs the script.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-27
