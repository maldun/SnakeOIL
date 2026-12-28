1. The lift departs while the load is at most the cabin limit, which defaults to 800.0.
2. The model defines no transition from Moving back to Resting.
3. No speed is demanded for a load of 300, because LIFT-1 only applies above 400.
4. No, the lift only holds a `Ref` to a Guard, not the guard itself.
5. A lift has between 3 and 5 doors.
6. Nothing; the body of `ring_bell` is `...`.
7. The model does not ensure this; SafeForPeople has a docstring but no constraint.
8. Yes, the depart guard checks only the load and never references the doors.
9. None; `check_weight` is not used by any transition or requirement.
10. The lift must be called (`lift.called` is true) and the cabin load must be at most its limit.
