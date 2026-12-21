package corpus_comments {
    doc /* Comments: an original example model of SnakeOIL (the forms of OMG training lesson 01, Comment Example). */
    private import ScalarValues::*;

    comment Comment1 /* This is a named comment. */

    part def Automobile {
    }

    comment about Automobile /* This is an unnamed comment about an element. */

    alias Car for Automobile {
        comment /* This is a comment annotating its alias. */
    }

    alias Torque for ISQ::TorqueValue;
}
