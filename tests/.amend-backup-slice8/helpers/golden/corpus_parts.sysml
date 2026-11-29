package CorpusParts {
    private import ScalarValues::*;

    attribute def VehicleStatus {
        attribute gearSetting : Integer;
        attribute acceleratorPosition : Real;
    }

    part def Engine {
    }

    part def Person {
    }

    part def Vehicle {
        attribute mass : Real;
        attribute status : VehicleStatus;
        part eng : Engine;
        ref part driver : Person;
    }
}
