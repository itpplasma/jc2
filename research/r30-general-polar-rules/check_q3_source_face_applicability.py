#!/usr/bin/env python3
"""Exact controls for 96-q3-source-face-applicability-audit.md.

The script checks the actual-scale top-row lattice, explicit advertised-box
degree drops, the packet lambda=0 specialization, and the nonconstant-prefix
toric control.  These controls are deliberately not Keller pairs.
"""

from math import gcd

import sympy as sp


def require(condition, message):
    if not condition:
        raise AssertionError(message)


x, y, t, Z, s = sp.symbols("x y t Z s")


def jacobian(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                     - sp.diff(P, y) * sp.diff(Q, x))


def check_actual_top_row():
    H = x**2 * y**3
    for degree in range(1, 61):
        monomials = [(i, degree - i) for i in range(degree + 1)]
        kernel = [(i, j) for i, j in monomials if 2 * j - 3 * i == 0]
        if kernel:
            require(degree % 5 == 0, "top-row degree is not a multiple of five")
            m = degree // 5
            require(kernel == [(2 * m, 3 * m)], "top-row kernel lattice")
            monomial = x ** (2 * m) * y ** (3 * m)
            require(
                sp.expand(
                    sp.diff(H, x) * sp.diff(monomial, y)
                    - sp.diff(H, y) * sp.diff(monomial, x)
                ) == 0,
                "top-row kernel monomial",
            )
    for m in range(1, 31):
        if gcd(10, 5 * m) == 5:
            require(m % 2 == 1, "reduced r=2 parity")


def check_advertised_degree_drop():
    H0 = x**2 * y**3 - y**2
    P0 = sp.expand(H0**2 + x)
    for k in (1, 2, 3):
        Q_shadow = sp.expand(P0**k)
        advertised = 2 * k + 1
        Q_poly = sp.Poly(Q_shadow, x, y)
        require(Q_poly.degree(x) <= 2 * advertised, "degree-drop x support")
        require(Q_poly.degree(y) <= 3 * advertised, "degree-drop y support")
        require(
            Q_poly.coeff_monomial(
                x ** (2 * advertised) * y ** (3 * advertised)
            ) == 0,
            "advertised northeast corner should drop",
        )
        require(jacobian(P0, Q_shadow) == 0, "common-power shadow Jacobian")


def check_packet_lambda_zero():
    # This is the packet-13 specialization a_i=b_i=c_i=d0=0.
    Psi_zero = y**6 - 2 * s**2 * y**5 + s**4 * y**4
    P_zero = sp.expand(x**4 * Psi_zero.subs(s, 1 / x))
    require(
        P_zero == sp.expand((x**2 * y**3 - y**2) ** 2),
        "packet lambda=0 specialization",
    )
    P_poly = sp.Poly(P_zero, x, y)
    require(P_poly.degree(x) == 4 and P_poly.degree(y) == 6, "packet support")
    require(P_poly.coeff_monomial(x**4 * y**6) == 1, "packet corner")
    b1, d0 = sp.symbols("b1 d0")
    lam = b1 + d0
    require(lam.subs({b1: 0, d0: 0}) == 0, "packet residual specialization")


def check_nonconstant_prefix():
    K = y**2 * (x**2 * y - 1) + y + x * y
    P_prefix = sp.expand(K**2 + K + x)
    P_poly = sp.Poly(P_prefix, x, y)
    require(P_poly.degree(x) == 4 and P_poly.degree(y) == 6, "prefix support")
    require(P_poly.coeff_monomial(x**4 * y**6) == 1, "prefix corner")

    toric_K = sp.expand(
        t**4 * K.subs({x: t * Z, y: t**-2 / Z}, simultaneous=True)
    )
    expected = (Z - 1) / Z**2 + t**2 / Z + t**3
    require(sp.simplify(toric_K - expected) == 0, "prefix toric identity")

    a2, a3 = sp.symbols("a2 a3")
    root_shift = a2 * t**2 + a3 * t**3
    root_equation = sp.series(
        root_shift / (1 + root_shift)**2
        + t**2 / (1 + root_shift) + t**3,
        t,
        0,
        4,
    ).removeO().expand()
    require(root_equation.coeff(t, 2) == a2 + 1, "prefix t^2 recurrence")
    require(root_equation.coeff(t, 3) == a3 + 1, "prefix t^3 recurrence")
    require(
        root_equation.subs({a2: -1, a3: -1}) == 0,
        "nonconstant prefix coefficients",
    )

    # A diagonal scaling cannot annihilate a nonzero prefix coefficient.
    alpha, aa, bb, c = sp.symbols("alpha aa bb c", nonzero=True)
    ell = 2
    T = sp.symbols("T")
    h = alpha + c * T**ell
    h_new = sp.expand(alpha**-1 * h.subs(T, t / (aa * bb)))
    expected_coeff = c / (alpha * (aa * bb)**ell)
    require(h_new.coeff(t, ell) == expected_coeff, "diagonal prefix law")


def main():
    check_actual_top_row()
    print("PASS actual top-row lattice and reduced r=2 parity")
    check_advertised_degree_drop()
    print("PASS advertised-box degree-drop common-power shadows")
    check_packet_lambda_zero()
    print("PASS packet lambda=b1+d0 zero specialization")
    check_nonconstant_prefix()
    print("PASS nonconstant-prefix toric control and diagonal law")
    print("scope: source-faithful actual-scale lemma plus non-Keller boundaries")


if __name__ == "__main__":
    main()
