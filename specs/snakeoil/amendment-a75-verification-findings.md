# Amendment A-75: findings of the verification (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand.md`, V-7 to V-11, P-2, P-3, P-6, P-9, P-15, P-16. Until this amendment is signed, the approved texts stay in force and nothing below is applied.

Every case was run again on `277af40`: each one ends with exit code 0 and no message about the mistake.

## Please decide
Signing accepts the proposals. To change one, write it here or say so before you sign.

| # | Question | Proposal |
|---|---|---|
| 1 | V-8: may a version repeat the subject of its base (`subject = Clock` over a base on `Clock`)? | Yes. Only another part is an error, the same rule as for `subject` beside a constraint parameter (REQ-DGN-011) |
| 2 | P-15: is `+5` allowed as a value? | No, as today. A-71 names only the leading minus |
| 3 | V-9: two definitions of one name | No new requirement: the approved REQ-SWR-015 already asks for this error. It becomes part of the fix task (see V-9 below) |

## V-7: a version with a further base
`class Short(Long, Second)`, `(Long, Part)` and `(Long, Undefined)` read only `Long`.

### REQ-DGN-027 (Version with a further base), new, group "Version mistakes" (new)
- Proposed: If a class derived from a requirement class has a further base class, then the SnakeOILSystem shall report an error naming the class and the further base.
- Rationale: The core stays clear: one base, one constraint. Python would use only the constraint of the first base, SysML demands those of all bases. Decided by maldun (2026-12-24): the overlay resolves several bases into a plain model (G-OVERLAY.INHERIT).

### REQ-RQR-062 (Version with a further base), new, group "Lost member problems"
- Proposed: If a class derived from a requirement class has a further base class, then the RequirementReader shall report an error naming the class and the further base.

## V-8: a version with another subject
`subject = Lamp` in a version of a requirement on `Clock` is ignored.

### REQ-DGN-011 (Two different subjects)
- Today: If a requirement class names a subject and the parameter of its constraint has another type, then the SnakeOILSystem shall report an error naming both.
- Proposed: If a requirement class names a subject and the parameter of its constraint, its own or that of its base, has another type, then the SnakeOILSystem shall report an error naming both.

### REQ-RQR-048 (Two subjects)
- Today: If the subject assignment and the constraint parameter of a requirement class name different types, then the RequirementReader shall report an error naming both.
- Proposed: If the subject assignment of a requirement class names another type than its constraint parameter or than the subject of its base, then the RequirementReader shall report an error naming both.

## V-9: a name given twice
`x = 1.0` and `x = 2.0` in one class write two attributes `x`.

### REQ-DGN-025 (Value given twice), new, group "Value mistakes"
- Proposed: If a requirement class gives a value twice, then the SnakeOILSystem shall report an error naming the value and the line of the second one.

### REQ-RQR-060 (Value given twice), new, group "Value problems"
- Proposed: If a requirement class gives a value twice, then the RequirementReader shall report an error naming the value and the line of the second one.

**Two definitions of one name** (two requirements, or a requirement function and a part): the report lists this as a gap. It is a defect: REQ-SWR-015 (approved) says "If two definitions of the package [...] get the same SysML name, then the StructureWriter shall report an error naming both". The check in `writer/structure.py` does not look at requirement definitions.

## V-10: extras on a requirement function
`@requirement(id="R2", foo=1)`, a second `@requirement`, `@unsafe`, `@abstract` or `@staticmethod` beside the mark are ignored.

### REQ-RQR-031 (Extra decorator on a requirement)
- Today: If a requirement class has a decorator besides its requirement decorator, then the RequirementReader shall report an error naming the class and the decorator at the decorator's line. `abstract`, `private` and `public` are reported by the structure reader and not twice.
- Proposed: If a requirement class or requirement function has a decorator besides its requirement decorator, then the RequirementReader shall report an error naming the class or function and the decorator at the decorator's line. `abstract`, `private` and `public` on a class are reported by the structure reader and not twice.

### REQ-SRD-077 (Misused visibility mark), rationale only
- Added: `private` and `public` on a requirement function are reported by the RequirementReader (REQ-RQR-031), not a second time here.

### REQ-RQR-034 (Extra argument of a requirement decorator), rationale only
- The text already covers functions ("If a requirement decorator has an argument besides `id`").
- Added: This holds for requirement functions too.

### REQ-RQR-029 (Unknown decorator form)
The fix of V-1 already does this for functions; the text still says "class".
- Today: If a class has a decorator that ends in `requirement` after a dot but is not `snakeoil.requirement`, then the RequirementReader shall report an error naming the class, with the two accepted forms, and shall not read the class.
- Proposed: If a class or top-level function has a decorator that ends in `requirement` after a dot but is not `snakeoil.requirement`, then the RequirementReader shall report an error naming it, with the two accepted forms, and shall not read it.

