# Amendment A-97: a mark that names a class above the one that renamed the member (approved)

Sign with: M-x requirement-sign

Status: approved. From finding F-7 of the second run in `verification-report-g-redefine.md`. Goal G-REDEFINE. Kind: tighten.

## Today
```python
class Car(Part):
    engine: E

class Sport(Car):
    v8: F = redefines(Car.engine)    # replaces engine under another name

class X(Sport):
    y: F = redefines(Car.engine)     # names the class that declares engine
```
`X` gets `part y : F redefines engine;` with exit code 0, and the pilot rejects it: "Couldn't resolve reference to Feature 'engine'". `Sport` hands down no `engine` in SysML, so `X` cannot see the name. The same text was written before this goal (`e2ca677`), so this is not a regression.

The same mark written `redefines(Sport.engine)` is right since A-96: `part y : F redefines Car::engine;`.

## Why A-96 did not cover it
REQ-SWR-043 asks whether *the class named in the mark* hands the name down. Here that class is `Car`, which declares `engine` and so hands it down, and the plain name is written. What matters is whether the name reaches *the part that holds the mark*, through its general types. The code does what the text says.

## Rule
The question is asked at the part that holds the mark:

| Case | Written |
|---|---|
| A general type of the part hands the name down | `redefines engine`, as today |
| None does, because a class in between redefined the member under another name | `redefines Car::engine`, `Car` the class that declares it |
| The same, and `Car` is defined in another file | `redefines cars::Car::engine` |
| `redefines(Sport.engine)` (A-94, A-96) | `redefines Car::engine`, as today |

## Changed requirement
**REQ-SWR-043 – Redefines** (N-3.1)
- Text, second sentence, today: "If the class named in the mark hands down the name no longer, then the StructureWriter shall write the name with the class that declares it."
- Text, second sentence, new: "If no general type of the part that holds the mark hands down the name, then the StructureWriter shall write the name with the class that declares it, with the package in front if that class is defined in another file."
- Rationale, added: "Example: `y: F = redefines(Car.engine)` in `X(Sport)`, where `Sport` has `v8: F = redefines(Car.engine)`, is written `part y : F redefines Car::engine;` (A-97)."

No other requirement changes. REQ-SRD-138 and REQ-SWR-072 are about members declared again without a mark and keep their texts.

## New scenarios (protected tests, staged after the signature)
- **TC-SWR-093** (REQ-SWR-043, end-to-end, stage 1): `Car`, `Sport` and `X` as above in one file gives `part y : F redefines Car::engine;`. `Car` and `Sport` in `cars.pyoil` and `X` in a second file that imports only `F` and `Sport` gives `part y : F redefines cars::Car::engine;`. Exit code 0 and no message.
- **TC-STR-051**, extended (stage 4): the pilot also accepts both results of TC-SWR-093, the two files together, without an error or a warning.

The models go into `tests/helpers/renamed_models.py` beside those of A-96.

## Existing tests and models
None changes. In a copy of `617b03f` the translator was made to stop wherever a mark's plain name reaches the part through none of its general types. The model above stops there. Unit, acceptance and integration tests (2255, without the pilot) all pass, and none of the 71 `.pyoil` files of the repository meets the case.

## Tried with the pilot (2026-12-28)
- Accepted, without a warning: `part y : F redefines Car::engine;` in one file, and `part y : F redefines cars::Car::engine;` over two files. Both texts came from the translator for `redefines(Sport.engine)`. A-97 makes `redefines(Car.engine)` give the same lines.
- Rejected: `part y : F redefines engine;`, the text of today.

## Other ways
- An error that asks the author to write `redefines(Sport.engine)`: simple, but it refuses a mark that Python allows and that names the declaring class correctly.

## Task
T-93 (implementing on Sonnet): unit tests first, then `Hierarchy.mark_target` in `support/inheritance.py`. It is called from `resolve_marks` in `reader/structure.py`. Today it gets the class named in the mark; it also needs the part that holds the mark, and it asks `hands_down` of that part's direct general types. If the part is not known (`owner` is None), it behaves as today.

In the same task, the unit tests of F-8 (second run), in `tests/unit/test_renamed_replacements.py`:
- `L(K1, K2)` where both renamed the member: `:>> A::e, B::e` (A-96, table row 4).
- The diamond in which `B(A)` still hands down `e`: `:>> e`, not `:>> A::e, B::e`.
- `e: F = redefines(L.e)` below the renaming `L`: `part :>> G::e : F;` without a second `redefines`.

Green when: TC-SWR-093, TC-STR-051 with the new models, the three F-8 tests, all stages. Then a third Verify of F-7 and F-8 only.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28

## Record after the signature (F-12, 2026-12-29)
The installed TC-SWR-093 has a third model that is not named above. It was added by the builder of T-93 and installed by maldun with A-97 (`9333a5b`):
- **The model:** `Car` and `Sport` in `cars.pyoil`, and `X` in a second file that imports `F`, `Sport` and also `Car`, and names `Car` in the mark.
- **Expected:** `part y : F redefines cars::Car::engine;`.
- **Correction:** its first expected line was `Car::engine`. It was corrected to `cars::Car::engine` in `staging/a97b` (`9a6d763`, installed by maldun).

The third model only makes the check stricter. Its expected line follows from the text of REQ-SWR-043 ("with the package in front if that class is defined in another file") and from the table above. The pilot accepts it (third run of `verification-report-g-redefine.md`, F-12).

Decided by: Mal'Dun Finsterschreck
Date: 2026-12-29
