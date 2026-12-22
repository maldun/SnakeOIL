# Amendment A-66 (proposed 2026-12-22): an example run is an error, not dropped in silence (NFR-3)

Sign with: M-x requirement-sign

Status: Approved

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a66/`: requirement, test case, protected check, one install script) and try it on a copy
of the repository, as for A-59.

## Why
The alarm clock of G-BEHAVIOR.SELF has an example run, `def one_use(use: Usage) -> None`. A model
with such a function is translated with exit code 0, no message, and nothing of the run in the
result (`ideas/alarm-clock-gaps.md`). That contradicts NFR-3 and REQ-RDR-006: a construct outside
the supported subset is reported.

It was decided so on 2026-11-24 (A-11, REQ-SRD-027): a function at the top level stays silent,
because it may be a helper or hold a class that the requirement reader reports itself. Example runs
did not exist then. The protected check TC-SRD-028 asks that `def helper() -> int` stays silent.

## Proposal
1. **New requirement, REQ-SRD-127 – Example run** (N-2.1, group Problems, parent REQ-RDR-006, Must, Test):
   If a function at the top level of a file has a parameter whose type names a part class or a state
   machine of that file, then the StructureReader shall report an error at the line of the function,
   naming the function and saying that example runs are not supported yet.
   - Example: `def one_use(use: Usage) -> None:` with `class Usage(StateMachine)`.
   - Also for `async def`. One error for each function, however many parameters fit.
2. **REQ-SRD-027 keeps its text**, which leaves functions out of the warning. Its rationale changes
   from "Function definitions stay silent, because ..." to "A function that takes nothing of the model
   stays silent, because ...; the others are REQ-SRD-127."
3. **New test case, TC-SRD-134**, verifies REQ-SRD-127: a function that takes a state machine, one that
   takes a part, and an `async` one give one error each with name and line. TC-SRD-028 stays as it is.
4. **Evidence.** `tests/unit/test_example_runs.py` (written 2026-12-22, seen red: 3 of 3 fail) moves into
   a protected acceptance check and gets the marker REQ-SRD-127.

The requirement is temporary by intent: G-BEHAVIOR.RUNS replaces it when runs get a meaning.

## What was tried
On a throwaway copy, not in `src`:

| Rule | Result |
|---|---|
| Error for every top-level function without a class in it | Breaks TC-SRD-028 (protected) and two unit checks (`test_f6_decisions_slice4.py`, `test_lost_constructs_f8.py`) |
| Error only for a function that takes a part or a machine | The new checks and all checks of `tests/acceptance/reader` pass, with the two unit files above (272) |

The second trial had the two class names written into it; the general rule is not built yet. Not run
with it: the other acceptance checks and the pilot stages. Among the `.pyoil` files in `examples`,
`input` and `ideas`, a text search found only the pomodoro sketch with such a function; it does not
translate today anyway.

## What this does not solve
- **A run without a type**, `def one_use(use):`, stays silent (decision 2).
- **A type from another file** is not recognised; that belongs to G-IMPORT.
- **The overlay** (branch `prototype/overlay`) drops the function itself, before the core sees the plain
  model. It needs the same error of its own, in G-OVERLAY.PLAIN.
- What a run means (`wait`, `state`, sending events): G-BEHAVIOR.RUNS.

## Decisions (my recommendation first)
1. **Error** (recommended), or a warning as for other ignored statements. With a warning the result is
   still written and looks complete.
2. **A function without type hints stays silent** (recommended: it cannot be told from a helper), or a
   warning for each function that has a parameter without a type.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-22
