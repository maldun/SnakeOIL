# Amendment A-86: `connect` checks port definitions and directions (proposed)

Sign with: M-x requirement-sign

Status: proposed. Raised by the first Verify of G-CONNECT.VALUE (notes, 2026-12-26) and the try-outs of the same day. Decided by maldun in chat, 2026-12-26: `connect` checks both; different definitions give a warning. Kind: tighten.

## Why
`bind` checks its ports, `connect` does not. Both mistakes below translate without a message, and the pilot accepts the result too, so nobody notices them:

- `connect(plan.out_code, verifier.feedback)`: a port for code and a port for reports
- `connect(plan.out_code, prototype.spec)`: two outputs

## Rule
| Ends of `connect` | Result |
|---|---|
| Same definition, exactly one of the two is `Conjugate[...]` | valid, as today |
| Same definition, both or none `Conjugate[...]` | **error** (new) |
| Different definitions | **warning** (new); the interface is written |
| The same port twice | warning, as today, and no second message |

"Same definition" means the same as for `bind`: two files that each define `P` define two definitions.

## Why only a warning for different definitions
`bind` says that two ports are the same one, so different definitions are always wrong. `connect` joins two partners, and in SysML they may have different definitions. The OMG examples do this often:

- `connect transmission.shaftPort_a to rearAxleAssembly.shaftPort_d`, with `port def ShaftPort_a;` and `port def ShaftPort_d;`
- A text search over the examples of release 2026-09.1 could judge 23 `connect` statements: 6 with the same definition, each with exactly one end conjugated, and 17 with different definitions. It could not judge 74 more.

An error would make such models impossible to write, and TC-CON-025 (OC-8) would lose two of its four statements.

## New requirements (`requirements.md`, group Connection problems, parent HR-008, priority Must, fixed)

**REQ-DGN-043 – Connected ports of the same direction**
- Text: "If the two ends of a connect are different ports with the same port definition and both or none of them is conjugated, then the SnakeOILSystem shall report an error naming both ends."
- Rationale: Two outputs or two inputs cannot serve each other; the pilot accepts them without a message. Example: `connect(plan.out_code, prototype.spec)`.
- Verified by: TC-CON-028

**REQ-DGN-044 – Connected ports of different definitions**
- Text: "If the two ends of a connect have different port definitions, then the SnakeOILSystem shall write the interface and report a warning naming both ends and both definitions."
- Rationale: Often a mistake, but valid in SysML and usual in the OMG examples. Example: `connect(engine.drivePwrPort, transmission.clutchPort)`.
- Verified by: TC-CON-025, TC-CON-029

## Scenarios (`test-spec.md`)

**TC-CON-028 – Two ports of the same direction** (new, REQ-DGN-043)
- Given: a definition `P`; parts with ports `P` and `Conjugate[P]`; three models: `connect` of two ports `P`, of two ports `Conjugate[P]`, and of one of each
- When: each is translated
- Then: the first two end with exit code 1, write no output, and report one error at that line naming both ends; the third ends with exit code 0 and no message

**TC-CON-029 – Ports of different definitions** (new, REQ-DGN-044)
- Given: definitions `P` and `Q`; `connect` of a port `P` and a port `Q`, and of a port `P` and a port `Conjugate[Q]`
- When: each is translated
- Then: each ends with exit code 0, holds the interface, and reports one warning at that line naming both ends, `P` and `Q`

**TC-CON-025 – Statements of the OMG example** (changed)
- Verifies, new: also REQ-DGN-044
- Added to Then: "the run ends with exit code 0 and reports exactly two warnings, one for each interface, naming its two definitions"
- Everything else stays. Today the test asks for a run without any message.

## Effect
Tried on 2026-12-26 in a throwaway copy, with an error for both cases:

- **Tests:** of the unit, acceptance and integration tests without the pilot, only TC-CON-025 fails because of the rule.
- **Models:** no model in `examples/`, `ideas/`, the goals or the OMG ports gets a new message. Models of users can get an error where there was none.
- **Protected checks:** the test of TC-CON-025, the new tests of TC-CON-028 and 029, and their entries in `test-requirements.md`.
- **Code:** `reader/connections.py` and `interface` in `reader/structure.py`; the comparison of definitions exists for `bind`.
- **Documents:** `README.md`, `CHANGELOG.md`, `binding-map.md`, the mirror `specification.sysml`.
- **SysML output:** does not change.

## Limits
- **Different definitions, same direction:** only the one warning. The members of the two definitions are not compared.
- **A definition without members** has no direction, but two ports of it still need one `Conjugate[...]`.
- **Derived port definitions** do not exist yet. If they come (open question 1 of the notes to FB-02), a definition should fit the one it derives from, without a warning.

## Install
Nothing is installed yet. After signing: a session of Plan (Sonnet) stages the documents, the tests and the install script in `staging/a86/`; maldun runs the script. Then Sonnet writes the code, until the new tests are green.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-26
