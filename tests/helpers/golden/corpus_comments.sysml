package CorpusComments {
    doc /* Comments: an original example model of SnakeOIL (the forms of OMG training lesson 01, Comment Example). */
    private import ScalarValues::*;

    part def Automobile {
    }

    alias Car for Automobile {
        comment /* This is a comment annotating its alias. */
    }

    alias Torque for ISQ::TorqueValue;

    comment Comment1 /* This is a named comment. */

    comment about Automobile /* This is an unnamed comment about an element. */
}
