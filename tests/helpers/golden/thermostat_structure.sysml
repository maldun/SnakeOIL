package thermostat_structure {
    doc /* Room thermostat, structure only: an original example model of SnakeOIL. */
    private import ScalarValues::*;

    attribute def Celsius :> Real {
        doc /* Temperature in degrees Celsius. */
    }

    port def TemperatureSensor_reading_Port {
        out reading : Celsius;
    }

    part def TemperatureSensor {
        doc /* Measures the room temperature. */
        port reading : TemperatureSensor_reading_Port;
    }

    port def Heater_power_on_Port {
        in power_on : Boolean;
    }

    port def Heater_status_Port {
        in setpoint : Celsius;
        out result : Celsius;
    }

    part def Heater {
        doc /* Heats the room when switched on. */
        port power_on : Heater_power_on_Port;
        port status : Heater_status_Port;
    }

    part def Thermostat {
        doc /* Keeps the room at the target temperature. */
        part sensor : TemperatureSensor;
        part heater : Heater;
        attribute target : Celsius;
        attribute hysteresis : Real default = 0.5;
    }
}
