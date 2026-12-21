# Corpus design sheet: six further OMG examples (G-MVP.CORPUS, OC-1 and OC-2)

Status: draft for the review of maldun, 2026-11-28. Not a requirement document: after the decisions the forms become requirements (N-1, N-2.1, N-3.1, N-5), scenarios and tests, as in slices 4 to 6 (`slice4-design.md`, `slice5-design.md`, `slice6-design.md`). Plan phase of G-MVP.CORPUS started; nothing beyond this sheet exists yet. Open owner step: the agreement to the goal (`goal_check.py` reports GL4 until then).

## The six examples (release 2026-09.1, `third_party/omg-examples/2026-09.1/sysml/src/`)
| Example | Lines | Constructs the translator does not have yet |
|---|---|---|
| training 01 Packages: `Package Example`, `Comment Example`, `Documentation Example` | 3 files, about 10 each | imports with a visibility and a library path (`public import ISQ::TorqueValue;`), `private part def`, `alias X for Y` (with a body), qualified names (`ISQ::TorqueValue`), named comment, `comment about X`, `doc` of a package, a part and an alias |
| training 02 Part Definitions | 20 | an attribute definition with attributes (`attribute def VehicleStatus { attribute gearSetting : Integer; ... }`), a member typed by an attribute definition, `ref part driver : Person` |
| training 03 Generalization | 18 | `abstract part def`, specialization `:>` and `specializes`, several general types |
| training 04 Subsetting | 17 | multiplicity (`[*]`, `[4]`), `subsets` / `:>` on a usage |
| training 05 Redefinition | 25 | `redefines` / `:>>` on a usage, anonymous `part redefines cyl[4]`, multiplicity range `[4..6]` |
| RequirementDerivationExample | 38 | `requirement def Req1;` without constraint, `#derivation connection def` with `#original` / `#derive` ends, `satisfy requirement req1 : Req1 by system.sub1;`, `ref :>> system;`, `end r1 ::> req1;` (reference subsetting), prefix metadata `#...`, a part usage `part system : System { part sub1 ... }` at package level |

What exists already: parts, attribute and port definitions, nested part usages, interfaces, actions, state machines, requirement classes with prose and constraints, library names `Part`, `Attribute`, `PortDef`, `attribute[T]`, `Port[D, T]`.

## Proposed split into slices (each ends in pilot acceptance of its examples)
| Slice | Examples | Content | Size |
|---|---|---|---|
| 7 Structure forms | training 02, 03, 04, 05 | attribute definitions with members, `ref` parts, `abstract`, specialization (also several general types), multiplicity, subsetting, redefinition | about five tasks, the same as slice 5 or 6 |
| 8 Packages | training 01 | imports and visibility, qualified names, `alias`, comments and documentation | about three tasks |
| 9 Requirement derivation | RequirementDerivationExample | requirement definitions without constraint, derivation connection definitions, `satisfy`, package-level part usages, `ref :>>`, `::>`, prefix metadata | about five tasks; the highest risk, the forms are the least Python-like |

The goal file proposed two slices (structure forms 02 to 05; packages and requirement derivation). Three slices keep the risky derivation example apart; the order is by risk the other way round (derivation first would fail early), but slice 7 supplies the part usage forms it needs.

## Forms (proposal, each to be checked by a spike with strict mypy, ruff and the pilot before it becomes a requirement)
```python
class Vehicle(Part):                      # part def Vehicle
    mass: attribute[float]
    status: attribute[VehicleStatus]      # attribute status : VehicleStatus;   (attribute definition with members)
    eng: Engine                           # part eng : Engine;
    driver: Ref[Person]                   # ref part driver : Person;

@abstract                                 # abstract part def Vehicle;  (a class keyword is an error in the reader since slice 4)
class Vehicle(Part): ...
class HumanDrivenPoweredVehicle(HumanDrivenVehicle, PoweredVehicle): ...   # :> a, b   (now an error: "derives from the part")

class Vehicle(Part):
    parts: Many[VehiclePart]              # part parts : VehiclePart[*];
    eng: Engine = subsets(parts)          # part eng : Engine subsets parts;   (name defined before use, see slice 5 D-9)
    wheels: Many[Wheel, 4] = subsets(parts)           # [4]
class SmallVehicle(Vehicle):
    small_eng: SmallEngine = redefines(Vehicle.eng)   # part smallEng : SmallEngine redefines eng;
class SmallEngine(Engine):
    cyl: Many[Cylinder, 4] = redefines(Engine.cyl)    # anonymous in the example: part redefines cyl[4];  Many[Cylinder, 4, 6] is [4..6]

# packages (slice 8)
Car = Automobile                          # alias Car for Automobile;
Torque = isq.TorqueValue                  # alias Torque for ISQ::TorqueValue;   (import form open)
comment("This is a named comment")        # doc strings stay `doc /* */`
```
The documentation form is the class docstring (it is prose today for requirements; for parts it is ignored without a warning).

