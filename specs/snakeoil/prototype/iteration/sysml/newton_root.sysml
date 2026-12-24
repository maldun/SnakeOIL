package newton_root {
    private import ScalarValues::*;
    private import ControlFunctions::*;
    private import SequenceFunctions::*;

    /* A calculation that calls itself has to stand outside the part and gets the inputs as parameters. */
    calc def NewtonRoot_next_guess { in a : Real; in x : Real; return : Real = (x + a / x) / 2; }
    calc def NewtonRoot_guess {
        in a : Real; in first_guess : Real; in n : Natural;
        return : Real = if n == 0 ? first_guess
            else NewtonRoot_next_guess(a, NewtonRoot_guess(a, first_guess, n - 1));
    }

    part def NewtonRoot {
        doc /* Square root of `a` by Newton's method. */

        in attribute a : Real;
        in attribute first_guess : Real;
        in attribute tol : Real;
        in attribute max_steps : Natural;

        constraint assumptions {
            a > 0 and tol > 0 and max_steps >= 0 and first_guess > 0
            and first_guess * first_guess >= a
        }

        calc next_guess { in x : Real; return : Real = NewtonRoot_next_guess(a, x); }

        calc good_enough {
            in x : Real;
            return : Boolean = -tol * a <= x * x - a and x * x - a <= tol * a;
        }

        /* Iteration: begins with first_guess, one step is next_guess, ends after max_steps steps. */
        attribute guesses : Real[1..*] ordered nonunique =
            (0..max_steps)->collect {in n : Natural; NewtonRoot_guess(a, first_guess, n)};

        out attribute root : Real[0..1] = guesses->selectOne {in x : Real; good_enough(x)};

        requirement stays_above {
            assume constraint { assumptions() }
            require constraint claim { guesses->forAll {in x : Real; x > 0 and x * x >= a} }
        }
        requirement converges {
            assume constraint { assumptions() }
            require constraint claim {
                (0..max_steps)->forAll {in n : Natural;
                    (guesses#(n + 1) * guesses#(n + 1) - a) * 4 ** n <= first_guess * first_guess - a}
            }
        }
        requirement result_is_good {
            assume constraint { assumptions() }
            require constraint claim {
                isEmpty(root) or (root > 0 and a <= root * root and root * root <= a * (1 + tol))
            }
        }
        requirement arrives {
            assume constraint { assumptions() }
            require constraint claim {
                first_guess * first_guess - a <= tol * a * 4 ** max_steps implies notEmpty(root)
            }
        }
    }
}
