package corpus_subsetting {
    doc /*
     * Subsetting: an original example model of SnakeOIL (the forms of OMG training lesson 04).
     *
     * A collection of parts and members that subset it, one of them with a multiplicity.
     */
    private import ScalarValues::*;

    abstract part def VehiclePart {
        doc /* Any part of a vehicle. */
    }

    part def Engine :> VehiclePart {
        doc /* Drives the vehicle. */
    }

    part def Transmission :> VehiclePart {
        doc /* Moves the power to the wheels. */
    }

    part def Wheel :> VehiclePart {
        doc /* Touches the road. */
    }

    part def Vehicle {
        doc /* A vehicle with its parts. */
        part parts : VehiclePart[*];
        part eng : Engine subsets parts;
        part trans : Transmission subsets parts;
        part wheels : Wheel[4] subsets parts;
    }
}
