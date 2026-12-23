package forms {
    private import ScalarValues::*;

    part def Clock {
        attribute limit : Real;
    }

    requirement def <'R1'> limit_is_positive {
        doc /* The limit is above zero. */
        subject c : Clock;
        require constraint {
            c.limit > 0.0
        }
    }

    requirement def <'R2'> LimitIsPositive {
        doc /* The limit is above zero. */
        subject c : Clock;
        require constraint {
            c.limit > 0.0
        }
    }
}
