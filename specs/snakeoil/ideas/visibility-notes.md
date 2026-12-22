# Notes: what another model file may use (for G-IMPORT.HIDING, FR-15)

2026-12-22, from the walkthrough of G-IMPORT.PAIR. The wording of FR-15 is not changed yet.

## What maldun said
- First: as Python namespaces work; outside a class is public, inside a class is not. A wording of FR-15 with that rule was approved in chat.
- Then, to think about: allow access through the namespace (`Engine.Valve`), and make a member private with the `__` prefix as in Python, instead of a decorator. This contradicts the approved wording ("nothing that stands inside a class"), so the wording waits for the decision.

## Tried on the pilot (two files, `engine.sysml` first)
| Form in the car | Engine has | Verdict |
|---|---|---|
| `part v : Engine::Valve` | `part Valve {...}` (what a nested class gives today) | rejected: a type must be a definition |
| `part v :> Engine::Valve` | the same | rejected: dot notation needed |
| `attribute a = motor.Valve.lift` | the same | accepted |
| `part v : Engine::Valve` | `part def Valve {...}` | accepted |
| `part v : Engine::__Seat` | `private part def __Seat` | rejected, so private holds across files |
| `attribute a = motor.__Seat.w` | `private part __Seat` | rejected, so private holds across files |

## Open
1. A nested class is a part of the engine today, no definition. `Engine.Valve` as a type needs a way to write a nested definition.
2. `@private` cannot simply go: the OMG original of training 01 has `private part def Automobile`, a private name without `__`, and names are written as they are (A-57).
   Proposal of the agent: `__Seat` gives `private ... __Seat`; `@private` stays only for private names without the prefix. Both ways back from SysML are then unambiguous.
