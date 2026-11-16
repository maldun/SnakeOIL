package ThermostatStructure {
    private import ScalarValues::*;

    attribute def Celsius :> Real;

    port def TemperatureSensorReadingPort {
        out reading : Celsius;
    }

    part def TemperatureSensor {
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
        port powerOn : HeaterPowerOnPort;
        port status : HeaterStatusPort;
    }

    part def Thermostat {
        part sensor : TemperatureSensor;
        part heater : Heater;
        attribute target : Celsius;
        attribute hysteresis : Real = 0.5;
    }
}
