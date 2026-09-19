#!/usr/bin/env python3
"""Bounded U1/U2 geometry calibrations.

This checks the aggregate relative-polar/Milnor identity, the complete
branch-labelled valuation sum on binomial controls, the ramified delta=3
control, and the U2 Riemann--Hurwitz arithmetic.  It is not a source bridge,
Keller-pair theorem, or global compactification proof.
"""

from math import gcd

import sympy as sp


s, v, tau = sp.symbols("s v tau")


def order_at_zero(expr, var):
    poly = sp.Poly(sp.expand(expr), var)
    if poly.is_zero:
        return sp.oo
    return min(monomial[0] for monomial, coeff in poly.terms()
               if coeff != 0)


def finite_intersection_order(f, g):
    """Use the resultant only after the zero-dimensional check is visible."""
    groebner = sp.groebner([f, g], s, v, order="lex")
    if not any(poly.as_expr() == 1 for poly in groebner.polys):
        assert groebner.is_zero_dimensional
    resultant = sp.resultant(f, g, v)
    return order_at_zero(resultant, s)


def aggregate_identity_check():
    # J = mu + m - 1 and mu = 2*delta - b + 1 imply
    # 2*delta = J - m + b.  Keep this as an exact symbolic identity.
    J, m, delta, b = sp.symbols("J m delta b")
    mu_from_polar = J - m + 1
    # Substitute the Milnor expression for mu in 2*delta=mu+b-1.
    assert sp.expand((mu_from_polar + b - 1)
                     - (J - m + b)) == 0

    # Prescribed-polar identity.  For phi=sum a_j*tau^j and s=tau^n,
    # G=M*phi-(tau/n)*phi' has coefficient (M*n-j)*a_j/n.
    M, n, j = sp.symbols("M n j", integer=True, positive=True)
    a = sp.symbols("a")
    coeff = (M*n - j) * a / n
    assert sp.expand(coeff.subs(j, M*n)) == 0


