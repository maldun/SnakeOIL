package clock {
    doc /* Demand forms: a clock with a session limit. */
    private import ScalarValues::*;

    part def Clock {
        attribute elapsed : Real;
        attribute limit : Real;
        attribute ringing : Boolean;
    }

    requirement def <'R1'> limit_is_positive {
        doc /* The limit is above zero. */
        subject c : Clock;
        require constraint {
            c.limit > 0.0
        }
    }

    requirement def <'R2'> SessionLength {
        doc /* A session ends in time. */
        subject c : Clock;
        attribute longest : Real default = 60.0;
        attribute one_day : Real default = 86400.0;
        require constraint {
            c.elapsed <= one_day
        }
        require constraint {
            c.ringing implies not (c.elapsed > longest)
        }
        require constraint {
            not c.ringing implies (if c.limit > 0.0 ? c.elapsed >= 0.0 else true)
        }
    }

    requirement def <'R3'> ShortSession :> SessionLength {
        doc /* The short version. */
        attribute :>> longest default = 5.0;
        attribute pause : Real default = 120.0;
    }

    requirement def <'R4'> TinySession :> ShortSession {
        attribute :>> longest default = 2.0;
    }
}
