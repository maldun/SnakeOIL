# Snake, throwaway prototype (2026-12-16)

Built from `examples/snake_game.pyoil` so that maldun can play it and say whether it is the
game meant. Then each decision in the code gets a label: stated in the model, only in prose,
missing, or implementation detail. Not part of the product.

    python3 specs/snakeoil/prototype/snake/play.py

Arrows steer, space starts and restarts, q quits. The rules are in `game.py`, screen and keys
in `play.py`.

## Already found while building
- A full board ends the game by its requirement, but no transition of the model does it:
  `crash` needs a wall hit or a self hit.
- The model has no key to quit.
- The model does not say whether idle shows the old snake (here: an empty board).
- The model does not say how things look (here: `@@` head, `[]` body, `<>` food).
- From the order trim, then collide: the head may enter the cell the tail just left. The model
  implies it but does not say it.
- After space the first step comes one interval later.
- Food is placed after trimming, although the step `Eat` places it "at once".
