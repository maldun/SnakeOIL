# Amendment A-74: findings of prototype run 07 (G-BEHAVIOR.DEMAND)

Status: Approved

Source: carry-over of run 07, signed by maldun on 2026-12-23 (F-1, F-2, F-4, F-5). Until this amendment is signed, the approved texts stay in force.

## F-1: a value named like the parameter

`c = 3.0` in a requirement whose constraint takes `c: Clock` is written without complaint today. The condition `c.elapsed < c` is then ambiguous; the pilot only warns ("Duplicate of other owned member name").

### REQ-DGN-023 (Value named like the parameter), new, group "Value mistakes"
- Proposed: If a requirement value has the name of the constraint parameter of its requirement or of its base, then the SnakeOILSystem shall report an error naming the value and its line.

### REQ-RQR-058 (Value named like the parameter), new, group "Value problems"
- Proposed: If a value has the name of the constraint parameter of its requirement or of its base, then the RequirementReader shall report an error naming the value and its line.

## F-2: a version changes the type of a value

`count = 4.5` in a version of a requirement with `count = 3` is written today; the pilot only warns ("Bound features should have conforming types"). A whole number over a float stays allowed and is read as a float (REQ-RQR-057).

### REQ-DGN-024 (Value of another type in a version), new, group "Value mistakes"
- Proposed: If a version gives a value a type other than the type it has in the base, then the SnakeOILSystem shall report an error naming the value and its line.

### REQ-RQR-059 (Value of another type in a version), new, group "Value problems"
- Proposed: If a version gives a value a type other than the type it has in the base, then the RequirementReader shall report an error naming the value and its line.

## F-4: what the operators of a constant expression take

Python would calculate `-True` or `1 or 2`; the result is not what it looks like.

### REQ-SYN-063 (Constant expression as a value), rationale
- Today: A constant expression: literals combined with arithmetic, comparisons and logic, no names, no calls. Example: `24 * 60 * 60`.
- Proposed: A constant expression: literals combined with arithmetic, comparisons and logic, no names, no calls. Arithmetic and the leading minus take numbers, not `True` or `False`; `and`, `or` and `not` take only `True` and `False`; otherwise the expression has no result (REQ-DGN-022). Example: `24 * 60 * 60`; `-True`, `1 or 2` and `not 5` have no result.

## F-5: the message names the requirement

The prototype says "the constraint 'constraint' must end with 'return True'", which names no requirement.

### REQ-DGN-008 (Missing return True)
- Today: ... report an error naming the function and its line.
- Proposed: If a constraint function with assert statements does not end with `return True` outside every if statement, then the SnakeOILSystem shall report an error naming the requirement and the line of the function.

### REQ-RQR-045 (Return True missing)
- Today: ... report an error naming the function and its line.
- Proposed: If a constraint function with assert statements does not end with `return True` outside every if statement, then the RequirementReader shall report an error naming the requirement and the line of the function.

## Also on applying
- The new requirements get rationale, parent (DGN: FR-13, NFR-3; RQR: REQ-RDR-009), traceability rows and model links like their neighbours.
- New groups, because "Demand mistakes" and "Demand problems" are full (10 each).

## Not changed
- IF-006 and the writer.
- F-3 (the warning for `build`) was dropped in the carry-over.
