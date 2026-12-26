package Probe20 {
    private import ScalarValues::*;
    part def Clock {
        attribute elapsed : Real;
    }
    requirement def <'R1'> Long {
        subject c : Clock;
        attribute longest : Real default = 60.0;
        require constraint {
            c.elapsed <= longest
        }
        require constraint {
            (if c.elapsed > 1.0 ? c.elapsed < longest else true) and c.elapsed >= 0.0
        }
    }
    requirement def <'R2'> Short :> Long {
        attribute :>> longest default = 5.0;
        attribute pause : Real default = 120.0;
    }
    requirement def <'R3'> Shorter :> Short {
        attribute :>> longest default = 2.0;
    }
}
