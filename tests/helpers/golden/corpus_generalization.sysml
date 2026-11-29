package CorpusGeneralization {
    private import ScalarValues::*;

    abstract part def Vehicle {
    }

    part def Engine {
    }

    part def Person {
    }

    part def HumanDrivenVehicle :> Vehicle {
        ref part driver : Person;
    }

    part def PoweredVehicle :> Vehicle {
        part eng : Engine;
    }

    part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {
    }
}
