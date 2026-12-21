package snake {
    doc /*
     * The Snake game, structure and states: an original example model of SnakeOIL.
     *
     * It uses every state machine construct of the language: a machine with a subject, an
     * initial state, entry and exit actions, and transitions with a guard on the subject.
     */
    private import ScalarValues::*;

    part def SnakeGame {
        doc /* The game: knows the last key pressed and whether the snake has hit something. */
        attribute key_in : String;
        attribute wall_hit : Boolean;
        attribute self_hit : Boolean;
    }

    state def GameFlow {
        doc /* Idle until space is pressed, running until the snake hits a wall or itself. */
        ref _SnakeGame : SnakeGame;
        entry; then Idle;
        state Idle;
        state Running {
            entry action reset_score; // ...
            exit action save_highscore; // ...
        }
        state Over;
        transition begin first Idle if _SnakeGame.key_in == "space" then Running;
        transition crash first Running if _SnakeGame.wall_hit or _SnakeGame.self_hit then Over;
    }
}
