import Lean
/- Prints the names of all theorems and definitions of Mathlib: `lake env lean --run names.lean` in its folder. -/
open Lean
def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Mathlib}] {}
  let out ← IO.getStdout
  for (n, c) in env.constants.map₁.toList do
    if n.isInternal || n.hasMacroScopes then continue
    match c with
    | .thmInfo _ => out.putStrLn s!"T {n}"
    | .defnInfo _ => out.putStrLn s!"D {n}"
    | _ => pure ()
