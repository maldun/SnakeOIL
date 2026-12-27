import Lean
import Lean.Replay
/- The judge for Lean 4.15, which has no `leanchecker`: it replays the proof in the kernel itself. Reads files as data. -/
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
    if let some v := c.value? then for m in v.getUsedConstants do walk env m
    if let .opaqueInfo o := c then for m in o.value.getUsedConstants do walk env m
def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let base ← importModules #[{module := `Mathlib}, {module := `Model}] {}
  let env ← importModules #[{module := `Mathlib}, {module := `Model}, {module := `Proof}] {}
  let some i := env.header.moduleNames.indexOf? `Proof | throw <| IO.userError "no Proof"
  let d := env.header.moduleData[i]!
  let ok ← try
      discard <| base.replay (Std.HashMap.ofList (d.constNames.zip d.constants).toList)
      pure true
    catch e => IO.println s!"second check failed: {e}"; pure false
  if !ok then return 1
  let ty := args.head!.toName
  for c in args.tail! do
    let claim := ty ++ `Claim ++ c.toName
    let verdict ← match env.find? (ty ++ c.toName) with
      | some (.thmInfo t) =>
        if (base.find? claim).isNone then pure "claim is not the generated one"
        else if t.type != .const claim [] then pure "proves something else"
        else
          let (_, (_, used)) := (walk env (ty ++ c.toName)).run ({}, [])
          let extra := used.filter (!allowed.contains ·)
          pure (if extra.isEmpty then "PROVED" else s!"takes for granted: {extra}")
      | none => pure "NO PROOF"
      | some _ => pure "is not a theorem"
    IO.println s!"{c}: {verdict}"
  return 0
