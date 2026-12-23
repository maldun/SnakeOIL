import Lean
/- Throwaway. Reads compiled files as data, runs nothing from them.
   usage: lean --run Judge.lean <Type> <claim>...   (LEAN_PATH: folder of Model.olean, Proof.olean) -/
open Lean
def allowed : List Name := [``propext, ``Classical.choice, ``Quot.sound]
partial def walk (env : Environment) (n : Name) : StateM (NameSet × List Name) Unit := do
  if (← get).1.contains n then return
  modify fun (s, a) => (s.insert n, a)
  match env.find? n with
  | none => modify fun (s, a) => (s, n :: a)
  | some c =>
    if c matches .axiomInfo _ then modify fun (s, a) => (s, n :: a)
    if c.isUnsafe || c.isPartial then modify fun (s, a) => (s, n :: a)
    for m in c.type.getUsedConstants do walk env m
    if let some v := c.value? (allowOpaque := true) then for m in v.getUsedConstants do walk env m
    if let .inductInfo i := c then for m in i.ctors do walk env m
def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Model}, {module := `Proof}] {} (loadExts := false)
  let home (n : Name) := (env.getModuleIdxFor? n).map (env.header.moduleNames[·]!)
  let ty := args.head!.toName
  let mut bad : UInt32 := 0
  for c in args.tail! do
    let thm := ty ++ c.toName
    let claim := ty ++ `Claim ++ c.toName
    let verdict : String ← do
      match env.find? thm with
      | none => pure "NO PROOF"
      | some (.thmInfo t) =>
        if home claim != some `Model then pure "claim is not the generated one"
        else if t.type != .const claim [] then pure "proves something else"
        else
          let (_, (_, used)) := (walk env thm).run ({}, [])
          let extra := used.filter (!allowed.contains ·)
          if extra.isEmpty then pure "PROVED" else pure s!"takes for granted: {extra}"
      | some _ => pure "is not a theorem"
    if verdict != "PROVED" then bad := 1
    IO.println s!"{c}: {verdict}"
  return bad
