# Snake: the decisions in the prototype, held against the model (2026-12-16)

maldun played the prototype and said it is the game meant. Model: `examples/snake_game.pyoil`.

Labels: **model** = in a structure, default, guard, constraint or flow; **prose** = only in a
docstring or requirement text; **missing** = not stated, or stated wrongly; **impl** = an
implementation detail that need not be in the model.

| # | Decision in the code | Label | Proposed change |
|---|---|---|---|
| 1 | board 20 x 15, one step per 150 ms | model | – |
| 2 | start length 3, direction right, score and highscore 0 | model | – |
| 3 | head starts in the middle, body to its left | prose | – |
| 4 | the states idle, running, over and their order | model | – |
| 5 | a new round begins when idle is left | model (action), prose (what it does) | – |
| 6 | one press of space makes one transition | **missing** | keys as events (language) |
| 7 | space does nothing while running | model (no transition) | – |
| 8 | arrows do nothing in idle and over | missing | say it in `Steering` |
| 9 | the key names up, down, left, right, space | prose; space also in guards | – |
| 10 | the last arrow within a tick counts; reversal is ignored | prose | – |
| 11 | order: turn, move, eat, trim, collide | model (flows) | – |
| 12 | draw comes after collide | prose | add the flow to `Draw` |
| 13 | move: new head, old head joins the body | prose | effects and action bodies (language) |
| 14 | eating: length and score grow by one | prose; `length == 3 + score` is model | same |
| 15 | the body is cut to length - 1 cells | prose | – |
| 16 | food is placed after trimming | **missing** (`Eat` says "at once") | correct `Eat` / `Trim` |
| 17 | food goes to a random free cell | prose | – |
| 18 | a head off the board ends the game | model (constraint and guard) | – |
| 19 | a head on the body ends the game | prose (flag), model (guard) | – |
| 20 | the head may enter the cell the tail just left | missing (follows from 11) | one sentence in `Collide` |
| 21 | a full board ends the game | **missing**: required, no transition | add a flag and put it in `crash` |
| 22 | highscore taken over when over is entered, only if higher | model (action), prose (rule) | – |
| 23 | idle shows an empty board and "press space" | missing (which board) | say it in `Idle` |
| 24 | over shows the last board, "game over" and how to go on | prose, hint missing | extend `Over` |
| 25 | the screen shows score and highscore while running | prose | – |
| 26 | the first step comes one interval after space | missing | say it in `Running` |
| 27 | a way to quit | missing | a requirement |
| 28 | food can be controlled from a test (seeded random) | missing | needed to compare implementations (`FR-12`) |
| 29 | symbols, two characters per cell, message for a small window | impl | – |
| 30 | curses, Python classes, how keys and timers are read | impl | – |

## Faults of the model that the code does not copy
- **Guards are conditions, keys are presses.** `begin` and `again` both ask `keyIn == "space"`.
  Read literally, `again` leads to idle and `begin` fires at once, since the key is unchanged.
  The code treats a press as used up. Nothing in the language says so.
- **The transition `grow` has no counterpart.** Growth happens in the step `Eat`; the code needs
  no transition for it. Its guard `ate` also stays true until the next tick, so read literally
  it fires again and again. Proposed: remove it. A protected check expects it (TC-REF-015), so
  this needs an amendment.

## What this means for the language (input for G-SNAKE)
Events for keys and time (6, 26), effects and action bodies (13, 14). The rest can be fixed
in the model text as the language is today.
