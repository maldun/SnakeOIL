package same_name_redefinition {
    private import ScalarValues::*;

    part def Cylinder {
    }

    part def Engine {
        part cyl : Cylinder[4..6];
    }

    part def SmallEngine :> Engine {
        part cyl : Cylinder[4] redefines cyl;
    }
}