## Decisions needed from maldun (before requirements are written)
1. **Split.** Three slices as above, or the two slices of the goal file.
2. **Forms.** `subsets(...)` and `redefines(...)` as in the sketch (function calls on the class members, never evaluated), or decorators or class keywords. `abstract` as a decorator. `Many[T, lo, hi]` for multiplicities. `Ref[T]` for reference parts.
3. **Library imports.** How `ISQ::TorqueValue` and `ScalarValues::*` appear in a Python model: a Python import of a module named like the SysML library (`from snakeoil.lib import isq`), a plain import of the real SysML name by a mapping table, or a marker call `sysml_import("ISQ::TorqueValue")`. This is the one the corpus needs and the language has none (the writer always emits `private import ScalarValues::*;`).
4. **Deviations accepted for OC-1.** The goal says "every item that is dropped or simplified is on the deviation list": which constructs of the six examples may be dropped, for example the anonymous `part redefines cyl[4]` written with a name, or the order of `satisfy` inside a part.

## Decisions of maldun, 2026-11-28
1. **Split:** two slices as in the goal file: slice 7 structure forms (training 02 to 05), slice 8 packages and requirement derivation (training 01 and RequirementDerivationExample). The estimate of slice 8 is about eight tasks; the split check of the goal file may suggest a cut again when it is planned.
2. **Forms:** the sketch is accepted, subject to the spike results below (a failing form comes back to maldun).
3. **Library imports:** spike first (three candidates), then maldun decides.
4. **Deviations for OC-1:** not asked yet.

## Spike of the forms (mypy strict, ruff, 2026-11-28, scratchpad)
| Form | Result |
|---|---|
| `status: attribute[VehicleStatus]`, `driver: Ref[Person]`, `@abstract` on a class, `class C(A, B)` for two general types | accepted by strict mypy and ruff |
| `small_eng: SmallEngine = redefines(Vehicle.eng)` and the same member name redefined in a subclass (`cyl: Many[Cylinder] = redefines(Engine.cyl)`) | accepted |
| `eng: Engine = subsets(parts)` with `parts` an annotated member | **rejected**: `parts` is no name in the class body (ruff F821, mypy assignment error). Use the member name as a string: `subsets("parts")` (accepted) |
| `wheels: Many[Wheel, 4]` | **rejected** by mypy (`Invalid type: try using Literal[4]`). Accepted: `Many[Wheel, Literal[4]]` and `Many[Cylinder, Literal[4], Literal[6]]` (variadic generic) |

So the sketch changes in two places: `subsets("parts")` and `Many[T, Literal[4]]` (or a keyword argument `multiplicity=(4, 6)` on `subsets` / `redefines`, which needs no `Literal` import). To decide with the requirements of slice 7.

## Spike of the library imports (2026-11-28, scratchpad, mypy strict, ruff, the real pilot)
Candidates for `ISQ::TorqueValue` in a model; every one was written with a stub module `spike_lib/isq.py` holding `class TorqueValue(Attribute)`.

| Candidate | Python | mypy strict | ruff | Runs | Note |
|---|---|---|---|---|---|
| A module | `from snakeoil.lib import isq` then `isq.TorqueValue`, `Torque = isq.TorqueValue` for an alias | accepted | accepted (import order only) | yes | the reader sees the path `isq.TorqueValue`; the SysML name `ISQ::TorqueValue` needs a table (`isq` is not the camel case of `ISQ`) |
| B from-import | `from snakeoil.lib.isq import TorqueValue` | accepted | accepted | yes | the model writes the plain name, as for the library names today; the import statement gives `private import ISQ::TorqueValue;` and `X as Y` is an alias |
| C marker call | `TorqueValue = sysml_import("ISQ::TorqueValue")` | **rejected**: `Variable ... is not valid as a type` | accepted | yes | no type for `attribute[...]` |
| D open module | module with `__getattr__` returning `Any` | accepted for `attribute[isq_dyn.TorqueValue]` | n/a | yes | names are not checked at all: a typo passes the type check |

The pilot accepts all five SysML shapes needed: `public import ISQ::TorqueValue;`, `private import ISQ::TorqueValue;`, `alias Torque for ISQ::TorqueValue;`, `attribute torque : ISQ::TorqueValue;` and the three OMG files of training 01 as they are (`Package Example`, `Comment Example`, `Documentation Example`: ACCEPTED).