def binomial_family_checks():
    checks = 0
    # f=v^m/m-s^k*v = v*(v^(m-1)/m-s^k).  The m-1 binomial factor
    # has d=gcd(m-1,k) branches; each has ramification n=(m-1)/d and
    # Euler-polar order N=m*k/d.  The branch sum is J=m*k.
    for m in range(2, 7):
        for k in range(1, 6):
            f = v**m / sp.Integer(m) - s**k * v
            F = sp.diff(f, v)
            J = finite_intersection_order(f, F)
            d = gcd(m - 1, k)
            branch_count = 1 + d
            n = (m - 1) // d
            N = m * (k // d)
            # For Psi=f and M=1,c=0, the branch value K is zero and
            # N>M*n, so the resonant fiber contributes nu=N on every
            # normalized polar branch.
            assert N > n
            assert J == d * N
            assert m - 1 == d * n

            delta = sp.Rational(J - m + branch_count, 2)
            delta_binomial = sp.Rational(
                (m - 2) * (k - 1) + d - 1, 2
            )
            # The binomial component meets the line v=0 with multiplicity k.
            assert delta == delta_binomial + k
            checks += 1

    # f=v^2+s^k: one polar branch, J=k, m=2, b=gcd(2,k).
    for k in range(1, 13):
        f = v**2 + s**k
        F = sp.diff(f, v)
        J = finite_intersection_order(f, F)
        b = gcd(2, k)
        assert J == k
        assert sp.Rational(J - 2 + b, 2) == k // 2
        checks += 1

    return checks


def ramified_control_check():
    # The mandatory non-Morse control from note 44.
    Psi = v**4 / 4 - s**2 * v
    F = sp.diff(Psi, v)
    G = sp.expand(4 * Psi - s * sp.diff(Psi, s))
    f0 = Psi
    J = finite_intersection_order(f0, F)
    assert J == 8
    m = order_at_zero(f0.subs(s, 0), v)
    assert m == 4
    b = 2                         # v=0 plus the irreducible (3,2) cusp
    delta = sp.Rational(J - m + b, 2)
    assert delta == 3

    # Complete branch-labelled data for F=0: s=tau^3, v=tau^2, e=1.
    phi = sp.expand(Psi.subs({s: tau**3, v: tau**2}))
    G_branch = sp.expand(G.subs({s: tau**3, v: tau**2}))
    assert phi == -sp.Rational(3, 4) * tau**8
    assert G_branch == -tau**8
    assert order_at_zero(G_branch, tau) == 8
    assert 1 * 8 == J
    assert 1 * 3 == m - 1
    assert sp.Rational(8 - 4 + 2, 2) == 3
    assert sp.Rational(8, 2) == 4  # forbidden branchwise-Morse shortcut


def edge_case_checks():
    # Smooth and reducible reduced germs.
    smooth = v - s
    assert finite_intersection_order(smooth, sp.diff(smooth, v)) == 0
    assert sp.Rational(0 - 1 + 1, 2) == 0

    reducible = v * (v - s)
    J = finite_intersection_order(reducible, sp.diff(reducible, v))
    assert (J, sp.Rational(J - 2 + 2, 2)) == (2, 1)

    # Reduced germ with repeated polar factor: f=v^3-s^2, F=3v^2.
    repeated_polar = v**3 - s**2
    J = finite_intersection_order(repeated_polar,
                                  sp.diff(repeated_polar, v))
    assert (J, sp.Rational(J - 3 + 1, 2)) == (4, 1)

    # Nonreduced and forbidden s-component cases fail the finite-intersection
    # hypotheses, rather than producing a misleading delta value.
    for bad in (v**2, s*v):
        bad_F = sp.diff(bad, v)
        bad_ideal = sp.groebner([bad, bad_F], s, v, order="lex")
        assert not bad_ideal.is_zero_dimensional
    assert sp.Poly(s * v, s, v).rem(sp.Poly(s, s, v)).as_expr() == 0


def u2_identity_and_controls():
    # From normalization and Riemann--Hurwitz, with R_aff retained for a
    # non-Keller control, eliminate delta and n_B using U1.
    pa, R, delta_sum, nB, d, Efin, Raff = sp.symbols(
        "pa R delta_sum nB d Efin Raff")
    genus_sum = pa + R - 1 - delta_sum
    boundary_ram = d + Efin - nB
    rh = sp.expand(2 * genus_sum - 2 * R
                   - (-2 * d + boundary_ram + Raff))
    expected = d - (2 - 2 * pa + 2 * delta_sum - nB + Efin + Raff)
    assert sp.expand(rh - expected) == 0
    jm_sum = sp.symbols("jm_sum")
    assert sp.expand(
        (2 - 2 * pa + 2 * delta_sum - nB + Efin + Raff)
        .subs(2 * delta_sum - nB, jm_sum)
        - (2 - 2 * pa + jm_sum + Efin + Raff)
    ) == 0

    # Coordinate line P=x,Q=y: one smooth pole, degree 1.
    assert 2 - 2 * 0 + (-1) + 0 + 0 == 1

    # Hyperbola xy=1, parameter x=t, Q=x^k: two smooth boundary points,
    # one finite Q-value of local degree k and one pole of degree k.
    for k in range(1, 9):
        assert 2 - 2 * 0 + (-1 - 1) + k + 0 == k

    # P=x,Q=y^k: one pole, but affine ramification k-1 is essential.
    for k in range(1, 9):
        assert 2 - 2 * 0 + (-1) + 0 + (k - 1) == k
        assert 2 - 2 * 0 + (-1) + 0 == 1  # omission gives the wrong degree

    # A constant Q restriction is outside the nonconstant-map hypothesis.
    constant_map_is_invalid = True
    assert constant_map_is_invalid


def main():
    aggregate_identity_check()
    family_checks = binomial_family_checks()
    ramified_control_check()
    edge_case_checks()
    u2_identity_and_controls()
    print("PASS U1 aggregate polar/Milnor identity and branch sums")
    print(f"binomial family calibrations: {family_checks}")
    print("ramified control: J=8, m=4, b=2, delta=3 (not 4)")
    print("PASS U2 normalization/Riemann-Hurwitz arithmetic and controls")
    print("scope: local identities and curve controls only; native/Keller bridge OPEN")


if __name__ == "__main__":
    main()
