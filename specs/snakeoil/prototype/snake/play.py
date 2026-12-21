"""Play the prototype in a terminal: arrows steer, space starts, q quits."""

import curses
import time

from game import TICK_MS, Game

KEYS = {
    curses.KEY_UP: "up",
    curses.KEY_DOWN: "down",
    curses.KEY_LEFT: "left",
    curses.KEY_RIGHT: "right",
    ord(" "): "space",
}
MESSAGES = {"idle": "press space", "running": "", "over": "game over - press space"}


def draw(screen: "curses.window", game: Game) -> None:
    """Board, snake, food, score and highscore; one cell is two characters wide."""
    rows, columns = screen.getmaxyx()
    screen.erase()
    if rows < game.height + 4 or columns < game.width * 2 + 3:
        screen.addnstr(0, 0, "enlarge the window, or press q", columns - 1)
        screen.refresh()
        return
    screen.addstr(0, 0, f"score {game.score}   highscore {game.highscore}")
    edge = "+" + "-" * (game.width * 2) + "+"
    screen.addstr(1, 0, edge)
    for y in range(game.height):
        screen.addstr(2 + y, 0, "|" + " " * (game.width * 2) + "|")
    screen.addstr(2 + game.height, 0, edge)

    def put(cell: tuple[int, int], text: str) -> None:
        x, y = cell
        if 0 <= x < game.width and 0 <= y < game.height:
            screen.addstr(2 + y, 1 + x * 2, text)

    if game.state != "idle":
        if game.food is not None:
            put(game.food, "<>")
        for cell in game.body:
            put(cell, "[]")
        put(game.head, "@@")
    screen.addstr(3 + game.height, 0, MESSAGES[game.state])
    screen.refresh()


def play(screen: "curses.window") -> None:
    curses.curs_set(0)
    screen.keypad(True)
    game = Game()
    due = time.monotonic()
    while True:
        draw(screen, game)
        screen.timeout(max(0, int((due - time.monotonic()) * 1000)))
        code = screen.getch()
        if code == ord("q"):
            return
        if code in KEYS:
            was = game.state
            game.key(KEYS[code])
            if was != "running" and game.state == "running":
                due = time.monotonic() + TICK_MS / 1000  # a full interval first
        if time.monotonic() >= due:
            game.tick()
            due = time.monotonic() + TICK_MS / 1000


if __name__ == "__main__":
    curses.wrapper(play)