**Recommendation: B, with a small table of library modules** (`snakeoil.lib.isq` gives `ISQ`, `snakeoil.lib.scalar_values` gives `ScalarValues`): a real Python import, typed, checked by mypy and ruff, and the reader only has to read `from snakeoil.lib.<module> import <names>` (the same ast form as today). `import snakeoil.lib.isq as isq` with `isq.TorqueValue` (A) is the same mapping, the qualified form; read both. The stub modules contain only the library names a model needs, added when an example needs them (a generator from the pilot library is a later task); `visibility` (`public import` or `private import`) as a keyword form: `from snakeoil.lib.isq import TorqueValue` is private by default, public by `public_import(TorqueValue)`? (open).

## Decisions of maldun, 2026-11-28 (second round)
1. **Library imports:** both forms, A and B. The reader accepts `from snakeoil.lib.<module> import <names>` and `import snakeoil.lib.<module> as <alias>` with qualified names; one mapping table (`isq` to `ISQ`, `scalar_values` to `ScalarValues`). The public form of an import is settled with the slice 8 requirements.
2. **Multiplicity:** `Many[T, Literal[4]]` and `Many[T, Literal[4], Literal[6]]` for `[4..6]`.
3. **Deviations for OC-1:** minimal list: the anonymous `part redefines cyl[4]` written with a name, and the order of `satisfy` inside a part. Everything else must be translated; a failing form comes back to maldun.
4. **Goal G-MVP.CORPUS:** agreed in principle (two slices, 7 and 8). maldun signs the goal file; until then `goal_check.py` may still report GL4.

## Risks and spikes (T-34 spike first, as in T-24 and T-29)
- mypy: `Vehicle.eng` as an argument of `redefines` (works in slice 5 for flows), multiplicity `Many[T, 4]` as annotation with a value `= subsets(parts)`, overriding a member in a subclass with another type (`mypy: incompatible types in assignment` for a redefinition with a more special type is probably fine, with another multiplicity type it is not).
- ruff: F821 for names not yet defined; the `(a, b)` multiple bases.
- pilot: `part redefines cyl[4]` anonymous, `ref :>> system`, `#derivation connection def`, `satisfy ... by system.sub1` in a part: the OMG file is accepted, the same text from our writer has to be accepted too; write the expected SysML of all six by hand first (prototype tests PRT-13 to PRT-18, run on the real pilot).
- The reader gives an error for a part that derives from another part today (slice 4 F-6); this changes with slice 7 and needs an amendment of REQ-SRD-0xx (frozen? no, only REQ-STR items of G-MVP are frozen).

## Next steps
1. maldun decides points 1 to 4 (a questionnaire) and agrees to the goal (GL4).
2. Prototype tests PRT-13 to PRT-18: the six SysML targets run through the pilot (they are the OMG files themselves; the point is the shape our writer produces), forms spiked in a scratch directory.
3. Requirements (N-1 vocabulary, N-2.1 reader, N-3.1 writer, REQ-STR / REQ-SYN items with parent FR-10), scenarios, test requirements, review in small batches, `plan.md` sections "Slice 7" to "Slice 9", the Python examples `examples/corpus_*.pyoil` (original, the OMG ports stay in `third_party/omg-ports/`), `goal_check.py`.

## Slice 8 design (2026-11-29, decisions of maldun and a spike)
Decisions of maldun, 2026-11-29: (1) **two slices**: slice 8 = training 01 (packages), slice 9 = RequirementDerivationExample; (2) **comments**: a docstring is the `doc` of its package or definition; `comment("text")` and `comment("text", about=X)` are module-level calls, never evaluated, `#` notes stay out of the model; (3) **visibility**: marker `@private` / `@public` on a class, imports private by default, `public_import(Name)` after a from-import makes one public, the default is not written; (4) **alias**: an assignment `Car = Automobile`, `Torque = isq.TorqueValue`; a body comes from `comment`/`doc` calls naming the alias.

Spike (scratchpad `spike8/`, strict mypy and ruff, the real pilot): module docstring, class docstring, `@private` class, `Car = Automobile`, `Torque = isq.TorqueValue`, `Comment1 = comment("...")`, `comment("...", about=Automobile)`, `comment("...", about=Car)`, `public_import(TorqueValue)` and `from snakeoil.lib.isq import TorqueValue`: **all pass strict mypy** (with `MYPYPATH=src`); ruff reports only import order of the stub. The target text (package `doc`, `public import`, `private part def` with `doc`, both aliases, named and `about` comment, alias with a comment body) is **ACCEPTED by the pilot**.

