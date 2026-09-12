"""Exact replay for the endpoint/Kummer field-descent countercontrol."""

from sympy import I, Rational, expand, limit, oo, series, symbols


def main():
    x, y, Y, u = symbols("x y Y u")

    A = x
    B = y + x**6 + Rational(3, 2) * x**2
    jacobian = expand(A.diff(x) * B.diff(y) - A.diff(y) * B.diff(x))
    assert jacobian == 1

    # The exact endpoint Laurent tail after x=1/u.
    tail_at_infinity = u**-6 * (
        (1 + u**4) ** Rational(3, 2) - 1 - Rational(3, 2) * u**4
    )
    expansion = series(tail_at_infinity, u, 0, 10).removeO().expand()
    assert expansion == Rational(3, 8) * u**2 - Rational(1, 16) * u**6

    # sigma(Y)=iY fixes the Keller base and changes the retained expression.
    T = y + Y**6
    sigma_T = y - Y**6
    assert expand((I * Y) ** 4 - Y**4) == 0
    assert expand((I * Y) ** 6 + Y**6) == 0
    assert expand(sigma_T - T) == -2 * Y**6

    # Endpoint symbols of x^4+1 are fourth powers at zero and infinity.
    radicand = x**4 + 1
    assert radicand.subs(x, 0) == 1**4
    assert limit(radicand / x**4, x, oo) == 1**4

    print("Kummer endpoint-descent countercontrol: exact replay passed")
    print("Keller Jacobian: 1")
    print("infinity tail: 3/8*u^2 - 1/16*u^6 + O(u^10)")
    print("deck difference: -2*Y^6 != 0")


if __name__ == "__main__":
    main()
