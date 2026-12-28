# Deviations of the Python dialect from the OMG SysML v2 examples

Needed for OC-2 (every example construct is either expressible or on this list). Status: slice 7 (corpus structure forms). Owner: maldun.

| ID | Example text | What the language does instead | Why |
|---|---|---|---|
| D-1 | (removed by A-29: `@usage class Context(Part)` is written `part context { ... }`, as in the original) | | |
| D-2 | (removed by A-57: names are written as they are; the comparison with the originals converts them, REQ-CHK-017) | | |
| D-3 | (replaced by D-7, D-8 and D-9 in slice 5) | | |
| D-4 | spaces in names (`package 'Flashlight Example'`) | the package name comes from the file name (`flashlight_structure` gives `package flashlight_structure`) | a Python module name has no spaces |
| D-5 | `connect` ends written as paths (`user.onOffCmdPort`) | `connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)` with the nested classes | `Conjugate[P]` and `connect(...)` are the forms mypy accepts (`~P` is rejected) |
| D-6 | a path through nested parts as an interface end (`user.arm.port`) | only a direct nested part or part member and its port: `connect(A.p, b.q)`; a deeper path is an error | limit of REQ-SRD-020 (A-79); planned if a corpus example needs it |
| D-7 | `action illuminateRegion { ... }` at package level (an action usage with its own members) | `class IlluminateRegion(Action)` is written as `action def IlluminateRegion`, and the statement `illuminate_region = IlluminateRegion()` as the usage `action illuminateRegion : IlluminateRegion;` | the pilot rejects `perform` through a definition: the path needs a usage (spike 2026-11-25, PRT-09); the owner chose class plus instance (2026-11-25) |
| D-8 | `out onOffCmd = onOffCmdPort.onOffCmd;` inside `perform` | the keyword binding `perform(u.A, on_off_cmd=on_off_cmd_port.on_off_cmd)  # noqa: F821` | the port name is only annotated in the class body, so ruff reports F821; the comment is part of the form (owner decision 2026-11-27) |
| D-9 | a part writes `perform` before a port it uses (`lightPort` after the perform) | the ports of a part are written before the perform statements that use them; the nested actions of an action are written before the flows that name them (the example writes the flows first; SysML allows that, Python does not: a name is defined before it is used, REQ-SRD-032); action classes come before the parts | a binding needs the port name defined first; elements of a package keep the order of the model file (REQ-SWR-065) |
| D-10 | the methods of a state or a machine (`entry action`, `transition ... if cond`) take the subject as their first parameter | each such method carries `@staticmethod` below its decorator: `@transition(Idle, Running)` then `@staticmethod` then `def begin(g: SnakeGame) -> bool` | strict mypy rejects a method whose first parameter is not `self` ("self parameter missing for a non-static method"); `@staticmethod` is valid Python and passes mypy and ruff (spike in T-29, owner decision 2026-11-28) |
| D-11 | the anonymous redefinition `part redefines cyl[4];` (training 05) and the order of `satisfy` inside a part | a redefinition is a member with a name: `small_cyl: Many[Cylinder, Literal[4]] = redefines(Engine.cyl)` is written `part smallCyl : Cylinder[4] redefines cyl;` (the same name as the redefined member also works, PRT-17) | a Python class member needs a name; decision of maldun 2026-11-28 (the minimal deviation list of OC-1) |
| D-12 | the multiplicity `[2..*]`, a multiplicity on `Ref[...]`, and `subsets` together with `redefines` on one member | not written: `Many[P, Literal[2]]` is `[2]` and `Many[P]` is `[*]`; `Ref` takes no multiplicity; one member subsets or redefines, not both | the Python forms have no spelling that passes strict mypy and ruff for these; found in the slice 7 verification (F-5), decision B5 of maldun (recommendation applied 2026-11-29) |
| D-13 | `public alias Car for Automobile;` (training 01, Package Example) | an alias has no visibility mark: it is written `alias Car for Automobile;`, which means the same because members of a package are public by default | a Python assignment cannot carry a decorator; proposed by the agent 2026-11-29, to be confirmed by maldun |
| D-14 | `part satisfactionContext { ref :>> system; satisfy requirement req1 : Req1 by system.sub1; #derivation connection : D { end r ::> req1; } }` (RequirementDerivationExample) | a class marked `@usage` and derived from Part: `system = ref(system)`, `req1 = satisfy(Req1, by="system.sub1")` (the path is a string, as `subsets("parts")`), and a call `D(r=req1)` (bare for the anonymous connection); keyword arguments of `System(sub1=Subsystem1())` are the nested usages; the import `private import RequirementDerivation::*;` is written by the writer | a Python class body cannot hold these SysML statements; a typed attribute path would need `__getattr__` on `Part` and turn off the attribute check of every model; decided by the agent 2026-12-01 (delegated by maldun), to be confirmed |
| D-15 | a named documentation, `doc Document1 /* ... */` (training 01, Documentation Example) | the documentation of a class is its docstring and has no name: `doc /* ... */` | nothing in the example refers to the name; a form for it is not worth its cost; proposed by the agent 2026-12-05 (A-22) |
| D-16 | the order of declarations, and files without `private import ScalarValues::*;` (training 01 to 05, RequirementDerivationExample) | a type is written before its use (Python), the writer keeps the order of the model file and always writes `private import ScalarValues::*;`, before the other imports | these declarations mean the same in any order; a string as forward reference is not accepted; the added import changes no name of the examples; proposed by the agent 2026-12-05 (A-22) |