Open points the requirements must settle: the module table (`isq` gives `ISQ`, `scalar_values` gives `ScalarValues`), the stub modules under `snakeoil.lib` (only names an example needs), where the writer puts imports (before definitions, after the fixed `private import ScalarValues::*;`), the order of comments and aliases (source order among definitions), the name of a comment (`Comment1 = comment(...)` takes the variable name), an alias of an unknown name (an error), a `@private` on a non-definition (an error, as `@abstract` since F-5), docstring of a part class (new: today ignored, now written; existing examples and goldens change, so check which goldens contain parts with docstrings first).

## Slice 8 task outline (to be turned into requirements, scenarios and tests)
| Task | Content |
|---|---|
| T-39 | vocabulary: `private`, `public`, `comment`, `public_import`, the `snakeoil.lib` stubs (`isq`, `scalar_values`); spike result above is the proof for the type check |
| T-40 | reader: imports and the mapping table, docstrings, aliases, comments, visibility marks; model v6 fields |
| T-41 | writer: imports, doc, alias with body, comments, visibility; three examples `examples/corpus_packages.pyoil`, `corpus_comments.pyoil`, `corpus_documentation.pyoil` pass the pilot |

## Slice 9 design (2026-12-01): RequirementDerivationExample
Maldun delegated planning, implementation and verification of slice 9 to the agent on 2026-12-01; the forms below are the agent's decisions, logged for review (a form that maldun dislikes is changed by amendment before the checks are installed).

**Target SysML** (`target.sysml` in the spike, ACCEPTED by the real pilot 2026-12-01; the OMG file itself is accepted too): `requirement def Req1;`, `#derivation connection def Req1_Derivation { end #original r1 : Req1; end #derive r1_1 : Req1_1; ... }`, a package-level `part system : System { part sub1 : Subsystem1; part sub2 : Subsystem2; }`, `part satisfactionContext { ref :>> system; satisfy requirement req1 : Req1 by system; satisfy requirement req1_1 : Req1_1 by system.sub1; #derivation connection : Req1_Derivation { end r1 ::> req1; ... } }` and `private import RequirementDerivation::*;`.

**Forms** (spike `spike9/`: strict mypy and ruff pass, the module runs):
```python
class Req1(Requirement): ...                      # requirement def Req1;
class Req1_Derivation(Derivation):                # #derivation connection def Req1_Derivation {
    r1: Original[Req1]                            #     end #original r1 : Req1;
    r1_1: Derived[Req1_1]                         #     end #derive r1_1 : Req1_1; }
system = System(sub1=Subsystem1(), sub2=Subsystem2())   # part system : System { part sub1 : Subsystem1; ... }

@usage                                            # part satisfactionContext { ... }
class SatisfactionContext(Part):
    system = ref(system)                          # ref :>> system;
    req1 = satisfy(Req1, by="system")             # satisfy requirement req1 : Req1 by system;
    req1_1 = satisfy(Req1_1, by="system.sub1")    # ... by system.sub1;
    Req1_Derivation(r1=req1, r1_1=req1_1, r1_2=req1_1)   # #derivation connection : Req1_Derivation { end r1 ::> req1; ... }
    # d = Req1_Derivation(...) names the connection
```
Choices and why: (1) `by` is a string path, as `subsets("parts")` (slice 7): a typed attribute path would need `__getattr__` on `Part`, which turns off the attribute check of every model; (2) keyword arguments of a part call are nested usages (`Part.__init__(**usages: Part)`), as the action usage `x = X()` is a call; (3) `@usage` marks the class as a part usage without a type (the OMG `part satisfactionContext { ... }`), the name is the lower camel case of the class name, as for nested parts; (4) the derivation usage is a call statement inside the context, bare for the anonymous connection, assigned for a named one; its keywords are the ends of the definition, its values the names of `satisfy` members; (5) the import `private import RequirementDerivation::*;` is written by the writer whenever the model has a derivation (a definition or a usage), after `ScalarValues`; the model needs no import statement for it; (6) `Req1_1`-like names stay as written (the project selects no naming rules, so ruff accepts them); (7) a class deriving `Requirement` with no `@requirement` mark and no members except a docstring is an empty requirement definition; the existing `@requirement(id=...)` classes are untouched.
**Not in this slice** (limit stated in the requirements): constraints inside such requirements (`require constraint` stays with `@requirement` classes), `satisfy` inside other parts than a context, derivation connections with a name given by the library (`derivations`), multiple `Original` ends.
**Deviations for OC-1:** none expected; the example translates item by item (the package name and the order are the OMG ones; the blank lines between elements follow the writer layout).

**Tasks** (about five, plan section "Slice 9"): T-44 vocabulary and the examples spike, T-45 reader: requirement and derivation definitions and part usages, T-46 reader: context (ref, satisfy, derivation usage) and problems, T-47 writer, T-48 translate, example, pilot. Split check: five tasks, one risk (the forms) settled by the spike; keep as one slice.
