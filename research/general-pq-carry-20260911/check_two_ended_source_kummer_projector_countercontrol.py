"""Exact replay of the smallest two-ended source/Kummer countercontrol."""

from sympy import Rational, cancel, diff, series, sqrt, symbols


def main():
    x, y, Y, z, t, u, r, q = symbols("x y Y z t u r q")

    # Genuine plane Keller pair and all four polynomial inverse identities.
    A = x
    B = y + x
    g1 = r
    g2 = q - r
    assert diff(A, x) * diff(B, y) - diff(A, y) * diff(B, x) == 1
    assert g1.subs({r: A, q: B}) == x
    assert g2.subs({r: A, q: B}) == y
    assert A.subs({x: g1, y: g2}) == r
    assert B.subs({x: g1, y: g2}) == q

    # Auxiliary Kummer curve and complete retained element.
    T = y + Y
    assert T.as_poly(x, y, Y) is not None
    sigma_T = T.subs(Y, -Y)
    Pi1 = cancel((T - sigma_T) / 2)
    assert Pi1 == Y
    assert Pi1 != 0
    # Both selected endpoint expansions of S_-=Y-x.
    S = Y - x
    inf_branch = S.subs({x: 1 / u, Y: (1 / u) * sqrt(1 + u**2)})
    inf = series(inf_branch, u, 0, 7).removeO().expand()
    assert inf.coeff(u, 1) == Rational(1, 2)
    assert inf.coeff(u, 3) == Rational(-1, 8)
    assert inf.coeff(u, 5) == Rational(1, 16)

    zero_branch = S.subs(Y, sqrt(1 + x**2))
    zero = series(zero_branch, x, 0, 6).removeO().expand()
    assert zero.coeff(x, 0) == 1
    assert zero.coeff(x, 1) == -1
    assert zero.coeff(x, 2) == Rational(1, 2)
    assert zero.coeff(x, 4) == Rational(-1, 8)

    # Source chart: x=z^2, w=z*t, with the commuting source lift.
    source_T = (z * t) + Y
    assert cancel(source_T.subs({z: -z, t: -t}) - source_T) == 0
    source_A = t**4 + t**2
    assert cancel(source_A.subs({z: -z, t: -t}) - source_A) == 0

    # The coefficient u_2=1 is an exact allowed finite-support mode.
    u2 = 1
    uhat2 = z**2 * u2
    assert uhat2 == z**2  # x after x=z^2
    E_u2 = z * diff(u2, z)
    annihilated = (E_u2 + 2 * u2)
    annihilated = z * diff(annihilated, z)
    annihilated = z * diff(annihilated, z) - 2 * annihilated
    assert cancel(annihilated) == 0

    # Source and Kummer actions commute and the source action does not change
    # the nontrivial Kummer projection.
    source_Pi1 = cancel((source_T - source_T.subs(Y, -Y)) / 2)
    assert source_Pi1 == Y

    print("two-ended source/Kummer projector countercontrol: exact replay passed")
    print("Keller base: J=1 and four inverse identities verified")
    print("endpoint tails: infinity u/2-u^3/8+u^5/16; zero 1-x+x^2/2-x^4/8")
    print("source Euler annihilator: (E+2)E(E-2)u_2=0 for u_2=1")
    print("nontrivial deck projection: Pi_1(T)=Y")


if __name__ == "__main__":
    main()
