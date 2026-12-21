// Expected SysML v2 output for thermostat.pyoil. ACCEPTED by the OMG pilot implementation 2026-09.1 (round 03 spike).
package ThermostatModel {
    private import ScalarValues::*;

    attribute def Celsius :> Real;

    port def TemperaturePort { out celsius : Celsius; }
    port def PowerPort { in powerOn : Boolean; }
    port def StatusPort {
        in setpoint : Celsius;
        out result : Celsius;
    }

    part def TemperatureSensor { port reading : TemperaturePort; }
    part def Heater {
        port power : PowerPort;
        port status : StatusPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part heater : Heater;
        attribute target : Celsius;
        attribute maxSafe : Celsius;
    }

    requirement def NeverOverheat {
        doc /* Prose hint, unverified: the heater must never run above the safe limit. */
        subject t : Thermostat;
        require constraint {
            (t.sensor.reading.celsius > t.maxSafe) implies not t.heater.power.powerOn
        }
    }

    state def HeatingControl {
        attribute reading : Celsius;
        attribute target : Celsius;
        attribute maxSafe : Celsius;
        entry; then idle;
        state idle;
        state heating {
            entry action heaterOn;
            exit action heaterOff;
        }
        state fault;
        transition startHeating first idle if reading < target - 0.5 then heating;
        transition targetReached first heating if reading >= target then idle;
        transition overheat first heating if reading > maxSafe then fault;
    }
}
