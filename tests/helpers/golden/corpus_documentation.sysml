package corpus_documentation {
    doc /* Documentation: an original example model of SnakeOIL (the forms of OMG training lesson 01, Documentation Example). */
    private import ScalarValues::*;

    part def Automobile {
        doc /* This is the documentation of Automobile. */
    }

    alias Car for Automobile {
        doc /* This is the documentation of the alias. */
    }

    alias Torque for ISQ::TorqueValue;
}
