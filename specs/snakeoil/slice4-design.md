# Slice 4 design sheet: Flashlight structure (G-MVP.CORE, OC-1 and OC-2 for Flashlight, first half)

Status: draft for the owner's review, 2026-11-19. Not a requirement document: after approval the forms become requirements (N-1, N-2.1, N-3.1, N-5), scenarios and tests.

## Decisions already made (owner, 2026-11-19)
- Flashlight first, in G-MVP.CORE. The six further OMG examples are the subgoal G-MVP.CORPUS (agreement to be confirmed).
- Flashlight is cut in two: slice 4 = structure (this sheet), slice 5 = actions (`action`, `perform`, `succession flow`). The Snake model and state machines move behind them.
- Ports stay the same structure; items without a natural Python form go on a documented deviation list.
- The port of Flashlight stays in `third_party/` (EPL-2.0, never committed). The protected fast tests use an original look-alike (`examples/lamp_structure.pyoil`: a lamp, a switch and a bulb with the same constructs). The real pilot run of the Flashlight port is a stage 4 check that skips when the example is not fetched.
- Part usages without their own type are written as classes nested in a part class.

## Pilot spike (prototype test PRT-07, run 2026-11-19)
The structure half of Flashlight as SysML text (attribute defs, port defs with `out` features, nested part usages, conjugated ports `~`, an `interface ... connect ... to ...`) is accepted by the pilot (release 2026-09.1): `snakeoil.refcheck check` gives ACCEPTED. File: scratchpad `flash_structure.sysml`.

## The forms (proposal)

```python
from snakeoil import Attribute, Conjugate, Part, PortDef, Port, Out, connect


class OnOffCmd(Attribute): ...          # attribute def OnOffCmd;
class Light(Attribute): ...             # attribute def Light;


class OnOffCmdPort(PortDef):            # port def OnOffCmdPort { out onOffCmd : OnOffCmd; }
    on_off_cmd: Port[Out, OnOffCmd]


class LightPort(PortDef):
    light: Port[Out, Light]


class Context(Part):                    # part def Context { ... }   (deviation D-1, see below)
    class User(Part):                   # part user { ... }          nested class = part usage
        on_off_cmd_port: OnOffCmdPort   # port onOffCmdPort : OnOffCmdPort;

    class Flashlight(Part):
        on_off_cmd_port: Conjugate[OnOffCmdPort]   # port onOffCmdPort : ~OnOffCmdPort;
        light_port: LightPort

    class ReflectingSource(Part):
        light_port: Conjugate[LightPort]

    user_to_flashlight = connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)
    # interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort;
```

| Python form | SysML text | Note |
|---|---|---|
| `class X(Attribute)` | `attribute def X;` | no features in this slice |
| `class X(PortDef)` with `name: Port[In or Out, T]` | `port def X { in/out name : T; }` | the same `Port[...]` as in a part |
| `name: SomePortDef` in a part | `port name : SomePortDef;` | a port typed by a port def |
| `name: Conjugate[SomePortDef]` | `port name : ~SomePortDef;` | conjugated port |
| class nested in a part class | `part name { ... }` (usage with its own members) | usage name = the class name in lower camel case (`ReflectingSource` gives `reflectingSource`) |
| `name = connect(A.p, B.q)` in a part | `interface name connect a.p to b.q;` | ends are ports of nested parts of that part |

## Deviations (start of the documented list, needed for OC-2)
| ID | Example | What the language does instead | Why |
|---|---|---|---|
| D-1 | `part context { ... }` at package level (a usage with its own members) | `class Context(Part)` is a part definition | a top-level class is always a part def in the language; the usage form exists only inside a part |
| D-2 | names in camel case (`onOffCmdPort`) | Python names in snake case (`on_off_cmd_port`), written back in camel case (REQ-SWR-014) | style check of the host language |
| D-3 | `perform`, `action`, `succession flow` | slice 5 | planned, not dropped |

## Requirements to write (about 22, all `Draft`)
- N-1 (library, `Level: low`): `Attribute`, `PortDef`, `Conjugate`, `connect` exist and are importable (REQ-LIB-013 to 016).
- N-2.1 (structure reader): attribute def (REQ-SRD-014), port def with features (015), port typed by a port def (016), conjugated port (017), nested part usage (018), interface connect (019); problems: unknown or non-port end in `connect` (020), `Conjugate` of something that is not a port def (021), an unsupported member in a port def or attribute def (022).
- N-3.1 (structure writer): attribute def (REQ-SWR-016), port def with in/out features (017), typed and conjugated ports (018), nested part usage with its members (019), interface connect (020), layout of nesting (021), name collisions across nesting levels (022).
- N-5 / system: REQ-REF-004 (Flashlight acceptance) is unchanged and checked at the end; a new system requirement REQ-SYN-012 states the structure forms of this slice (parent FR-3).
- Checks: scenarios for each, a Flashlight look-alike worked example, and a stage 4 check TC-REF-004 on the real port.

## Tasks (sketch, to be fixed in `plan.md`)
| Task | Delivers | Demonstrator after the task |
|---|---|---|
| T-19 | Library names (`Attribute`, `PortDef`, `Conjugate`, `connect`) and the look-alike example in `examples/` | the example imports and passes ruff and mypy (OC-2) |
| T-20 | Reader: attribute defs, port defs, typed and conjugated ports | translate shows port defs in the model |
| T-21 | Reader: nested part usages and `connect`, problems | the look-alike reads with no problem |
| T-22 | Writer for all of it | the look-alike translates; pilot accepts (stage 3) |
| T-23 | Flashlight port in `third_party/`, stage 4 check, deviation list as a document | Flashlight structure half accepted by the pilot |

## Open points for the owner
1. Are the forms above right (in particular `Conjugate[...]` and `connect(...)`, and D-1)?
2. Slice and task numbering: the earlier plan called state machines "slice 4"; this sheet renames: slice 4 = Flashlight structure, slice 5 = Flashlight actions, slice 6 = Snake. OK?
3. Agreement of G-MVP.CORPUS (the GL4 error of `goal_check` stays until you confirm it).
