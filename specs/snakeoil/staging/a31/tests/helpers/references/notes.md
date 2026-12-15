# Notes on the reference files

All ten files were accepted by the pilot on the first try. The pilot rejected no first intention.
Acceptance shows that a file is well formed, not that it means what the input means. The
points below are choices made by reading.

## All files
- Module and class docstrings are unnamed `doc` elements. The words and the paragraph break
  are kept. The `*` prefixes and the indentation are comment layout, not part of the text.
- The SPDX line is a Python comment, so it is not modelled.
- `private import ScalarValues::*;` is in every file, also where no scalar type is used.
- `from snakeoil.lib import isq` imports nothing. `isq.X` is written as `ISQ::X`.

## corpus_comments
- `comment(..., about=Car)`, where Car is an alias: written as `comment` in the body of the
  alias, so it annotates the alias membership. `comment about Car` was not used, because by
  the KerML name resolution rules a reference to an alias name gives the aliased element
  (Automobile). That reading was not tested against the pilot. The form used is that of
  training lesson 01.
- The module docstring is a `doc` of the package.

## corpus_derivation
- `#derivation`, `#original` and `#derive` follow the OMG RequirementDerivationExample.
  The end names are the member names of the class (`stop`, `force`, `response`).
- The derivation connection in `safetyCase` is unnamed, as the input gives no name.
- `by="vehicle"`, `"vehicle.brakes"` and `"vehicle.controller"` are resolved inside
  `safetyCase`, so they reach the redefining `ref :>> vehicle`.
- `vehicle = ref(vehicle)` is `ref :>> vehicle;`. rules.md says "as a reference"; it is not
  written as `ref part`.
- `brakes=Brakes()` and `controller=Controller()` are nested part usages of `vehicle`.
- The OMG example ends two derived ends on the same requirement. The input does not, so the
  three ends reference three different usages.

## corpus_documentation
- The alias documentation is a `doc` in the body of the alias.
- The documentation of Automobile has no name (the training lesson names it `Document1`; the
  input gives no name).

## corpus_generalization
- All specializations are written `:>`. `Ref[Person]` is `ref part`.

## corpus_packages
- `from snakeoil.lib.isq import TorqueValue` followed by `public_import(TorqueValue)` is one
  `public import ISQ::TorqueValue;`, not a private and a public import.
- The aliases have no visibility keyword (none is stated).

## corpus_parts
- `status: attribute[VehicleStatus]` is an attribute typed by the attribute definition.

## corpus_redefinition
- The redefining members are named and keep the multiplicity of the input. `redefines(C.x)`
  is written `:>> x`, unqualified, since x is inherited.
- "(deviation D-11)" is part of the docstring and is kept.

## corpus_subsetting
- `subsets` is written `:>`.
- `Many[VehiclePart]` is `[*]`. The members without a multiplicity have none stated.

## lamp_actions
- `Port[Out, Request]` is `out request : Request;` (a directed reference usage), as in the
  OMG Flashlight example. It is not written as `out attribute`.
- "a nested action class is an action of it, named as above" is read as an untyped action
  usage `press`, `radiate`, `receive` inside `action def Illuminate`.
- `perform(illuminate.Press, ...)` is `perform illuminate.press { ... }`. The bindings carry
  the direction of the parameter (`out`, `in`).
- `flow(...)` is `succession flow <name> from a.x to b.y;`.
- `connect(..., perform=illuminate.request_flow)` is an `interface` with
  `perform illuminate.requestFlow;` in its body.
- The interface usages have no type (no interface definition is stated).
- `Room` is a part definition; `Person`, `Lamp` and `Wall` are untyped part usages
  `person`, `lamp`, `wall`. No usage of `Room` is created.

## lamp_structure
- As lamp_actions, without the actions. Only one interface is stated (person to lamp).
  `lamp.glowPort` and `wall.glowPort` are not connected, and no connection was added.

## Open in rules.md
- rules.md does not say how to annotate an alias with `comment(about=...)` (see
  corpus_comments). It does cover `doc(about=...)`.
- rules.md does not say whether the parameter and port features are attributes or references
  (see lamp_actions).
