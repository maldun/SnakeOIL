# IF-004 – problem record, v1

**Owner (provider):** N-4 Diagnostics   **Consumers:** N-2 Reader, N-3 Writer   **Decided by:** N-0   **Mock complexity:** 1   **Suite:** tests/acceptance/contract/test_if_004_problem_record.py   **Frozen:** – (not frozen yet, owner decision 2026-11-16)

| Name | Input | Output | Notes |
|---|---|---|---|
| report | Problem(file: str, line: int, column: int, name: str, kind: "error" or "warning", message: str) | – | kinds other than error and warning raise ValueError |
| problems | – | list[Problem] | in reporting order |
| has_errors | – | bool | True if any problem has kind error |
| format | Problem | str | `file:line:column: kind: message [name]` |
| check_name | name: str, file: str, line: int, column: int | – | records a warning if the name is reserved |

Python names in `snakeoil.diagnostics`: `Problem`, `Diagnostics`.
