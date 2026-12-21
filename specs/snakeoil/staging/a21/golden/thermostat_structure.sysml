package ThermostatStructure {
    doc /* Room thermostat, structure only: an original example model of SnakeOIL. */
    private import ScalarValues::*;

    attribute def Celsius :> Real {
        doc /* Temperature in degrees Celsius. */
    }

    port def TemperatureSensorReadingPort {
        out reading : Celsius;
    }

    part def TemperatureSensor {
        doc /* Measures the room temperature. */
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
}
