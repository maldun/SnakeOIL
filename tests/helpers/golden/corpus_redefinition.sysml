package corpus_redefinition {
    doc /*
     * Redefinition: an original example model of SnakeOIL (the forms of OMG training lesson 05).
     *
     * Members that redefine a member of a general type, with a narrower multiplicity. The OMG
     * text writes the cylinders anonymously; here they have names (deviation D-11).
     */
    private import ScalarValues::*;

    part def Cylinder {
        doc /* One cylinder of an engine. */
    }

    part def Engine {
        doc /* An engine with four to six cylinders. */
        part cyl : Cylinder[4..6];
    }

    part def SmallEngine :> Engine {
        doc /* An engine with four cylinders. */
        part small_cyl : Cylinder[4] redefines cyl;
    }

    part def BigEngine :> Engine {
        doc /* An engine with six cylinders. */
        part big_cyl : Cylinder[6] redefines cyl;
    }

    part def Vehicle {
        doc /* A vehicle with an engine. */
        part eng : Engine;
    }

    part def SmallVehicle :> Vehicle {
        doc /* A vehicle with a small engine. */
        part small_eng : SmallEngine redefines eng;
    }

    part def BigVehicle :> Vehicle {
        doc /* A vehicle with a big engine. */
        part big_eng : BigEngine redefines eng;
    }
}
