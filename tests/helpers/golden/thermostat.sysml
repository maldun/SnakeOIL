package Thermostat {
    doc /* Room thermostat with requirements: an original example model of SnakeOIL. */
    private import ScalarValues::*;

    attribute def Celsius :> Real {
        doc /* Temperature in degrees Celsius. */
    }

    port def TemperatureSensorReadingPort {
        out reading : Celsius;
    }

    part def TemperatureSensor {
        doc /* Measures the room temperature. */
        attribute limit : Real = 30.0;
        port reading : TemperatureSensorReadingPort;
    }

    port def HeaterPowerOnPort {
        in powerOn : Boolean;
    }

    port def HeaterStatusPort {
        in setpoint : Celsius;
        out result : Celsius;
    }

    part def Heater {
        doc /* Heats the room when switched on. */
        port powerOn : HeaterPowerOnPort;
        port status : HeaterStatusPort;
    }

    part def Thermostat {
        doc /* Keeps the room at the target temperature. */
        part sensor : TemperatureSensor;
        part heater : Heater;
        attribute target : Celsius;
        attribute hysteresis : Real = 0.5;
    }

    requirement def <'REQ-T-001'> TargetBelowLimit {
        doc /* Prose hint, not verified: the target stays below the sensor limit. */
        subject t : Thermostat;
        require constraint {
            t.target < t.sensor.limit
        }
    }

    requirement def <'REQ-T-002'> HysteresisPositive {
        doc /* Prose hint, not verified: the hysteresis is always greater than zero. */
        subject t : Thermostat;
        // always
        require constraint {
            t.hysteresis > 0.0
        }
    }

    requirement def <'REQ-T-003'> WideHysteresisNeedsLowTarget {
        subject t : Thermostat;
        require constraint {
            t.hysteresis > 1.0 implies t.target < 20.0
        }
    }
}
