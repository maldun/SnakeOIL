# Deviations of the Python dialect from the OMG SysML v2 examples

Needed for OC-2 (every example construct is either expressible or on this list). Status: slice 6 (Snake, states). Owner: maldun.

| ID | Example text | What the language does instead | Why |
|---|---|---|---|
| D-1 | `part context { ... }` at package level (a usage with its own members) | `class Context(Part)` is written as a part definition (`part def Context`) | a top-level class is always a part definition; the usage form exists only nested inside a part |
| D-2 | camel-case names (`onOffCmdPort`) | snake-case names (`on_off_cmd_port`), written back in camel case (REQ-SWR-014) | style rules of the host language (ruff, mypy) |
| D-3 | (replaced by D-7, D-8 and D-9 in slice 5) | | |
| D-4 | spaces in names (`package 'Flashlight Example'`) | the package name comes from the file name (`flashlight_structure` gives `FlashlightStructure`) | a Python module name has no spaces |
| D-5 | `connect` ends written as paths (`user.onOffCmdPort`) | `connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)` with the nested classes | `Conjugate[P]` and `connect(...)` are the forms mypy accepts (`~P` is rejected) |
| D-6 | a path through nested parts as an interface end (`user.arm.port`) | only a direct nested part and its port: `connect(A.p, B.q)`; a deeper path is an error | limit of slice 4 (REQ-SRD-020); planned if a corpus example needs it |
| D-7 | `action illuminateRegion { ... }` at package level (an action usage with its own members) | `class IlluminateRegion(Action)` is written as `action def IlluminateRegion`, and the statement `illuminate_region = IlluminateRegion()` as the usage `action illuminateRegion : IlluminateRegion;` | the pilot rejects `perform` through a definition: the path needs a usage (spike 2026-11-25, PRT-09); the owner chose class plus instance (2026-11-25) |
| D-8 | `out onOffCmd = onOffCmdPort.onOffCmd;` inside `perform` | the keyword binding `perform(u.A, on_off_cmd=on_off_cmd_port.on_off_cmd)  # noqa: F821` | the port name is only annotated in the class body, so ruff reports F821; the comment is part of the form (owner decision 2026-11-27) |
| D-9 | a part writes `perform` before a port it uses (`lightPort` after the perform) | the ports of a part are written before the perform statements that use them; the nested actions of an action are written before the flows that name them (the example writes the flows first; SysML allows that, Python does not: a name is defined before it is used, REQ-SRD-032); action classes come before the parts | a binding needs the port name defined first; the writer fixes the order of definitions anyway (REQ-SWR-028) |
| D-10 | the methods of a state or a machine (`entry action`, `transition ... if cond`) take the subject as their first parameter | each such method carries `@staticmethod` below its decorator: `@transition(Idle, Running)` then `@staticmethod` then `def begin(g: SnakeGame) -> bool` | strict mypy rejects a method whose first parameter is not `self` ("self parameter missing for a non-static method"); `@staticmethod` is valid Python and passes mypy and ruff (spike in T-29, owner decision 2026-11-28) |
