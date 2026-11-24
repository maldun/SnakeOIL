# Deviations of the Python dialect from the OMG SysML v2 examples

Needed for OC-2 (every example construct is either expressible or on this list). Status: slice 4 (structure half of Flashlight). Owner: maldun.

| ID | Example text | What the language does instead | Why |
|---|---|---|---|
| D-1 | `part context { ... }` at package level (a usage with its own members) | `class Context(Part)` is written as a part definition (`part def Context`) | a top-level class is always a part definition; the usage form exists only nested inside a part |
| D-2 | camel-case names (`onOffCmdPort`) | snake-case names (`on_off_cmd_port`), written back in camel case (REQ-SWR-014) | style rules of the host language (ruff, mypy) |
| D-3 | `action`, `perform`, `succession flow` | not yet expressible | planned for slice 5, not dropped |
| D-4 | spaces in names (`package 'Flashlight Example'`) | the package name comes from the file name (`flashlight_structure` gives `FlashlightStructure`) | a Python module name has no spaces |
| D-5 | `connect` ends written as paths (`user.onOffCmdPort`) | `connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)` with the nested classes | `Conjugate[P]` and `connect(...)` are the forms mypy accepts (`~P` is rejected) |
| D-6 | a path through nested parts as an interface end (`user.arm.port`) | only a direct nested part and its port: `connect(A.p, B.q)`; a deeper path is an error | limit of slice 4 (REQ-SRD-020); planned if a corpus example needs it |
