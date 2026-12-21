// Expected SysML v2 output for snake_sketch.pyoil. ACCEPTED by the OMG pilot implementation 2026-09.1 (round 03 spike).
package SnakeModel {
    private import ScalarValues::*;

    part def Position {
        attribute x : Integer;
        attribute y : Integer;
    }
    part def Snake {
        part head : Position;
        attribute length : Integer;
    }
    part def Board {
        attribute width : Integer = 20;
        attribute height : Integer = 20;
    }

    port def KeyPort { in key : String; }
    port def ScorePort { out score : Integer; }

    part def SnakeGame {
        part board : Board;
        part snake : Snake;
        attribute gameOver : Boolean;
        port keyIn : KeyPort;
        port scoreOut : ScorePort;
    }

    requirement def WallCollisionEndsGame {
        doc /* Prose hint, unverified: the game ends when the snake hits a wall. */
        subject game : SnakeGame;
        require constraint {
            (game.snake.head.x < 0 or game.snake.head.x >= game.board.width)
                implies game.gameOver
        }
    }

    state def GameFlow {
        attribute keySpace : Boolean;
        attribute wallHit : Boolean;
        attribute selfHit : Boolean;
        entry; then idle;
        state idle;
        state running {
            entry action resetScore;
            exit action saveHighscore;
        }
        state over;
        transition begin first idle if keySpace then running;
        transition crash first running if wallHit or selfHit then over;
        transition restart first over if keySpace then idle;
    }
}
