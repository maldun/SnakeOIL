// Target form of training 02 as our writer would produce it (slice 7). Release 2026-09.1.
package PartDefinitionExample {
    private import ScalarValues::*;

    part def Vehicle {
        attribute mass : Real;
        attribute status : VehicleStatus;
        part eng : Engine;
        ref part driver : Person;
    }

    attribute def VehicleStatus {
        attribute gearSetting : Integer;
        attribute acceleratorPosition : Real;
    }

    part def Engine;
    part def Person;
}
