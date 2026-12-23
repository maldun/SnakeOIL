package newton_calc {
    private import ScalarValues::*;
    calc def next_guess { in a : Real; in x : Real; return : Real = (x + a / x) / 2; }
    calc def good_enough { in a : Real; in tol : Real; in x : Real; return : Boolean = x * x - a <= tol * a; }
    calc def guesses { in a : Real; in first_guess : Real; in n : Natural;
        return : Real = if n == 0 ? first_guess else next_guess(a, guesses(a, first_guess, n - 1)); }
    calc def search { in a : Real; in first_guess : Real; in tol : Real; in left : Natural; in n : Natural;
        return : Real[0..1] = if left == 0 ? null
            else if good_enough(a, tol, guesses(a, first_guess, n)) ? guesses(a, first_guess, n)
            else search(a, first_guess, tol, left - 1, n + 1); }
    calc def NewtonRoot {
        doc /* Square root of a by Newton's method. */
        in a : Real; in first_guess : Real; in tol : Real; in max_steps : Natural;
        return root : Real[0..1] = search(a, first_guess, tol, max_steps + 1, 0);
    }
    requirement def result_is_good {
        subject m : NewtonRoot;
        assume constraint { m.a > 0 and m.tol > 0 and m.first_guess > 0 and m.first_guess * m.first_guess >= m.a }
        require constraint { m.root == null or m.root * m.root <= m.a * (1 + m.tol) }
    }
    requirement def converges {
        subject m : NewtonRoot;
        in n : Natural;
        attribute x : Real = guesses(m.a, m.first_guess, n);
        assume constraint { m.a > 0 and m.first_guess > 0 and m.first_guess * m.first_guess >= m.a }
        require constraint { (x * x - m.a) * 4 ** n <= m.first_guess * m.first_guess - m.a }
    }
}
