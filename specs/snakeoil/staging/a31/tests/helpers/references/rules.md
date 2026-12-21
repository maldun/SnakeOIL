<!-- Input of the author of the reference files (A-31), kept as a record. -->
# The Python dialect: what a model file means

A `.pyoil` file in `inputs/` is a SysML v2 model written in Python. It is read, never run.
For each file, write by hand the SysML v2 textual model that it means: `out/<same name>.sysml`.
The order of elements does not matter, except where SysML makes it matter.

## Names
- One package per file, named after the file in upper camel case (`my_file` -> `MyFile`).
- Class names are kept. Members and usages are lower camel case (`glow_port` -> `glowPort`,
  `gear_setting` -> `gearSetting`, `Comment1 = comment(...)` keeps `Comment1`, an alias keeps
  its name). A usage named after a class starts with a small letter (`Person` -> `person`,
  `SafetyCase` -> `safetyCase`).
- Every package has `private import ScalarValues::*;`. `int`, `float`, `bool`, `str` are
  `Integer`, `Real`, `Boolean`, `String`.

## Documentation, imports, aliases, comments
- A docstring is the `doc` of its element; the module docstring that of the package. Keep
  the words exactly.
- `from snakeoil.lib.isq import X` imports `ISQ::X`, privately; `public_import(X)` makes that
  import public. `from snakeoil.lib import isq` imports nothing.
- `B = A` or `B = isq.X` is an alias (`isq.X` is `ISQ::X`). `doc(text, about=B)` is the
  documentation of the alias itself.
- `name = comment(text)` is a named comment of the package; `comment(text, about=X)` an
  unnamed comment about X.
- `@private` / `@public` set the visibility of a definition.

## Structure
- `class X(Part)` is a part definition, `class X(Attribute)` an attribute definition,
  `class X(PortDef)` a port definition. Further bases are specializations; `@abstract` makes
  the definition abstract.
- A member `x: SomePart` is a part usage, `x: attribute[T]` an attribute, `x: Ref[P]` a
  reference part, `x: Conjugate[P]` a port typed by the conjugate of P, `x: P` with P a port
  definition a port.
- `Port[Out, T]` in a port definition is an `out` feature of type T (`In` likewise).
- A class nested in a part is a part usage of that part, without a type of its own, holding
  the nested members.
- `Many[P]` is `P [*]`, `Many[P, Literal[4]]` is `[4]`, `Many[P, Literal[4], Literal[6]]` is
  `[4..6]`. `= subsets("x")` subsets x; `= redefines(C.x)` redefines x.
- `name = connect(A.p, B.q)` is an interface usage of that name between the ports p and q of
  the nested parts A and B. `perform=u.f` means the interface also performs the flow f of the
  action usage u.

## Actions
- `class X(Action)` is an action definition; a nested action class is an action of it, named
  as above. `u = X()` is an action usage typed by X.
- `x: Param[In, T]` / `Param[Out, T]` is a parameter of type T; `x: In` / `Out` one without type.
- `name = flow(A.x, B.y)` is a succession flow of that name from parameter x of A to y of B.
- In a part, `perform(u.A, p=port.f)` performs the action A of the usage u; `p=port.f` binds
  its parameter p (with the direction of p) to the feature f of the port of that part.

## Requirements and derivation (RequirementDerivation library of the standard)
- `class X(Requirement)` is a requirement definition.
- `class D(Derivation)` with `a: Original[R]`, `b: Derived[S]` is a derivation connection
  definition with an original end a of type R and derived ends of type S.
- `x = T(a=A())` at module level is a part usage x of type T with a nested part usage a of
  type A.
- `@usage class C(Part)` is not a definition: it is one part usage without a type. In it,
  `x = ref(x)` redefines x as a reference (`ref :>> x`), `n = satisfy(R, by="a.b")` is a
  satisfy requirement usage n of type R satisfied by the feature a.b, and `D(a=m, b=n)` is a
  derivation connection typed by D whose ends a, b reference those usages.
- A file with derivations imports `RequirementDerivation::*` privately.
