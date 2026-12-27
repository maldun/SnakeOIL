package right {
    private import ScalarValues::*;
    private import left::Root;

    part def Mid :> Root {
        attribute more : Real;
    }

    part def B :> Mid {
        attribute extra : Real;
    }
}
