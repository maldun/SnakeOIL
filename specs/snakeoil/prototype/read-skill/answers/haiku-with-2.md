1. The model states the lift departs when `lift.called` is true and `lift.cabin.load <= lift.cabin.limit` holds; it gives no fixed load of 500 kg (the docstring says 500 kg, but the condition uses the `limit` attribute, default 800.0).
2. The model has no transition from Moving to Resting, so it leaves this open.
3. The model states no speed for a load of 300: LIFT-1 only applies above 400.0 and demands `speed <= 0.5` for loads over 400, so for 300 it says nothing.
4. The model does not state that the lift contains the guard; `guard: Ref[Guard]` means the lift knows a guard without containing one.
5. The model states that a lift has between 3 and 5 doors (`Many[Door, Literal[3], Literal[5]]`).
6. The model states only that `ring_bell` runs on entering Moving; its body is `...`, so the model leaves its effect open.
7. The model does not ensure this: LIFT-2 is only prose ("Nobody can get hurt") with no constraint, so it is not verified.
8. The model does not state anything about doors being open; no condition in `depart` refers to `doors`, so it leaves this open.
9. The model states nothing about `check_weight`: it is a plain top-level function that is not part of the model, so it has no effect on it.
10. The model states that `lift.called` must be true (the trigger) and `lift.cabin.load <= lift.cabin.limit` must hold, in the `Resting` state.
