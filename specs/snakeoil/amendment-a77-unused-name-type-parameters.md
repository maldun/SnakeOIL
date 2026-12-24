# Amendment A-77: unused local name, type parameters on a requirement function (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand-2.md`, V-15 and V-16. Until this amendment is signed, the approved texts stay in force and nothing below is applied.

Decided by maldun in the chat (2026-12-24): V-15 gets a warning; V-16 is not allowed; no generics in the core language (they may be considered for the overlay).

## Please decide
Signing accepts the proposals. To change one, write it here or say so before you sign.

| # | Question | Proposal |
|---|---|---|
| 1 | When is a local name "not used"? | When nothing in the constraint function reads it |
| 2 | `bound = c.time`, `late = bound > 9.0`, and `late` is not read: how many warnings? | One, for `late`. `bound` is read; after the repair of `late` nothing is left |
| 3 | A name that starts with `_`, as in `_ = c.time > 9.0` | It is warned too. A demand that is meant not to count can be a comment |
| 4 | The warning, if the requirement also has an error | Only the error, as for REQ-RQR-061 |

## V-15: a local name that nothing uses
```python
@requirement(id="R1")
class RingsInTime:
    def constraint(self, c: AlarmClock) -> bool:
        late = c.time > 9.0
        assert c.ringing
        return True
```
Today: exit 0, no message, and `c.time > 9.0` is not in the result.

### REQ-DGN-028 (Local name that is not used), new, group "Demand mistakes"
- Proposed: If a constraint function assigns a local name that nothing reads, then the SnakeOILSystem shall warn that the name is not used and ask whether an assert is missing, naming the name and its line.
- Rationale: The expression is not in the result; often an `assert` was forgotten. Decided by maldun (2026-12-24).

### REQ-RQR-063 (Local name that is not used), new, group "Demand problems"
- Proposed: If a constraint function assigns a local name that nothing reads, then the RequirementReader shall report a warning that the name is not used, naming the name and its line.

Both forms are meant: the constraint of a class and a requirement function. The exit code stays 0 and the result is written as before.

## V-16: type parameters on a requirement function
`def rings_in_time[T](c: AlarmClock) -> bool` is accepted and `[T]` is ignored. It is valid Python 3.12, but SysML v2 has no type parameters, so there is nothing to write. A requirement class already gives an error (REQ-SRD-120).

### REQ-RQR-055 (Form of a requirement function)
- Today: If a requirement function lacks exactly one parameter annotated with a part, or has a default or a return annotation other than `bool`, then the RequirementReader shall report an error naming it.
- Proposed: If a requirement function lacks exactly one parameter annotated with a part, or has a default, type parameters or a return annotation other than `bool`, then the RequirementReader shall report an error naming it.

## Checks
| Check | Verifies | Given | Then |
|---|---|---|---|
| TC-DGN-028, new | REQ-DGN-028, REQ-RQR-063 | `late = ...` that nothing reads: in a method, before a single return, in a requirement function, and reading `bound`. Counter cases: `late` asserted, as the condition of an `if`, read through another name, returned, inside `always(...)` | one warning naming `late` and its line, exit 0, the result is written; no message for the counter cases |
| TC-RQR-055, extended | REQ-RQR-055 | also: `def bad[T](c: Clock) -> bool:` | one error naming `bad` |

No existing test changes. The two protected test files only get the new cases (`staging/a77/files/`).

Tried on a throwaway clone of the branch: the five new cases that expect a message fail without the rules; with both rules all 1554 fast tests pass; no file in `examples/` gets a new message. The pilot tests were not run on the clone.

## On applying
`bash specs/snakeoil/staging/a77/install.sh` from the root of the worktree. It writes the requirement texts, the test cases, TR-DEM-002 and 003, the two test files, the binding map, the model mirror, step 6 of `decomposition.yaml`, the review log and a log entry. It commits nothing. The new checks are red until the fix task (T-58).

## Not changed
- IF-006, the output of the writer, `stages.yaml`.
- Type parameters on functions that are no requirement.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-24
