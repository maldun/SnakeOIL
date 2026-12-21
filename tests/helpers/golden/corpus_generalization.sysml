package corpus_generalization {
    doc /*
     * Generalization: an original example model of SnakeOIL (the forms of OMG training lesson 03).
     *
     * An abstract part, parts that specialize it, and a part with two general types.
     */
    private import ScalarValues::*;

    abstract part def Vehicle {
        doc /* Any vehicle. */
    }

    part def Engine {
        doc /* Drives a vehicle. */
    }

    part def Person {
        doc /* Sits in a vehicle. */
    }

    part def HumanDrivenVehicle :> Vehicle {
        doc /* A vehicle with a driver. */
        ref part driver : Person;
    }

    part def PoweredVehicle :> Vehicle {
        doc /* A vehicle with an engine. */
        part eng : Engine;
    }

    part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {
        doc /* Both. */
    }
}
