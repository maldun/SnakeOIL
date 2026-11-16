// Hand-written expected SysML v2 textual output for thermostat.pyio.
// UNVERIFIED against the OMG pilot implementation (round 02).
package ThermostatModel {
    part def Temperature {
        attribute celsius : Real;
    }
    part def TemperatureSensor {
        out port reading : Temperature;
    }
    part def Heater {
        in port powerOn : Boolean;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part heater : Heater;
        attribute target : Temperature;
        attribute maxSafe : Temperature;
    }

    requirement def NeverOverheat {
        doc /* Prose hint, unverified: the heater must never run above the safe limit. */
        subject t : Thermostat;
        require constraint {
            not (t.sensor.reading.celsius > t.maxSafe.celsius) or not t.heater.powerOn
        }
    }

    state def HeatingControl {
        entry; then idle;
        state idle;
        state heating {
            entry action heaterOn;
            exit action heaterOff;
        }
        state fault;
        transition startHeating first idle
            if sensor.reading.celsius < target.celsius - 0.5 then heating;
        transition targetReached first heating
            if sensor.reading.celsius >= target.celsius then idle;
        transition overheat first heating
            if sensor.reading.celsius > maxSafe.celsius then fault;
    }
}
