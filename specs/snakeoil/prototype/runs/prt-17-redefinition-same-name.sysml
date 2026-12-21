// Redefinition with the same name as the redefined member (the Python form `cyl = redefines(Engine.cyl)`), slice 7.
package SameNameRedefinition {
    part def Engine {
        part cyl : Cylinder[4..6];
    }
    part def SmallEngine :> Engine {
        part cyl : Cylinder[4] redefines cyl;
    }
    part def Cylinder;
}