## V-11: a misspelt value in a version
`longets = 5.0` over `longest` becomes a new value and the old limit stays. A **warning** (decided by maldun, 2026-12-24).

### REQ-DGN-026 (New value in a version), new, group "Value mistakes"
- Proposed: If a version gives a value that no requirement it derives from has, then the SnakeOILSystem shall warn that no constraint uses the value, naming the value and its line.
- Rationale: A version has no constraint of its own (REQ-DGN-019), so such a value is never used; often it is a misspelt name.

### REQ-RQR-061 (New value in a version), new, group "Value problems"
- Proposed: If a version gives a value that no requirement it derives from has, then the RequirementReader shall report a warning that no constraint uses the value, naming the value and its line.

Not covered: an unused value in a requirement that is no version (`limt = 5.0` beside `limit = 4.0`) stays without a message.

## P-15 and P-16: values, rationale only

### REQ-SYN-063 (Constant expression as a value)
- Added: The operators are `+ - * /`, a leading minus, comparisons, `and`, `or` and `not`. Others, such as `2 ** 10`, `7 // 2` and `+5`, are no constant expression (REQ-DGN-022).

### REQ-RQR-056 (Value that is not constant)
- Added: Only the first value problem of a requirement is reported; the next one shows after it is fixed. Nothing is written in the meantime.

## P-6: stage of the pilot checks

### TR-DEM-004 (Pilot checks of the demand forms)
- Today: ... run at stage 3 ...
- Proposed: ... run at stage 4 ... (A-63 moved all pilot steps there). The rows of TC-RQT-008 and TC-WRT-015 in `test-spec.md` say stage 4 as well.

## Checks
| Check | Verifies | Given | Then |
|---|---|---|---|
| TC-DGN-011, extended | REQ-DGN-011, REQ-RQR-048 | also: `subject = Lamp` in a version of a requirement on `Clock`; the same with `subject = Clock` | one error naming `Lamp` and `Clock`; no problem for `Clock` |
| TC-DGN-025, new | REQ-DGN-025, REQ-RQR-060 | `x = 1.0` and `x = 2.0` in one requirement; the same in a version | one error each, naming `x` and the line of the second |
| TC-DGN-026, new | REQ-DGN-026, REQ-RQR-061 | a version with `longets = 5.0` over `longest = 60.0`; one with `longest = 5.0` | exit 0, the result is written, one warning naming `longets` and its line; none for `longest` |
| TC-DGN-027, new | REQ-DGN-027, REQ-RQR-062 | versions `Short(Long, Second)`, with `Second` another requirement, `Short(Long, Part)` and `Short(Long, Undefined)` | one error each, naming `Short` and the further base; nothing is written |
| TC-RQR-029, extended | REQ-RQR-029 | also: `@x.requirement(id="R1")` on a function | one error naming the function, with the two accepted forms |
| TC-RQR-033, extended | REQ-RQR-031 | also: a requirement function with `@unsafe`, `@private`, `@abstract` or a second `@requirement` | one error each, at the line of the extra decorator, naming the function and the decorator |
| TC-RQR-036, extended | REQ-RQR-034 | also: `@requirement(id="R2", foo=1)` on a function | one error naming `foo` |

**One protected test changes.** The counter case of TC-DGN-023 (`test_tc_dgn_023_another_name_is_no_error`) gives the new value `e = 3.0` in a version and expects no message at all. With V-11 it would get the warning. Proposal: the version gives `d = 4.0`, a value of its base. The test still shows that another name than the parameter is no error.

This was tried on a throwaway copy with all rules of this amendment in the code: of the 1471 fast tests only this one contradicts them. The pilot tests were not run on the copy; TC-RQT-008 (`pause`) does not look at warnings of the translator and keeps its result.

The new checks must fail on `277af40` (TR-DEM-003, P-5 of the report). TC-RQR-029 is the exception: V-1 is already fixed there, so it must fail on `7e6107c`.

## On applying (bookkeeping, no decision)
- P-2: `Status: Approved` for the items whose approval is in `review-log.md`: REQ-SRD-128 to 130, REQ-RDR-017 and 018, REQ-WRT-015, REQ-RQW-016 to 024, A-72 and A-73, and the demand test cases. The install script that maldun runs sets it.
- P-3: the fingerprints of the changed and of the listed requirements are recorded again.
- P-9: the 20 demand requirements without a child, and the three new DGN ones, get the line their neighbours have: `Whole-node: needs reader and writer together; decided on the whole translator at integration step 6 of N-0`. `specification.sysml` is generated again.
- New requirements get rationale, parent (DGN: FR-13, NFR-3; RQR: REQ-RDR-009), traceability rows and model links like their neighbours. Binding: the DGN ones fixed, the RQR ones open.

## Not changed
- IF-006, the writer's output for correct models, `stages.yaml`.
- V-2 to V-6 need no text; they go into the fix task.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-24
