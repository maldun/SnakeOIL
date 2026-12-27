package car {
    doc /* A car with an engine from another file. */
    private import ScalarValues::*;
    private import engine::Engine;
    private import engine::Kilowatt;

    part def Car {
        doc /* A car. */
        part motor : Engine;
        attribute needed : Kilowatt;
    }

    requirement def <'R-CAR-1'> StrongEnough {
        doc /* The motor is strong enough for the car. */
        subject c : Car;
        require constraint {
            c.motor.power >= c.needed
        }
    }
}
