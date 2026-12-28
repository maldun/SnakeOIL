1. The model states that the lift departs when `cabin.load <= cabin.limit`, and the limit defaults to 800.0. The 500 kg figure is only in the Cabin docstring, which is prose.
2. The model states no transition from Moving to Resting. Moving only leads to Blocked, so the way back is left open.
3. The model demands no speed for a load of 300. LIFT-1 applies only above 400, and the speed attribute has no value.
4. No. `guard: Ref[Guard]` means the lift refers to a guard without containing one.
5. Between 3 and 5 doors, per `Many[Door, Literal[3], Literal[5]]`.
6. The model states only that an action named `ring_bell` runs on entering Moving. Its body is `...`, so nothing about what it does is specified.
7. No. LIFT-2 has no `constraint`, so "Nobody can get hurt" is prose that nothing checks.
8. The model leaves this open. No transition or requirement uses the `closed` attribute of the doors.
9. None. `check_weight` is a plain top-level function, so the model ignores it, and its 700.0 threshold is not used by `depart`.
10. The model states that the lift must be in Resting, `lift.called` must be true, and `cabin.load <= cabin.limit` must hold.
