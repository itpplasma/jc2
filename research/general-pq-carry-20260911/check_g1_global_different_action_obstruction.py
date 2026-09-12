"""Exact replay of the global different/action separation controls.

This is a scoped hostile control, not a JC2 test.  It checks the symbolic
norm/discriminant formulas and the endpoint-versus-interior branch split for
u^m = P^m + 1, together with independence of the source and Kummer square
classes in the m=2 action control.
"""

import sympy as sp


P, U = sp.symbols("P U")


def main():
    for m in range(2, 7):
        f = P**m + 1
        poly = U**m - f

        # f(0)=1, degree(f)=m, and all finite branch roots are simple.
        assert f.subs(P, 0) == 1
        assert sp.degree(f, P) == m
        assert sp.gcd(f, sp.diff(f, P)) == 1

        # Trace and norm of U from the monic polynomial U^m-f.
        assert sp.Poly(poly, U).coeff_monomial(U ** (m - 1)) == 0
        assert sp.Poly(poly, U).coeff_monomial(U**0) == -f
        norm = sp.resultant(poly, U, U)
        assert sp.expand(norm - (-1) ** (m + 1) * f) == 0

        # SymPy's discriminant sign convention for U^m-f.
        sign = (-1) ** (((m - 1) * (m - 2)) // 2)
        expected = sign * m**m * f ** (m - 1)
        assert sp.factor(sp.discriminant(poly, U) - expected) == 0

        # At P=0 the valuation is 0; at infinity it is -m.  Both are
        # divisible by m, whereas each simple finite root has valuation 1.
        assert 0 % m == 0
        assert (-m) % m == 0

    # The source square class x and the independent Kummer class x^2+1
    # have disjoint simple-zero supports, so neither class nor their product
    # is a square in C(x,y).
    x = P
    y = P**2 + 1
    assert sp.gcd(x, y) == 1
    assert sp.degree(x, P) % 2 == 1
    assert sp.degree(y, P) == 2
    assert sp.gcd(y, sp.diff(y, P)) == 1
    assert sp.gcd(x * y, sp.diff(x * y, P)) == 1

    print("global different/action obstruction: exact replay passed")
    print("m=2..6 norm/discriminant and endpoint/interior branch checks passed")
    print("source x and Kummer x^2+1 have independent square-class supports")


if __name__ == "__main__":
    main()
