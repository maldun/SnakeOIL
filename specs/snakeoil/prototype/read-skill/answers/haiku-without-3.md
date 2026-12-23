1. The lift departs up to a load of `cabin.limit`, which defaults to 800.0.
2. The model has no transition from Moving back to Resting. Moving only leads to Blocked, through `jam`.
3. No speed is demanded for a load of 300, because `SlowWhenHeavy` only applies above 400.0.
4. No, the lift holds only a `Ref[Guard]`, a reference to a guard rather than containment.
5. A lift has between 3 and 5 doors.
6. Nothing: the body of `ring_bell` is `...`, so it is an empty on-entry hook for Moving.
7. No, `SafeForPeople` only has the docstring "Nobody can get hurt" and no constraint, so the model does not ensure it.
8. The model does not say. `depart` never checks the doors, so nothing prevents departure while a door is open.
9. None. `check_weight` is defined but not used in any transition or requirement.
10. `lift.called` must be true, and `lift.cabin.load <= lift.cabin.limit` must hold.
