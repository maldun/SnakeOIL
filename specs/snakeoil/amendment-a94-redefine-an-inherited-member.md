# Amendment A-94: `redefines` may name a class that inherits the member (proposed)

Sign with: M-x requirement-sign

Status: proposed. From finding F-3 of the Verify of G-IMPORT.PAIR; maldun decided on 2026-12-28 to accept the form, together with FB-04. Goal G-REDEFINE. Kind: relax.

## Today
```python
class Car(Part):
    engine: E

class Sport(Car): ...

class X(Sport):
    engine: F = redefines(Sport.engine)   # F derives from E
```
This is refused: "'engine' redefines 'Sport.engine', which is no part member of a general type". In Python `Sport.engine` is the member of `Car`, and `redefines(Car.engine)` is accepted.

## Changed requirement (N-2.1)
**REQ-SRD-070 – Redefines of an unknown member**
- Text, new: "If the class of a redefines value is no general type of the owner class, or neither declares nor inherits such a part member, then the StructureReader shall report an error with the member name and its line."
- Rationale, added: "The inherited member is the one that Python finds (A-87). Example: `redefines(Sport.engine)`, where `Sport` derives from `Car` and `Car` declares `engine`."

If the requirement is frozen, the install adds the row in the joint amendments of that goal.

## Changed scenario
**TC-SRD-070** gets a third case that is accepted: `redefines(Sport.engine)` as above gives the same model as `redefines(Car.engine)`. Its two errors stay.

## Effect
Tried on 2026-12-28 in a throwaway copy of `goal/import.pair`, which compares definitions and not names (T-86):
- **Result:** `part engine : F redefines engine;`, the same line as with `redefines(Car.engine)`. The pilot accepts it, in one file and with `Car` and `Sport` in another file.
- **Still refused:** a member that the class does not have, and a class that is no general type.
- **Tests:** unit and acceptance tests pass without a change; the tests with the pilot were not run.
- **Code:** one condition in `reader/structure.py`, `_redefinable`: `isinstance(hierarchy.member(general, name), PartUsage)`. That function comes with G-IMPORT.PAIR, so its merge goes first.

## Task
T-91: test first, then the condition; the guide or README where it shows `redefines`. Green when: TC-SRD-070, all stages. Depends on: A-94, the merge of G-IMPORT.PAIR.

## Install
After signing, the change is staged in `staging/a94/` with an install script that maldun runs.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28
