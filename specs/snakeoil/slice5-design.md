# Slice 5 design sheet: Flashlight actions (G-MVP.CORE, OC-1 and OC-2 for Flashlight, second half)

Status: draft for the review of maldun, 2026-11-25. Not a requirement document: after approval the forms become requirements (N-1, N-2.1, N-3.1, N-5), scenarios and tests, as in slice 4 (`slice4-design.md`).

## What is left of Flashlight
Source: `third_party/omg-examples/2026-09.1/sysml/src/examples/Flashlight Example/Flashlight Example.sysml` (EPL-2.0, fetched, never committed). Slice 4 covers its structure. Slice 5 covers:

| Construct in the example | Where |
|---|---|
| `action illuminateRegion { ... }` with four nested `action` usages, `in`/`out` features (some untyped: `in onOffCmd;`) | package level |
| `succession flow onOffCmdFlow from sendOnOffCmd.onOffCmd to produceDirectedLight.onOffCmd;` (two of them) | inside the action |
| `perform illuminateRegion.sendOnOffCmd { out onOffCmd = onOffCmdPort.onOffCmd; }` (binding of a parameter to a port feature) | inside `user`, `flashlight`, `reflectingSource` |
| `perform illuminateRegion.onOffCmdFlow;` inside the `interface` body | inside the interface |

## Pilot spike (run 2026-11-25; becomes prototype test PRT-09)
- The unchanged example is accepted by the pilot (release 2026-09.1).
- **Finding:** `action illuminateRegion` written as an `action def` is **rejected** (`Couldn't resolve reference to Feature 'illuminateRegion'`, `Must reference an action`). A `perform` path needs an action **usage** at package level.
- Consequence: deviation D-1 (a top-level class is always a definition) does not work for actions. The language needs a form for a package-level action usage. This is the main design point below.

## The forms (proposal)

```python
from snakeoil import Action, Attribute, Conjugate, In, Out, Param, Part, Port, PortDef, connect, perform, flow


class IlluminateRegion(Action):                   # action def IlluminateRegion { ... }   (point 1)
    class SendOnOffCmd(Action):                   # action sendOnOffCmd { out onOffCmd : OnOffCmd; }
        on_off_cmd: Param[Out, OnOffCmd]

    class ProduceDirectedLight(Action):
        on_off_cmd: In                            # untyped, as in the example (point 3)
        light: Param[Out, Light]

    class ReflectLight(Action):
        light: Param[In, Light]

    on_off_cmd_flow = flow(SendOnOffCmd.on_off_cmd, ProduceDirectedLight.on_off_cmd)
    # succession flow onOffCmdFlow from sendOnOffCmd.onOffCmd to produceDirectedLight.onOffCmd;
    light_flow = flow(ProduceDirectedLight.light, ReflectLight.light)


illuminate_region = IlluminateRegion()            # action illuminateRegion : IlluminateRegion;  (the usage perform needs)


class Context(Part):
    class User(Part):
        on_off_cmd_port: OnOffCmdPort
        perform(illuminate_region.SendOnOffCmd, on_off_cmd=on_off_cmd_port.on_off_cmd)
        # perform illuminateRegion.sendOnOffCmd { out onOffCmd = onOffCmdPort.onOffCmd; }
    ...
    user_to_flashlight = connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port,
                                 perform=illuminate_region.on_off_cmd_flow)
    # interface userToFlashlight connect ... { perform illuminateRegion.onOffCmdFlow; }
```

| Python form | SysML text | Note |
|---|---|---|
| `class X(Action)` at module level | `action def X { ... }` | a definition, like `Part` |
| `x = X()` at module level | `action x : X;` | the usage that `perform` paths start from (point 1) |
| class nested in an action class | `action name { ... }` | like nested part usages (REQ-SYN-015) |
| `name: Param[In or Out, T]` in an action | `in/out name : T;` | like `Port[In/Out, T]` |
| `name = flow(A.p, B.q)` in an action | `succession flow name from a.p to b.q;` | ends are parameters of nested actions, like `connect` (D-6 limit applies) |
| statement `perform(usage.Nested, p=port.feature)` in a part | `perform action.nested { out/in p = port.feature; }` | direction comes from the action's parameter |
| `connect(..., perform=Action.flow)` | `interface ... { perform action.flow; }` | |

