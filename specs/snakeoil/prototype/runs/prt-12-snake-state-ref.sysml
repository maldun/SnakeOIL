// Target form of the Snake state machine with ref to the subject (A-16). Spike 2026-11-28, release 2026-09.1.
package SnakeModel {
    private import ScalarValues::*;

    port def KeyPort {
        in key : String;
    }

    part def SnakeGame {
        port keyIn : KeyPort;
        attribute wallHit : Boolean;
        attribute selfHit : Boolean;
    }

    state def GameFlow {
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
