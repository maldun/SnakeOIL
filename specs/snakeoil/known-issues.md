# Known issues: SnakeOIL

Defects and gaps that a Verify found and that are left for later, so that they are recorded. They are fixed later, together, in a goal of their own. An entry is not signed when it is written: whether a goal may close with it is decided in that goal's verification report ("verified with accepted deviations"). An entry is signed when it is fixed. A security, safety, legal or data protection issue does not go here.
Layout adapted from the template `dev-workflow/assets/deferred.md`: that file holds deferred requirements (TD-nn); this one holds defects of code or tests against requirements that stay as they are.

Each entry names the finding it comes from. When it is fixed, the entry stays, with `Status: done`, the commit, and maldun's signature under `Fixed, checked by:`. A requirement is not relaxed by an entry here: the code still has to meet it, and the goal that fixes it starts with a red regression test.

Goal that will take these entries: not stated yet (maldun's choice; proposal: one goal `G-KNOWN-ISSUES` per batch, started from this list).

## KI-01 – Two classes of the same name below one renaming class (F-17)
- Found in: sixth run of the Verify of G-REDEFINE (`6852449`), `verification-report-g-redefine.md`, F-17
- Requirement: REQ-SWR-043 (A-99: "except the declaration the mark leads to")
- Severity: major (wrong output with exit code 0)
- Shape: two different classes named `Car` in two files (`cars.Car`, and `trucks.Car` below `Truck`) both reach `X(Truck, Car)`, which renamed `Car.engine`; a mark `redefines(Car.engine)` in `Z(X, Van)` is written `redefines engine`. If the other `engine` is an attribute the pilot rejects the text; if it is a part the pilot accepts it, and it redefines `trucks::Car::engine`, the wrong member.
- Cause: `_renamed_from` and `_class_of_mark` keep only the name of the class, and `_hands_down` filters with `c.name not in renamed`. T-95 reads the class back from the written text instead of keeping it on the usage, as the A-99 task asked.
- Regression: no (`3b4fb2e` writes the same text).
- Reach: no `.pyoil` file of the repository has this shape.
- Fix (proposal): keep the class itself next to `redefines`, set in `resolve_marks`, and compare classes by identity.
- Status: open
- Fixed in: 

Fixed, checked by:
Date:

## KI-02 – Changed output of a declaration below a class that renamed one member (F-18)
- Found in: sixth run of the Verify of G-REDEFINE (`6852449`), F-18
- Requirement: REQ-SRD-138, REQ-SWR-072
- Severity: low (a side effect that A-99 does not state; the pilot accepts both texts)
- Shape: `N(X)` declares `engine` again below `X(Truck, Car)`, which renamed `Car.engine`. Before T-95 it was written `part :>> Car::engine, Truck::engine : F;`; now it is `part :>> engine : F;`, which resolves to `Truck::engine`. No test pins either form.
- To decide: is the new text the intended reading (then a note in A-99 and a test), or does the old form stay (then a fix)?
- Status: open
- Fixed in: 

Fixed, checked by:
Date:

## KI-03 – Missing checks of A-99 (F-19)
- Found in: sixth run of the Verify of G-REDEFINE (`6852449`), F-19
- Requirement: REQ-SWR-043; TC-STR-051 (protected)
- Severity: low (gap in the checks, not a defect of the code)
- Gap:
  - The signed A-99 promises TC-STR-051 with `Truck.engine` both as an attribute and as a part, with a check of the resolved member. The installed test has the attribute only and checks no resolved member.
  - No unit test has two marks in one class in both body orders. The T-95 log says that order cannot be written, but it can; both orders give the right text.
- Fix (proposal): the part variant of TC-STR-051, staged for maldun's install; one unit test for the two orders.
- Status: open
- Fixed in: 

Fixed, checked by:
Date:

## KI-04 – Requirements of G-REDEFINE without a place in the node tree (F-6)
- Found in: first run of the Verify of G-REDEFINE (`65e5353`), `verification-report-g-redefine.md`, F-6; still there on 2026-12-29
- Requirement: REQ-STR-048 to 050, REQ-DGN-052 to 055 (N-0); REQ-SRD-138 (N-2.1), REQ-SWR-072 (N-3.1)
- Severity: low (records, no defect of the code)
- Gap: `decomp_check.py --record specs/snakeoil/decomposition.yaml` gives 9 errors for these requirements:
  - The seven of N-0 are neither refined in a child of N-0 nor marked `Whole-node: <reason>`.
  - REQ-SRD-138 and REQ-SWR-072 name `REQ-STR-048` as their parent, which is two levels up; the check wants a parent in N-2 or N-3.
  - G-IMPORT.PAIR has open errors of the same kind (F-7 of its report).
- Fix (proposal): per requirement, either a refinement one level down (a requirement in N-2 or N-3 that refines it, and the parents of SRD-138 and SWR-072 moved to it), or a `Whole-node` line with a reason, decided by an integration step in `decomposition.yaml` (protected: staged for maldun's install).
- Status: open
- Fixed in: 

Fixed, checked by:
Date:
