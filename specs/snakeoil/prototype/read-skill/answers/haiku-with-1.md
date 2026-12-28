1. The model states the lift departs when `lift.cabin.load <= lift.cabin.limit` holds, with `lift.called` as the trigger (the model gives no load value of 700 or 500 kg for departure; that is in the `check_weight` function, which is not part of the model).
2. The model states no transition from Moving back to Resting, so the lift stays in Moving (the model leaves the return open).
3. The model states nothing for a load of 300: LIFT-1 only applies when the load is above 400, so it demands no speed at 300.
4. The model states the lift has a reference to a guard (`guard: Ref[Guard]`), so it knows the guard but does not contain them.
5. The model states the lift has three to five doors (`Many[Door, Literal[3], Literal[5]]`).
6. The model leaves `ring_bell` without a body (`...`), so only its name is part of the model: it is run on entering Moving.
7. The model does not ensure this: LIFT-2 has no `constraint`, so its demand is only prose.
8. The model states nothing about doors and departure, so it neither allows nor forbids it; the door state is not linked to Travel.
9. The model states nothing from `check_weight`: it is a plain top-level function, so it has no effect on the model.
10. The model states that `lift.called` must be true (the trigger) and `lift.cabin.load <= lift.cabin.limit` must hold (the condition of `depart`).
