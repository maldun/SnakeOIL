// Target form of training 04 (slice 7).
package SubsettingExample {
    part def Vehicle {
        part parts : VehiclePart[*];
        part eng : Engine subsets parts;
        part trans : Transmission subsets parts;
        part wheels : Wheel[4] subsets parts;
    }

    abstract part def VehiclePart;
    part def Engine :> VehiclePart;
    part def Transmission :> VehiclePart;
    part def Wheel :> VehiclePart;
}