## Points for the owner to decide
1. **Package-level action. DECIDED by maldun 2026-11-25: class plus instance (b).** Options were: (a) a module-level `class X(Action)` is an action **usage** (differs from `Part`, where it is a definition: a new deviation D-7); (b) keep it a definition and write the package-level usage as `illuminate_region = IlluminateRegion()` (a second statement, closer to SysML def/usage but more to write); (c) write `action def X` plus a derived usage `action x : X` (valid SysML, not spiked yet, changes the example's text). Recommendation: **(a)**, because the example has no definition and one statement fits the model best.
2. **Names** `Action`, `Param`, `flow`, `perform` (all new library names, exported from `snakeoil`; `perform` clashes with nothing, `flow` could be confused with `Port` flows). Alternatives welcome.
3. **Untyped parameters** (`in onOffCmd;`). **Direction of maldun 2026-11-25: write no type at all** (no deviation D-8). Form: a parameter without a type is a bare direction, `on_off_cmd: In`, written as `in onOffCmd;`; with a type it stays `Param[In, T]`. To settle in T-24 with a spike: whether strict mypy accepts a bare `In` annotation next to `Param[In, T]` (alternative: `Param[In]` with a PEP 696 default type parameter, needs `typing_extensions` on 3.12).
4. **Parameter binding in `perform`** (`out onOffCmd = onOffCmdPort.onOffCmd`): keyword arguments with an attribute path of a port in the same part. Only this form in slice 5; other expressions are an error.
5. **Scope:** only what Flashlight uses. No action bodies, no `if`/`loop`/`fork`, no `first`/`then` successions other than `succession flow` (they come with the Snake and the corpus).
6. D-3 of `docs/deviations.md` ("not yet expressible") is replaced by the new deviation for the action form (class plus instance, D-7) when slice 5 is done.

## Requirements to write (about 22, all `Draft`)
- N-1: `Action`, `Param`, `flow`, `perform` exist and are importable, type-check (REQ-LIB-018 to 021); system level REQ-SYN-017 to 020 (action usage, parameters, succession flow, perform), parent FR-3.
- N-2.1 reader: action usage (REQ-SRD-029), nested action, parameters, `flow`, `perform` in a part, `perform` in `connect`; problems: unknown action or parameter, wrong direction, non-parameter end in `flow`, malformed `perform`, binding to something that is not a port feature.
- N-3.1 writer: action usage with members, parameters, succession flow, perform with binding, perform in an interface body, layout, name collisions across action levels, order of definitions (the action before the parts that perform it is not required in SysML, but fixed for readable output).
- System: REQ-STR-016 to 019 (translate the actions), REQ-REF-004 (full Flashlight: structure and actions, stage 4 check on the real port).
- Checks: scenarios for each, a look-alike example in `examples/` (original, a lamp with switch and bulb performing a small action), the Flashlight port in `third_party/omg-ports/flashlight.pyoil`.

## Tasks (sketch, to be fixed in `plan.md`)
| Task | Delivers | Demonstrator after the task |
|---|---|---|
| T-24 | Library names, look-alike example | the example passes ruff and strict mypy (OC-2) |
| T-25 | Reader: action usages, parameters, `flow` | `read_model` shows the action tree |
| T-26 | Reader: `perform` in parts and interfaces, problems | the look-alike is read with no problem |
| T-27 | Writer for all of it | the hand-made model is written equal to the golden file |
| T-28 | Translate, Flashlight port, pilot check, deviations D-7, D-8 | **slice 5 complete**: the whole Flashlight example translates into SysML the real pilot accepts (OC-1) |

## Next steps after your answers
Write the requirements and scenarios in small review batches (5 to 7 items), stage the protected checks and test requirements (TR-SL5) for you to install, red tests, `plan-baseline-slice5`, then tasks T-24 to T-28.

## Spike of the decided form (2026-11-25, done)
The def-plus-usage SysML text (`action def IlluminateRegion {...}` with `action illuminateRegion : IlluminateRegion;`, `perform` paths through the usage, `succession flow` inside the definition, untyped `in onOffCmd;`) is **ACCEPTED** by the pilot (release 2026-09.1). So decision 1 and the untyped parameters work in SysML; the open spike is only the Python side of the bare `In` annotation (T-24).

## T-24 spike result (2026-11-27) and decision of maldun
- Strict mypy accepts a bare `In`/`Out` annotation next to `Param[In, T]`, and accepts a port name (annotation only) in a `perform` binding.
- Ruff rejects the port name in a binding: `F821 Undefined name` (the name has no value in the class body).
- **Decision (maldun): option 1.** Each binding that uses a port of the same part carries `# noqa: F821`. Not chosen: performs outside the nested class (changes REQ-SRD-034) and ports with a value (changes the reader). To record as deviation D-8 in `docs/deviations.md` at T-28, and to mention in TR-SL5-003 (staged): the style check of the example runs with the project rules, the noqa comments are part of the example.
