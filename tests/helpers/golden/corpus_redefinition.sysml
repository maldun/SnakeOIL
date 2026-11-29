package CorpusRedefinition {
    private import ScalarValues::*;

    part def Cylinder {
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

    part def Vehicle {
        part eng : Engine;
    }

    part def SmallVehicle :> Vehicle {
        part smallEng : SmallEngine redefines eng;
    }

    part def BigVehicle :> Vehicle {
        part bigEng : BigEngine redefines eng;
    }
}
