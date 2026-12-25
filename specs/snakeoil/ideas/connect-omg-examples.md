# Notes: public OMG examples with the forms of G-CONNECT

Status: research for question 5 of `goals/G-CONNECT/goal.md` (2026-12-25). Nothing here is planned yet.

Searched: all 252 `.sysml` files below `sysml/src` of the pinned release 2026-09.1 (`third_party/omg-examples`), by text search. No example was translated or given to the pilot for this. The examples are EPL-2.0 and stay outside the repository.

## Result
There are examples for everything in VALUE and for the arrow between ports. For the values in LINK (variants 4 to 7 between attributes) none was found.

| Form | Example (path below `sysml/src`) | Fits |
|---|---|---|
| 1. `bind` between values | `training/12. Binding Connectors/Binding Connectors Example-1.sysml`: `bind fuelTankPort.fuelSupply = pump.pumpOut;` | partly: the ends are items, not attributes |
| 2. Value at the declaration | `examples/Individuals Examples/AnalysisIndividualExample.sysml`, line 39: `attribute :>> power = engine.peakPower;`; `training/31. Constraints/Derivation Constraints.sysml`, `vehicle2` | yes; the first one redefines the attribute |
| 3. Asserted relation | `training/31. Constraints/Derivation Constraints.sysml`, `vehicle1`: `assert constraint {totalMass == chassisMass + engine.mass + transmission.mass}` | yes, without a name for the constraint |
| `bind` between ports (question 8) | `validation/02-Parts Interconnection/2a-Parts Interconnection.sysml`: `bind fuelCmdPort = engine.fuelCmdPort;`, `bind shaftPort_d = differential.shaftPort_d;` | yes, exactly |
| `connect` to a port of a reused part (question 9) | the same file: `connect engine.drivePwrPort to transmission.clutchPort`, both parts defined elsewhere | yes, exactly; it uses an interface with a definition |
| 4, 5. Flow between attributes | none found; the flows go between items, in ports or actions. Directed attributes appear in 9 files; whether one of them belongs to a part was not checked one by one | no |
| 6. Plain connection between attributes | none found; the ends are parts or ports | no |
| 7. Connection with its own definition | `training/09. Connections/Connections Example.sysml`, `PressureSeat` | partly: the ends are parts, not attributes |
| 8. Arrow between ports | `examples/Flashlight Example/Flashlight Example.sysml`, `userToFlashlight`; a port of this example is already in `third_party/omg-ports` | yes, for the resulting SysML |

## What it means
- The official examples write the member (`engine.fuelCmdPort`), not the class. This fits the member form of question 1.
- They hand an own port on with `bind`, as decided in question 8.
- No candidate is small and complete. `Derivation Constraints` needs units and imports `Constraints Example-1` with a constraint definition and `sum`; `2a-Parts Interconnection` (205 lines) needs interface definitions with ends, nested ports and indexed parts.

## Proposal of the agent (for Plan)
Compare the statements that matter, not whole files: `vehicle1` and `vehicle2` of `Derivation Constraints`, and the ports, `bind` and `connect` of `2a-Parts Interconnection`. Whether an excerpt is enough for FR-10 is for maldun to decide.