## Python forms that are errors, not silent losses

The examples never use these forms. The reader (A-24 to A-27) reports each one as one error that names the class, member or method, because the model has no place for it and dropping it without a message would change the meaning of the file.

| Form | Error | Requirement |
|---|---|---|
| type parameters of a class or method (`class A[T](Part)`, `def p[T](...)`) | one error each | REQ-SRD-120 |
| a base named twice (`class A(Part, Part)`, `class V(Lamp, Lamp)`), a default value on a port member (`x: Port[In, int] = 3`) | one error | REQ-SRD-120 |
| an assignment target that is not a plain name in a part (`x, y = 1, 2`, `self.x = 3`, `d['x'] = 3`) | one error naming the target | REQ-SRD-121 |
| `initial` set twice or annotated other than `bool` in a state | one error naming the state | REQ-SRD-122 |
| a second `subject` in a machine | one error | REQ-SRD-123 |
| arguments of `@on_entry` or `@on_exit` (`@on_entry(1)`, `@on_exit(x=2)`) | one error naming the method | REQ-SRD-124 |
| a guard, constraint, entry or exit action with a default, an extra, keyword-only or positional-only parameter, a parameter annotation other than the subject, or a return annotation other than `bool` (guard, constraint) or `None` (action) | one error naming the method, at its line | REQ-SRD-125, REQ-RQR-035 |
| extra arguments of `@requirement(...)` (anything but `id=`) | one error naming the argument | REQ-RQR-034 |
| a default of a parameter of a `@port` method, a value on a member typed by a port definition or `Conjugate[...]` | one error naming the member or parameter | none yet |
| an integer default, or an integer in a constraint, guard or trigger, beyond -2147483647 to 2147483647 (the OMG pilot cannot read it) | one error at its line | none yet |

## Known issues

- **A module named like a library feature.** The package takes the module name as it is (A-57), so
  `parts.pyoil` gives `package parts`. The probe of A-57 showed that a package name can change how the pilot
  reads a name inside it. Python has the same problem with module names (a module `parts` hides other names
  in the same way), so it is accepted as a known issue, not a rule of the translator. Decided by maldun,
  2026-12-21 (`specs/snakeoil/staging/a57/step2-pilot-finding.md`).
