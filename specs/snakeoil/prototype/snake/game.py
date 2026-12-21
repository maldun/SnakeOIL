"""Throwaway prototype of the Snake game: the rules only, no screen and no keyboard.

Built from examples/snake_game.pyoil to find out what that model leaves open (see README.md).
Names follow the model: the steps of `Tick`, the states of `GameFlow`, the keys of `key_in`.
"""

import random

WIDTH, HEIGHT = 20, 15
TICK_MS = 150
START_LENGTH = 3
STEPS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}

Cell = tuple[int, int]


class Game:
    """The whole game; `key` takes a key, `tick` does one step of the running game."""

    def __init__(
        self,
        width: int = WIDTH,
        height: int = HEIGHT,
        rng: random.Random | None = None,
    ) -> None:
        self.width, self.height = width, height
        self.rng = rng or random.Random()
        self.state = "idle"
        self.highscore = 0
        self.new_round()

    def new_round(self) -> None:
        """The start of a round (REQ-SNAKE-003)."""
        x, y = self.width // 2, self.height // 2
        self.head: Cell = (x, y)
        self.body: list[Cell] = [(x - i, y) for i in range(1, START_LENGTH)]
        self.length = START_LENGTH
        self.direction = self.requested = "right"
        self.score = 0
        self.ate = self.wall_hit = self.self_hit = False
        self.food: Cell | None = None
        self.place_food()

    def place_food(self) -> None:
        """A random cell the snake does not cover; none on a full board."""
        taken = {self.head, *self.body}
        free = [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if (x, y) not in taken
        ]
        self.food = self.rng.choice(free) if free else None

    def key(self, name: str) -> None:
        if name in STEPS:
            if self.state == "running":
                self.requested = name  # the last key within a tick counts
        elif name == "space":
            if self.state == "idle":
                self.new_round()  # on leaving idle
                self.state = "running"
            elif self.state == "over":
                self.state = "idle"

    def tick(self) -> None:
        """Turn, move, eat, trim, collide: the order of the action `Tick`."""
        if self.state != "running":
            return
        if self.requested != OPPOSITE[self.direction]:
            self.direction = self.requested
        dx, dy = STEPS[self.direction]
        self.body.insert(0, self.head)
        self.head = (self.head[0] + dx, self.head[1] + dy)

        self.ate = self.head == self.food
        if self.ate:
            self.length += 1
            self.score += 1

        del self.body[self.length - 1 :]
        if self.ate:  # after trimming, so that the food cannot land on the old tail
            self.place_food()

        x, y = self.head
        self.wall_hit = not (0 <= x < self.width and 0 <= y < self.height)
        self.self_hit = self.head in self.body
        # a full board: the model says "game over" but has no transition for it
        if self.wall_hit or self.self_hit or self.food is None:
            self.state = "over"
            self.highscore = max(self.highscore, self.score)  # on entering over
