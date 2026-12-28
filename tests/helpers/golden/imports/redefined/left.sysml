package left {
    private import ScalarValues::*;

    part def E {
        attribute mass : Real;
    }

    part def Root {
        part eng : E;
    }

    part def Mid {
        attribute other : Real;
    }
}
