package Snake {
    private import ScalarValues::*;

    part def SnakeGame {
        attribute keyIn : String;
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
