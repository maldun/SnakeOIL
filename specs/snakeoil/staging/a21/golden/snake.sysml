package Snake {
    doc /*
     * The Snake game, structure and states: an original example model of SnakeOIL.
     *
     * It uses every state machine construct of the language: a machine with a subject, an
     * initial state, entry and exit actions, and transitions with a guard on the subject.
     */
    private import ScalarValues::*;

    part def SnakeGame {
        doc /* The game: knows the last key pressed and whether the snake has hit something. */
        attribute keyIn : String;
        attribute wallHit : Boolean;
        attribute selfHit : Boolean;
    }

    state def GameFlow {
        doc /* Idle until space is pressed, running until the snake hits a wall or itself. */
        ref snakeGame : SnakeGame;
        entry; then idle;
        state idle;
        state running {
            entry action resetScore; // ...
            exit action saveHighscore; // ...
        }
        state over;
        transition begin first idle if snakeGame.keyIn == "space" then running;
        transition crash first running if snakeGame.wallHit or snakeGame.selfHit then over;
    }
}
