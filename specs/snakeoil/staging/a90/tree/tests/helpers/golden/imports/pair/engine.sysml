package engine {
    doc /* An engine that other models can use. */
    private import ScalarValues::*;

    attribute def Kilowatt :> Real {
        doc /* Power in kilowatts. */
    }

    part def Cylinder {
        doc /* One cylinder of the engine. */
        attribute bore : Real;
    }

    part def Engine {
        doc /* Turns fuel into motion. */
        attribute power : Kilowatt;
        part 'first' : Cylinder;
    }
}
