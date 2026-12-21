package corpus_parts {
    doc /*
     * Part definitions: an original example model of SnakeOIL (the forms of OMG training lesson 02).
     *
     * An attribute definition with members, a part typed by it, a part usage and a reference part.
     */
    private import ScalarValues::*;

    attribute def VehicleStatus {
        doc /* The state of the drive. */
        attribute gear_setting : Integer;
        attribute accelerator_position : Real;
    }

    part def Engine {
        doc /* Drives the vehicle. */
    }

    part def Person {
        doc /* Sits in the vehicle. */
    }

    part def Vehicle {
        doc /* A vehicle with a status, an engine and a driver who is not part of it. */
        attribute mass : Real;
        attribute status : VehicleStatus;
        part eng : Engine;
        ref part driver : Person;
    }
}
