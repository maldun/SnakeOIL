// Hand-written expected SysML v2 textual output for snake_sketch.pyio.
// UNVERIFIED against the OMG pilot implementation (see research.md, open question OQ-2).
package SnakeModel {
    part def Position {
        attribute x : Integer;
        attribute y : Integer;
    }
    part def Snake {
        attribute body : Position[0..*] ordered;
        attribute length : Integer;
    }
    part def Board {
        attribute width : Integer = 20;
        attribute height : Integer = 20;
    }
    part def SnakeGame {
        part board : Board;
        part snake : Snake;
        in port keyIn;
        out port scoreOut;
    }

    requirement def WallCollisionEndsGame {
        doc /* Prose hint, unverified: the game ends when the snake hits a wall. */
        subject game : SnakeGame;
        require constraint {
            // formal part carried over from the constraint function in the .pyio file
            snake.head.x < 0 or snake.head.x >= board.width implies gameOver
        }
    }

    state def GameFlow {
        entry; then idle;
        state idle;
        state running {
            entry action resetScore;
            exit action saveHighscore;
        }
        state over;
        transition start first idle accept keySpace then running;
        transition crash first running if wallHit or selfHit then over;
        transition restart first over accept keySpace then idle;
    }
}
