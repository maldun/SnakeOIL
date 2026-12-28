# Amendment A-99: a mark below a class that renamed only one declaration, and a class hidden by a member (proposed)

Sign with: M-x requirement-sign

Status: proposed. From findings F-13 and F-14 of the fourth run in `verification-report-g-redefine.md`. Goal G-REDEFINE. Kind: tighten (F-13), decision needed (F-14).

**Decision for maldun before signing (F-14):** which of the two ways below. The text of the rule and of REQ-SWR-043 / REQ-SWR-066 is written for way **A** (error). If you choose **B**, say so and the draft is changed before you sign.

## Today
F-13:
```python
class Car(Part):
    engine: E

class Truck(Part):
    engine: attribute[float]            # another class, same name

class Van(Car):
    pass

class X(Truck, Car):
    y: F = redefines(Car.engine)        # renames the member of Car; Truck.engine still comes down

class Z(X, Van):
    w: F2 = redefines(Car.engine)       # Van hands down engine of Car, X that of Truck
```
`y` is written `part y : F redefines Car::engine;`, which is right (A-98). `w` is written `part w : F2 redefines engine;` with exit code 0. `X` stands first and hands down the `engine` of `Truck`, so the pilot rejects the text if that is an attribute, and accepts it for the wrong member if it is a part. Also: `X(Sport, Truck)` with `redefines(Sport.engine)`, `Z(X, Car)`, a class between `X` and `Z`, and over two files.

Cause: `_renames` in `support/inheritance.py` compares only the last part of the mark (`engine`) and `_hands_down` then returns nothing for the whole class. REQ-SWR-043 already says what is wanted; the code does not do it. Not a regression.

F-14:
```python
class Truck(Part):
    engine: attribute[float]
    Car: E                              # a member named like the class

class X(Car, Truck):
    y: F = redefines(Car.engine)        # needs Car::engine, but `Car` means the member
```
Since A-97/A-98 `y` is written `part y : F redefines Car::engine;` with exit code 0, and the pilot rejects it ("Couldn't resolve reference to Feature 'Car::engine'"). For `X(Car, Truck)` this is a **regression** of A-98 (`434df55` wrote `engine`, which was right). For the form `:>> Car::engine` the translator reports such a hidden class (REQ-SWR-066); for a mark it does not, because `looked_up` in `writer/hiding.py` reads `replaces` and the type of a member, not its `redefines`.

## Rule
### F-13: only the named declaration is dropped
A class that redefines a member under another name hands down, for the old name, what its general types hand down **except the declaration the mark leads to** (the class `D` that declares the member the mark names, as in A-96). Declarations of the same name that come from other general types stay.

| Model | `hands_down(X, engine)` today | new |
|---|---|---|
| `X(Truck, Car)`, `redefines(Car.engine)` | none | `Truck` |
| `X(Sport)`, `Sport` renames `Car.engine` (A-96, A-97) | none | none |
| `X(Sport, Van)`, `Van(Car)` (diamond) | `Van`'s declaration of `Car` | the same |

So `Z(X, Van)` above: `X` hands down `Truck`'s, `Van` hands down `Car`'s; the first is not `D` and does not derive from it, so `w` is written `redefines Car::engine` (the rule of A-98, now with the right input).

### F-14: way A (proposed): an error
If a mark has to be written with the class (`Car::engine`, or `cars::Car::engine` with the package) and the part that holds it has a member, own or inherited, that takes the name of the class (or of the package), then the StructureWriter reports an error naming the member, as for `:>> Car::engine` (REQ-SWR-066).
- Short, same rule as for `:>>`, no new text form.
- `X(Car, Truck)` with the member `Car` is refused, where it worked before A-97.

### F-14: way B (other way): the package of the own file in front
Write `m::Car::engine` (`m` the package of the own file) when the class is hidden.
- Keeps `X(Car, Truck)` working; one hand-made model in the pilot accepted it.
- Not yet checked: whether the pilot resolves `m::Car` for a class of another file (the case `cars::Car::engine` with a member named `cars`), and whether it needs the package in every mark below a hiding member. It would need a probe first.

## Changed requirements
**REQ-SWR-043 – Redefines** (N-3.1), text: second sentence unchanged. Rationale, added: "A class that redefines the member of a name under another name still hands down the same name from its other general types: `X(Truck, Car)` with `redefines(Car.engine)` hands down the `engine` of `Truck` (A-99)."

**REQ-SWR-066 – Members that hide names** (N-3.1), way A: rationale, added: "The class and the package in a written mark (`redefines Car::engine`) are referred to too (A-99)." Verified by: TC-SWR-095 added.

No other requirement changes.

## New scenarios (protected tests, staged after the signature)
- **TC-SWR-095** (REQ-SWR-043, REQ-SWR-066, end-to-end, stage 1):
  - F-13: the model above gives `w` `part w : F2 redefines Car::engine;`; the same with `X(Sport, Truck)` and `redefines(Sport.engine)`, with `Z(X, Car)`, with `Mid(X)` between `X` and `Z`, and over two files (`cars::Car::engine`). Exit code 0.
  - F-14 (way A): the F-14 model gives an error naming the member `Car` and exit code 1; the same with `cars` over two files; `X(Car, Truck)` and `X(Truck, Car)`. Without the hiding member the output is as in TC-SWR-094.
- **TC-STR-051**, extended (stage 4): the pilot accepts the F-13 results (one file and two files, `Truck.engine` an attribute and a part, where the second must not redefine the member of `Truck`).

The models go into `tests/helpers/renamed_models.py` beside those of A-96 to A-98.

## Existing tests and models
None changes. Not yet run: the unit and acceptance tests with the new rule, the 71 `.pyoil` files of the repository (no file meets F-13 or F-14), the pilot on the new models, stage 4. They are part of T-95.

## Other ways
- Accept F-13 and F-14 as known limits (the fourth Verify offers it, "verified with accepted deviations"): nothing to build, but the translator then writes, with exit code 0, a text that the pilot rejects or accepts for the wrong member, which is what A-96 to A-98 were meant to end. F-14 would stay a regression for `X(Car, Truck)`.
- Fix only F-13 now and decide F-14 later: possible, the two do not depend on each other.

## Task
T-95 (implementing on Sonnet), unit tests first in `tests/unit/test_renamed_replacements.py`:
- F-13: the model above, the `Sport`/`Truck` form, and the diamond that must stay plain. `Hierarchy._renames` has to know the class the mark leads to. The reader replaces the written mark (`usage.redefines`) by `engine` or `Car::engine`, so the class is lost; the usage has to keep it (a field next to `redefines`, set in `resolve_marks`), and `_hands_down` leaves out the declaration of `D` only. Marks are resolved one after the other and each changes what the next one sees: the unit test has two marks in one model in both orders.
- F-14: `writer/hiding.py` reads the `redefines` of a part usage when it is written with a class.
- Mutants as in T-94: leaving out the class check, dropping all declarations as today, dropping none.

Green when: TC-SWR-095, TC-STR-051 with the new models, the unit tests, all stages, stage 4 whole. Then a fifth Verify of F-13 and F-14 only.

Approved by:
Date:
