# Amendment A-98: the plain name in a mark has to reach the part from the declaration the mark names (approved)

Sign with: M-x requirement-sign

Status: approved. From finding F-10 of the third run in `verification-report-g-redefine.md`; also F-11. Goal G-REDEFINE. Kind: tighten.

## Today
```python
class Car(Part):
    engine: E

class Sport(Car):
    v8: F = redefines(Car.engine)       # replaces engine under another name

class Truck(Part):
    engine: attribute[float]            # another class, same name

class X(Sport, Truck):
    y: F = redefines(Sport.engine)      # names the member of Car, through Sport
```
Since A-97 `X` gets `part y : F redefines engine;` with exit code 0. `Sport` hands down no `engine`, so the only `engine` that `X` sees is that of `Truck`. The pilot rejects the text ("An occurrence, item or part must be typed by occurrence definitions"); if `Truck.engine` were a part it would accept it and `y` would redefine the wrong member, with no message. Before A-97 (`77d5f13`) the text was `redefines Car::engine;` and the pilot accepted it. So this is a regression of A-97. The same holds for `X(Truck, Sport)` and for `X(Mid, Truck)` with `Mid(Sport)`, also over two files.

The same wrong text was and is written without any renaming: `X(Truck, Car)` with `redefines(Car.engine)` gives `redefines engine` (the member of `Truck` is found first). The pilot accepts `Car::engine` there.

## Why A-97 did not cover it
A-97 asks whether *some* general type of the part hands the name down. The plain name is only right if what reaches the part is the declaration that the mark names (that of `Car`, or one that declares the same member again below `Car`). A second class with a member of the same name that is unrelated to `Car` makes the question "does the name reach the part?" answer yes for the wrong member.

## Rule
Let `D` be the class that declares the member the mark names (as in A-96). The question is asked at the part that holds the mark: which classes' declarations of the name reach it through its direct general types?

| Case | Written |
|---|---|
| Declarations reach the part, and each is that of `D` or of a class that derives from `D` | `redefines engine`, as today |
| None reaches it (a class in between redefined the member under another name) | `redefines Car::engine`, `Car` the class that declares it (A-97) |
| One reaches it that is neither `D` nor derived from `D` (alone or beside those of `D`) | `redefines Car::engine` (new) |
| `D` is defined in another file | `redefines cars::Car::engine`, as before |
| The part is not known (`owner` is None) | as in A-96: asked of the class named in the mark |

A diamond stays as it is: `X(Sport, Van)` with `Van(Car)` hands down `engine` of `Car`, so the mark `redefines(Car.engine)` is written `redefines engine`.

## Changed requirement
**REQ-SWR-043 – Redefines** (N-3.1)
- Text, second sentence, today (A-97): "If no general type of the part that holds the mark hands down the name, then the StructureWriter shall write the name with the class that declares it, with the package in front if that class is defined in another file."
- Text, second sentence, new: "If no general type of the part that holds the mark hands down the name, or one hands down the name from a class that is neither the class that declares the member nor derives from it, then the StructureWriter shall write the name with the class that declares it, with the package in front if that class is defined in another file."
- Rationale, added: "Example: `y: F = redefines(Sport.engine)` in `X(Sport, Truck)`, where `Truck` declares its own `engine`, is written `part y : F redefines Car::engine;` (A-98)."

No other requirement changes.

## New scenarios (protected tests, staged after the signature)
- **TC-SWR-094** (REQ-SWR-043, end-to-end, stage 1): `Car`, `Sport`, `Truck` and `X(Sport, Truck)` as above in one file give `part y : F redefines Car::engine;`; the same with `X(Truck, Sport)`; `X(Truck, Car)` with `redefines(Car.engine)`; the first again with `Car`, `Sport` in `cars.pyoil` and `X` in a second file that imports only `F`, `Sport` and `Truck`, giving `redefines cars::Car::engine;`; and the diamond `X(Sport, Van)` with `Van(Car)` giving `redefines engine;`. Exit code 0 and no message beside the warning that `X` inherits `engine` twice, which the translator gives today (the check says which).
- **TC-STR-051**, extended (stage 4): the pilot accepts the results of TC-SWR-094 that name `Car::engine` (one file, and the two files together), with the member of `Truck` an attribute, without an error. The warning that `X` inherits `engine` twice is the translator's, not the pilot's; the pilot's own warnings are checked as before.

The models go into `tests/helpers/renamed_models.py` beside those of A-96 and A-97.

## Existing tests and models
None changes. In a throwaway clone of `fd850b6` the rule above replaced the check of `mark_target`: the five cases of F-10 and the cases of A-97 give the texts of the table, and the unit and acceptance tests without the pilot (2241) all pass. Not yet run: the 71 `.pyoil` files of the repository (the Verify found identical output for A-97; the third row does not apply to them as long as none has a second class with the member), the pilot on the new models, stage 4. They are part of T-94.

## Other ways
- Keep A-97 and accept F-10 as a known limit (the third Verify offers it): simple, but the translator then writes a text that the pilot rejects, or accepts for the wrong member, without a message, which is what A-96 and A-97 were meant to end.
- Always write the class with the member (`redefines Car::engine`) whenever the part has more than one general type: shorter rule, but it changes the text of every mark below two general types that works today (`redefines engine`).

## Task
T-94 (implementing on Sonnet): unit tests first, then `Hierarchy.mark_target` in `support/inheritance.py`: with `owner`, collect the classes that the direct general types of `owner` hand down for the name and write the plain name only if there is at least one and each is `D` or derives from `D`. In the same task the unit tests of F-11, in `tests/unit/test_renamed_replacements.py`:
- a mark below two general types of which only one still hands down `engine` (diamond, `Van(Car)`): plain `engine` (the fault `any` to `all` survived);
- `L(K1, K2)`, both renamed `e`, with `redefines(K2.e)`: `B::e` (the fault "the declaring class is looked up from `owner`" survived);
- a call of `mark_target` without `owner`: the old behaviour (one test, because no other path reaches it).

Green when: TC-SWR-094, TC-STR-051 with the new models, the three F-11 tests, all stages, stage 4 whole. Then a fourth Verify of F-10 and F-11 only.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28
