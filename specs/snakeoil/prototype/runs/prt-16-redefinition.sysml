// Target form of training 05 (slice 7). Deviation OC-1: the anonymous `part redefines cyl[4]` is written with a name.
package RedefinitionExample {
    part def Vehicle {
        part eng : Engine;
    }
    part def SmallVehicle :> Vehicle {
        part smallEng : SmallEngine redefines eng;
    }
    part def BigVehicle :> Vehicle {
        part bigEng : BigEngine redefines eng;
    }

    part def Engine {
        part cyl : Cylinder[4..6];
    }
    part def SmallEngine :> Engine {
        part smallCyl : Cylinder[4] redefines cyl;
    }
    part def BigEngine :> Engine {
        part bigCyl : Cylinder[6] redefines cyl;
    }

    part def Cylinder;
}
