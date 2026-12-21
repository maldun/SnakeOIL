# A-26: proposed wording of requirements (for maldun to decide; nothing here is applied)

Status: Approved

From `verification-report-a24-a25.md` F-7 (1), (3) and the new behavior of F-2 to F-5 of A-26. The items below are all `Draft` today, so a changed Text needs no new review of an approved item, but each change is yours to accept. Definitions move from the Rationale into the Text; the Rationale keeps the history.

## Changed Texts
- **REQ-SRD-109**: "If a class read by the StructureReader has a decorator that is not defined for its kind, then ... error naming class and decorator at the decorator's line. Defined are: for a part class `abstract`, `private`, `public`; for an attribute and a port definition `private`, `public`; for a usage context `usage`; for any other class none. The forms `snakeoil.<mark>` of these marks count as the marks (REQ-SRD-119); any other dotted name is not defined."
- **REQ-SRD-116**: "... holds a statement other than `initial = True`, `initial = False` (annotated `bool` or not annotated, once), a class, a method, a string, `pass` or `...` ..." (the code also reports a repeated or mis-annotated `initial`, F-3).
- **REQ-SRD-117**: add to the Text: "The visibility marks and `abstract` on such a class have the error of REQ-SRD-061 or REQ-SRD-077, not a second one."
- **REQ-SRD-118**: add to the Text: "A transition method defines `transition` and `staticmethod`; an entry or exit method defines `on_entry`, `on_exit` and `staticmethod`."
- **REQ-SRD-119**: add to the Text: "Only the module name `snakeoil` counts; the method marks `port`, `transition`, `on_entry` and `on_exit` have no attribute form, and the message for them says to write the mark without the module."
- **REQ-RQR-018**: Text "... shall report a warning ..." stays for a class without any constraint; add "A misspelled or annotated constraint line is an error (REQ-RQR-030)."
- **REQ-RQR-030**: add to the Text: "An annotated `constraint: T = ...` is such a statement and gives one error that names the class and says to write the constraint without an annotation; the warning of REQ-RQR-018 does not repeat it."
- **REQ-RQR-031**: add to the Text: "`abstract`, `private` and `public` are reported by the structure reader and not twice."

## New requirements (Draft, to be written once you accept the wording)
- **REQ-SRD-120 (N-2.1, N-2.3)**: If a class or method has type parameters, or a class names the same base twice, or a part member `Port[...]` has a value, or a state sets `initial` more than once or annotated other than `bool`, or a machine has a second `subject`, or `@on_entry`/`@on_exit` has arguments, or a guard or entry action has a default, an extra parameter or an annotation that is not the subject (`bool` as return), then the reader shall report an error naming it. (F-3.) Probably better split by node: N-2.1 first four, N-2.3 the rest.
- **REQ-SRD-121 (N-2.1)**: If an assignment in a part class has a target that is not a plain name, then the StructureReader shall report an error naming the target. (F-2b.)
- **REQ-RQR-034 (N-2.2)**: If a requirement decorator has an argument besides `id`, then the RequirementReader shall report an error naming the argument. (F-2a.)
- **REQ-SRD-110** (existing) gets in its Text: "the message names the class keyword for every class kind" (F-5).

## Decision of yours
- **REQ-RQR-033** (late string in a requirement class is a warning) is the agent's addition, not your decision. Keep it as a warning, make it an error (as REQ-RQR-030), or drop it.
