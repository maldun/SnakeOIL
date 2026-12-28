package newton_action {
    private import ScalarValues::*;
    calc def next_guess { in a : Real; in x : Real; return : Real = (x + a / x) / 2; }
    calc def good_enough { in a : Real; in tol : Real; in x : Real; return : Boolean = x * x - a <= tol * a; }
    action def NewtonRoot {
        in a : Real; in first_guess : Real; in tol : Real; in max_steps : Natural;
        out root : Real[0..1];
        attribute x : Real := first_guess;
        attribute steps : Natural := 0;
        first start;
        then while not good_enough(a, tol, x) and steps < max_steps {
            assign x := next_guess(a, x);
            then assign steps := steps + 1;
        }
        then assign root := if good_enough(a, tol, x) ? x else null;
        then done;
    }
}
