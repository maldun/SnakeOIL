# Amendment A-33 (proposed 2026-12-15): a Snake example that describes the whole game

Draft for maldun.

## Why
maldun: the Snake example has no way for the snake to grow, and an agent could not build the
game from it. It also falls short of AC-1 of the top-level specification: `examples/snake.pyoil`
has no board, no snake and no requirement.

## Proposal
A new example `examples/snake_game.pyoil`. `examples/snake.pyoil` stays as it is: about twenty
protected checks expect exactly its content, and it remains the test model of state machines.

It holds: board, snake with a body, food, key input; one tick as an action with five steps and
their order; growth as a transition from running to running and as the step `Eat`; the states
idle, running and over with a restart; six requirements, two with a formal condition
(the wall, the length), four as prose.

New: **REQ-REF-014**. TC-REF-015 (declarations, warning on prose), TC-REF-016 (pilot).

## What the language could not say (input for G-SNAKE)
| Wanted | What is written instead |
|---|---|
| "length grows by one" as the effect of a transition or action | docstring of `Eat` |
| a collection of cell values | `Many` takes parts only: `Segment` is a part |
| a condition on a value inside an attribute (`head.x`) | two attributes `head_x`, `head_y` |
| the tick as a time trigger, keys as events | prose and a string attribute |
| what entry and exit actions do | requirements in prose |
| initial values that depend on others (middle of the board) | prose |

The translation warns that each prose is not verified. Whether an agent can build the game
from this model without questions (FR-9) is not shown by this amendment; the next step is to
ask a fresh agent which decisions it would have to guess.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
