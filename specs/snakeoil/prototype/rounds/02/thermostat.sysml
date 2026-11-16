// Hand-written expected SysML v2 textual output for thermostat.pyio.
// UNVERIFIED against the OMG pilot implementation (round 02).
package ThermostatModel {
    // Named unit type instead of a bare Real (ASM-7). Library mapping unverified.
    attribute def Celsius :> ScalarValues::Real;

    part def Temperature {
        attribute celsius : Celsius;
    }
    part def TemperatureSensor {
        out port reading : Temperature;
    }
    // Port form 2 (signature, ASM-6): parameters are in-items, return is the out-item.
    port def StatusPort {
        in item setpoint : Celsius;
        out item result : Celsius;
    }
    part def Heater {
        in port powerOn : Boolean;   // port form 1: Port[In, bool]
        port status : StatusPort;    // port form 2: @port def status(setpoint: Celsius) -> Celsius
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
            // 'always' (temporal) has no plain SysML expression; carried as metadata
            // for the checkers, the body is the implication:
            (t.sensor.reading.celsius > t.maxSafe.celsius) implies not t.heater.powerOn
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
