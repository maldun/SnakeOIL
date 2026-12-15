# Amendment A-30 (proposed 2026-12-15): the output keeps the order of the model file

Draft for maldun. Requirements with status Draft, scenarios and `architecture.sysml` are
edited; the Approved texts below, protected files and code are not.

## Why
maldun, during M-A: the translation mixes the order of the elements, most visibly in the
comment example, where the three comments at the top of the file come out last. The meaning is
the same, but the two files are hard to compare. Today the writer groups by kind (D-16).

## The rule
The elements of the package are written in the order of their statements in the model file,
and so are the elements inside them (maldun, 2026-12-15: if the order is kept, then
consistently). That adds two places where the writer reorders today: the states and
transitions of a state machine, and the ends of a derivation usage (keyword order of the call).

- First, unchanged: the package documentation, `private import ScalarValues::*;`, the
  derivation import, then the imports of the model in their order.
- A port definition generated from a part or context stays directly before its owner.
- An action definition and its usage are each written where their statements are.
- A comment or documentation of an alias stays in the body of the alias.
- Python defines a name before it is used, so the order is legal SysML. References that SysML
  allows forward (a comment `about` a later element) cannot occur.

## Requirements
New:

- **REQ-STR-042** (top, Draft): The SnakeOILSystem shall write the elements of a package in the
  order of their statements in the model file, after the documentation and the imports.
- **REQ-SWR-065** (low, Draft): The StructureWriter shall order the blocks it writes and the
  blocks of the requirement and behavior writers by the line of their element.

Changed. "Approved" texts are yours to change; the others I would edit on approval.

| Requirement | Status | Proposed text |
|---|---|---|
| REQ-SWR-021 | Approved | The StructureWriter shall write unit types, attribute definitions and port definitions each at the place of its class in the model file. |
| REQ-SWR-028 | Approved | The StructureWriter shall write each action definition at the place of its class and each action usage at the place of its statement. |
| REQ-SWR-034 | Approved | The BehaviorWriter shall return the state definitions in source order, one block each. |
| REQ-SWR-053 | Draft | The StructureWriter shall write the documentation and the imports of a package first, then all other elements in the order of the model file. |
| REQ-SWR-062 | Draft | keep the collision error; drop the fixed order of the four kinds |
| REQ-RQW-005 | Draft | The RequirementWriter shall return the requirement definitions in source order, one block each. |
| REQ-WRT-004 | Draft | drop "after the parts" |
| REQ-SWR-031 | Approved | The initial state stays the target `entry; then <name>;` before all states and transitions; states are written in file order between the transitions. |
| REQ-SWR-060, REQ-SRD-104 | Draft | the ends of a derivation usage in the order of the keywords of the call |
| IF-008 | – | unchanged: the StructureWriter knows the lines from the models |

`docs/deviations.md`, D-16 keeps only: a type is written before its use (Python), and the added
`ScalarValues` import.

## Checks
Tried on a throwaway clone of `651a3a7` (2026-12-15).

- `tests/unit/test_source_order.py` passes, so its expected-failure mark has to go.
- Protected checks with a new expectation: TC-SWR-022, 030, 038, 060, 066 and TC-SRD-109; the
  hand-made lamp model of TC-WRT-006 gets the line numbers of the example. One expected file
  changes (`corpus_comments.sysml`). An action usage that follows its definition stays with it,
  so TC-SWR-027 and the action golden are unchanged.
- With the changes staged in `staging/a30/`, the final trial passes 1064 checks and the 50
  large ones; the one failure is the order test, which must lose its mark.

Staged: `staging/a30/install-a30.sh`.

## What stays fixed
These have no place of their own in the file, or Python forces them:

- the `ref` of a state machine's subject and `entry; then ...;` come first in the machine;
- ports come before the `perform` statements that use them (D-9, Python);
- the form of a requirement definition and of a signature port.

The pilot accepts a state machine with states and transitions mixed, and an exit action
before an entry action (tried 2026-12-15). Ordering states and transitions broke no further
check in the trial. 

## Decisions
- No performance reason speaks for grouping: ordering is a sort of the elements by line.
- Order inside elements: yes (maldun, 2026-12-15).
- File order is the default output (maldun, 2026-12-15, as there is no performance gain in
  grouping). No option for the grouped form is planned.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-15
