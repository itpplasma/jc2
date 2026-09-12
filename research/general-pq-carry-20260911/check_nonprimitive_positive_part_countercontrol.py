"""Exact replay for the nonprimitive positive-part countercontrol."""

from sympy import Rational, diff, expand, gcd, series, symbols


def main():
    t, u = symbols("t u")
    J = t**4 + t + 1

    # Squarefree J is not a proper power in C[t].
    assert gcd(J, diff(J, t)) == 1

    # d=4, e=2 gives d0=2, so r=1 is outside d0*Z.
    d, e, r = 4, 2, 1
    assert d // gcd(d, e) == 2
    assert r % (d // gcd(d, e)) != 0

    # A0=J^4 and A0^(1/8)=J^(1/2), expanded at infinity.
    root = u**-2 * (1 + u**3 + u**4) ** Rational(1, 2)
    expansion = series(root, u, 0, 7).removeO().expand()
    expected = (
        u**-2
        + Rational(1, 2) * u
        + Rational(1, 2) * u**2
        - Rational(1, 8) * u**4
        - Rational(1, 4) * u**5
        - Rational(1, 8) * u**6
    )
    assert expansion == expected

    # The only negative-u term is u^-2, hence the polynomial part is t^2.
    assert expand(expansion.coeff(u, -2)) == 1
    assert expand(expansion.coeff(u, -1)) == 0

    print("nonprimitive positive-part countercontrol: exact replay passed")
    print("d0=2, r=1 is ineligible for the full-power lattice")
    print("[J^(1/2)]_+ = t^2 != 0")


if __name__ == "__main__":
    main()
