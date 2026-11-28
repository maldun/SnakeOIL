// Target form of training 03 (slice 7).
package GeneralizationExample {
    abstract part def Vehicle;

    part def HumanDrivenVehicle :> Vehicle {
        ref part driver : Person;
    }

    part def PoweredVehicle :> Vehicle {
        part eng : Engine;
    }

    part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle;

    part def Engine;
    part def Person;
}
