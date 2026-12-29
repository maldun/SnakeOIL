# Amendment A-99: a mark below a class that renamed only one declaration, and a class hidden by a member (approved)

Sign with: M-x requirement-sign

Status: approved. From findings F-13 and F-14 of the fourth run in `verification-report-g-redefine.md`. Goal G-REDEFINE. Kind: tighten.

F-14: maldun chose to keep the output working (the name from the root, `$::`), 2026-12-29; not an error.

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

### F-14: the name from the root (way B, chosen by maldun)
If a mark is written with the class (`Car::engine`, or `cars::Car::engine` with the package) and the first name of it is also the name of a member of the part that holds the mark, own or inherited, then the StructureWriter writes the whole name from the root of the namespace, with `$::` in front and the package of the own file if the class is defined there. Otherwise the text is as in A-97 and A-98.

| Model | Written |
|---|---|
| `X(Car, Truck)`, `Truck` has a member `Car`, one file `m` | `part y : F redefines $::m::Car::engine;` |
| the same with `Car` in `cars.pyoil`, `Truck` has a member `cars` | `part y : F redefines $::cars::Car::engine;` |
| no member hides the first name | as today: `Car::engine`, `cars::Car::engine` |

Checked with the pinned pilot (hand-made texts, `Truck.engine` an attribute; scratch models, not yet in the tests):

| Written | One file, member `Car` | Two files, member `cars` |
|---|---|---|
| `Car::engine` / `cars::Car::engine` | rejected ("Couldn't resolve reference") | rejected |
| `m::Car::engine` / `m::cars::Car::engine` | accepted | rejected |
| `$::m::Car::engine` | accepted | – |
| `$::cars::Car::engine` | – | accepted |

So `$::` is the one form that works whatever the part holds, also if a member is named like the package. The pilot's own warning "Duplicate of inherited member name" stays, as in A-98. Not checked: a member named like the package in one file (`m`), and a class nested in more than one package.

## Changed requirements
**REQ-SWR-043 – Redefines** (N-3.1)
- Text, added as a third sentence: "If the first name of the written mark is also the name of a member of the part that holds the mark, then the StructureWriter shall write the mark from the root of the namespace, with `$::` in front."
- Rationale, added: "Example: `part y : F redefines $::m::Car::engine;` where `Truck` has a member `Car` (A-99)."
- Rationale, added: "A class that redefines the member of a name under another name still hands down the same name from its other general types: `X(Truck, Car)` with `redefines(Car.engine)` hands down the `engine` of `Truck` (A-99)."

No other requirement changes.

## New scenarios (protected tests, staged after the signature)
- **TC-SWR-095** (REQ-SWR-043, end-to-end, stage 1):
  - F-13: the model above gives `w` `part w : F2 redefines Car::engine;`; the same with `X(Sport, Truck)` and `redefines(Sport.engine)`, with `Z(X, Car)`, with `Mid(X)` between `X` and `Z`, and over two files (`cars::Car::engine`). Exit code 0.
  - F-14: the F-14 model gives `part y : F redefines $::m::Car::engine;`; with `Car` in `cars.pyoil` and a member `cars` in `Truck`, `$::cars::Car::engine`; `X(Truck, Car)`. Without the hiding member the output is as in TC-SWR-094. Exit code 0.
- **TC-STR-051**, extended (stage 4): the pilot accepts the F-13 results (one file and two files, `Truck.engine` an attribute and a part, where the second must not redefine the member of `Truck`) and the F-14 results (one file, two files).

The models go into `tests/helpers/renamed_models.py` beside those of A-96 to A-98.

## Existing tests and models
None changes. Not yet run: the unit and acceptance tests with the new rule, the 71 `.pyoil` files of the repository (no file meets F-13 or F-14), the pilot on the new models, stage 4. They are part of T-95.

## Other ways
- Accept F-13 and F-14 as known limits (the fourth Verify offers it, "verified with accepted deviations"): nothing to build, but the translator then writes, with exit code 0, a text that the pilot rejects or accepts for the wrong member, which is what A-96 to A-98 were meant to end. F-14 would stay a regression for `X(Car, Truck)`.
- Fix only F-13 now and leave F-14: possible, the two do not depend on each other.
- Report an error for F-14 as for `:>>` (REQ-SWR-066): shorter, but it refuses `X(Car, Truck)`, which worked before A-97. Not chosen.

## Task
T-95 (implementing on Sonnet), unit tests first in `tests/unit/test_renamed_replacements.py`:
- F-13: the model above, the `Sport`/`Truck` form, and the diamond that must stay plain. `Hierarchy._renames` has to know the class the mark leads to. The reader replaces the written mark (`usage.redefines`) by `engine` or `Car::engine`, so the class is lost; the usage has to keep it (a field next to `redefines`, set in `resolve_marks`), and `_hands_down` leaves out the declaration of `D` only. Marks are resolved one after the other and each changes what the next one sees: the unit test has two marks in one model in both orders.
- F-14: the writer checks the first name of a written mark against the members of the part, own and inherited, and writes `$::` in front (`writer/structure.py`, where the mark is spelled).
- Mutants as in T-94: leaving out the class check, dropping all declarations as today, dropping none.

Green when: TC-SWR-095, TC-STR-051 with the new models, the unit tests, all stages, stage 4 whole. Then a fifth Verify of F-13 and F-14 only.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-29
