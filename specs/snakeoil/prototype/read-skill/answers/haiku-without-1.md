1. The depart transition's guard returns `lift.cabin.load <= lift.cabin.limit`, and `limit` defaults to 800.0, so up to 800.0 inclusive.
2. The model defines no transition from Moving to Resting; the only transitions are Resting to Moving (`depart`) and Moving to Blocked (`jam`).
3. The model demands no speed for a load of 300, because SlowWhenHeavy only constrains speed when the load is above 400.
4. No, the lift does not contain the guard; it holds a reference to one (`guard: Ref[Guard]`).
5. The lift has between 3 and 5 doors (`Many[Door, Literal[3], Literal[5]]`).
6. Nothing; `ring_bell` is an on-entry hook for Moving whose body is only `...`.
7. No, the model does not ensure it; SafeForPeople has the docstring "Nobody can get hurt." but no constraint.
8. The model does not prevent this; the depart guard checks only the cabin load against its limit, not the doors.
9. Its docstring says the lift refuses to move when too heavy, but it is not used in any transition or constraint, so it has no effect in the model.
10. The lift must be called (`lift.called` is true) and the cabin load must be at most its limit, while the lift is in Resting.
