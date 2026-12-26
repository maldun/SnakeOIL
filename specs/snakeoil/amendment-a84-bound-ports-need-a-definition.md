# Amendment A-84: ports joined by `bind` need the same port definition (proposed)

Sign with: M-x requirement-sign

Status: proposed. Raised by Verify of G-CONNECT.VALUE (F-3 and F-6, 2026-12-26). Direction chosen by maldun in chat, 2026-12-26. Kind: tighten. It replaces maldun's decision of the same day that `Port[...]` and `@port` stay usable as own ends.

## Why
A port can be written in two ways: typed by a definition (`water: WaterPort`), or directly (`r: Port[In, float]`, or a method with `@port`). `bind` checks only the first way.

- `bind(a.r, b.s)` with `Port[In, float]` and `Port[Out, str]` translates without a message, against OC-4.
- SysML has no direct ports. The writer gives each one a definition of its own (`A_r_Port`, `X_own_Port`). The pilot therefore warns even for a correct `bind(own, a.r)`: "Bound features should have conforming types". OC-6 asks for no warning.
- An own `Port[...]` port has no value, so ruff, pyright and ty report its name in `bind` as undefined, against REQ-SYN-074.

Tried on 2026-12-26: `own: Port[In, float] = Port()` passes Python and the four checkers, but the warning of the pilot stays. So a value alone does not solve it.

## Rule
Both ends of a `bind` of ports have the same port definition and the same direction. A direct port has a definition of its own, so it fits only the same port of the same class.

| Example | Result |
|---|---|
| `bind(water, nozzle.water)`, both `Conjugate[WaterPort]` | valid, as today |
| `bind(a.r, b.r)`, `a` and `b` of the same class, `r: Port[In, float]` | valid, as today (pilot: no warning) |
| `bind(a.r, b.q)`, two direct ports, also of the same direction and type | error (pilot: warning) |
| `bind(own, a.r)`, `own` a direct port of the class itself | error: write a port definition |

## Changes of requirements (`requirements.md`, all fixed)

**REQ-SYN-069 – Own port as an end**
- Old: "The SnakeOILSystem shall accept the name of a port member of the same part class as an end of bind."
- New: "The SnakeOILSystem shall accept the name of a port member that is typed by a port definition in the same part class as an end of bind."

**REQ-DGN-034 – Own port without a value**
- Old: "If an end names a port member of the same part class that has no value, then the SnakeOILSystem shall report an error that shows the value to add."
- New: "If an end names an own port that is typed by a port definition and has no value, then the SnakeOILSystem shall report an error that shows the value to add."

**REQ-DGN-036 – Port definitions are unrelated**
- Old: "If the port definitions of the two ends of a bind are unrelated, then the SnakeOILSystem shall report an error naming both definitions."
- New: "If the two ends of a bind are ports without the same port definition, then the SnakeOILSystem shall report an error naming both ends and each port definition that the model names."
- Added to the rationale: a port written `Port[...]` or `@port` has a definition of its own, which belongs to the class that declares the port.

**REQ-DGN-042 – Own port without a definition** (new; group Connection problems, parent HR-008, fixed, verified by TC-CON-026)
- Text: "If an end of bind names an own port that is written with Port or with the port mark, then the SnakeOILSystem shall report an error that says to type the port by a port definition."

REQ-DGN-041 is used on other branches, so 042 is the next free number.

## New scenarios (`test-spec.md`)
**TC-CON-026 – An own port without a definition** (REQ-DGN-042)
- Given: `own: Port[In, float]` and `bind(own, inner.pipe)`; the same with an own `@port` method
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line that names `own` and `PortDef`

**TC-CON-027 – Direct ports of parts inside** (REQ-DGN-036)
- Given: a class `A` with `r: Port[In, float]`, `q: Port[In, float]` and `s: Port[Out, str]`, and two members `a` and `b` of `A`
- When: `bind(a.r, b.r)`, `bind(a.r, b.q)` and `bind(a.r, b.s)` are translated, each in a model of its own
- Then: the first ends with exit code 0 and no message; the two others end with exit code 1, write no output, and report one error naming both ends

## Effect
- **Models:** no `bind` in `examples/` uses a direct port. A direct port that no `bind` names stays as it is, and so does its SysML. `connect` does not change.
- **Protected checks:** no existing acceptance check of G-CONNECT.VALUE uses a direct port as an end. New: the tests of TC-CON-026 and 027, and their entries in `test-requirements.md`.
- **Unit test:** `test_every_kind_of_own_port_is_an_end` (`tests/unit/test_connect_own_ports.py`) expects the opposite for two of its three cases and changes with the code.
- **Code:** `reader/connections.py`. Together with F-1 (same name in two files), because both need to know which definition a port really has.
- **Documents:** `README.md`, the rows of `binding-map.md`, the mirror `specification.sysml`.
- **Comfort:** the short form comes back through the overlay (`ideas/overlay-notes.md`, section "Values and port definitions that the overlay adds"). Until then a person writes the port definition.

## Install
Nothing is installed yet. After signing: a session of Plan (Sonnet) stages the patch, the two tests and the install script in `staging/a84/`; maldun runs the script.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-26
