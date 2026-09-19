#!/usr/bin/env python3
"""Exact bounded checker for the q=3 source-side leading-face obstruction.

This is a source-row and hostile-control oracle.  It does not assert that a
Keller pair exists: the controls deliberately have J=0, and the checker
asserts the missing constant J=1 equation.
"""

import sympy as sp


x, y, z = sp.symbols("x y z")
beta = sp.symbols("beta", nonzero=True)


def check(label, condition):
    if not bool(condition):
        raise AssertionError(label)
    print(f"PASS {label}")


def jacobian(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                     - sp.diff(P, y) * sp.diff(Q, x))


def min_weight(poly):
    terms = sp.Poly(sp.expand(poly), x, y).terms()
    return min(i - 2 * j for (i, j), _ in terms)


def weighted_face(poly):
    terms = sp.Poly(sp.expand(poly), x, y).terms()
    w0 = min(i - 2 * j for (i, j), _ in terms)
    return sp.expand(sum(coef * z ** (i - j)
                         for (i, j), coef in terms
                         if i - 2 * j == w0))


def rectangular_support(poly, xmax, ymax):
    for (i, j), _ in sp.Poly(sp.expand(poly), x, y).terms():
        if not (0 <= i <= xmax and 0 <= j <= ymax):
            return False
    return True


def edge_row_replay():
    """Replay [y^(3s+4)]J = -b(3bd'-(3s-1)b'd) at one legal s."""
    s = 5
    b = x ** 2
    p0, p1, p2, p3, p4 = sp.symbols("p0:5")
    q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10 = sp.symbols("q0:11")
    p = p0 + p1 * x + p2 * x ** 2 + p3 * x ** 3 + p4 * x ** 4
    q = sum(qi * x ** i for i, qi in enumerate(
        (q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10)))
    P = b ** 2 * y ** 6 + p * y ** 5
    Q = beta * b ** s * y ** (3 * s) + q * y ** (3 * s - 1)
    coefficient = sp.Poly(jacobian(P, Q), y).coeff_monomial(y ** (3 * s + 4))
    d = 2 * q - beta * s * b ** (s - 2) * p
    expected = -b * (3 * b * sp.diff(d, x) - (3 * s - 1) * sp.diff(b, x) * d)
    check("full_first_y_row_identity_s5", sp.expand(coefficient - expected) == 0)

    # The bad lower-band specialization is still an exact zero of this full
    # row, with both coefficient degrees inside their native rectangles.
    p_bad = sp.Integer(1)
    q_bad = sp.Rational(s, 2) * beta * b ** (s - 2) * p_bad
    P_bad = b ** 2 * y ** 6 + p_bad * y ** 5
    Q_bad = beta * b ** s * y ** (3 * s) + q_bad * y ** (3 * s - 1)
    bad_coefficient = sp.Poly(jacobian(P_bad, Q_bad), y).coeff_monomial(
        y ** (3 * s + 4))
    check("d1_zero_specialization", sp.expand(bad_coefficient) == 0)
    check("bad_p1_degree_is_legal", sp.degree(p_bad, x) <= 4)
    check("bad_q1_degree_is_legal", sp.degree(q_bad, x) <= 2 * s)
    check("bad_P_weight", min_weight(P_bad) == -10 and min_weight(P_bad) < -8)
    check("bad_Q_weight", min_weight(Q_bad) == -4 * s - 2 and
          min_weight(Q_bad) < -4 * s)

    # The ODE has no nonzero polynomial mode: 3m=2(3s-1) has no integral m.
    check("b_x2_ode_has_no_polynomial_mode",
          (2 * (3 * s - 1)) % 3 != 0)


def common_power_controls():
    s = 5
    H = x ** 2 * y ** 3

    R0 = H + y
    P0 = sp.expand(R0 ** 2)
    Q0 = sp.expand(R0 ** s)
    check("R0_support", rectangular_support(P0, 4, 6) and
          rectangular_support(Q0, 2 * s, 3 * s))
    check("R0_corner_coefficients",
          sp.Poly(P0, x, y).coeff_monomial(x ** 4 * y ** 6) == 1 and
          sp.Poly(Q0, x, y).coeff_monomial(x ** (2 * s) * y ** (3 * s)) == 1)
    check("R0_full_jacobian_zero", jacobian(P0, Q0) == 0)
    check("R0_keller_endpoint_defect", jacobian(P0, Q0) - 1 == -1)
    check("R0_weights", min_weight(P0) == -8 and min_weight(Q0) == -20)
    check("R0_P_face_monomial_no_nonzero_root",
          weighted_face(P0) == z ** (-2) and
          sp.simplify(z ** 2 * weighted_face(P0)) == 1)

    Rminus = H + y ** 3
    Pminus = sp.expand(Rminus ** 2)
    Qminus = sp.expand(Rminus ** s)
    check("Rminus_support", rectangular_support(Pminus, 4, 6) and
          rectangular_support(Qminus, 2 * s, 3 * s))
    check("Rminus_corner_coefficients",
          sp.Poly(Pminus, x, y).coeff_monomial(x ** 4 * y ** 6) == 1 and
          sp.Poly(Qminus, x, y).coeff_monomial(x ** (2 * s) * y ** (3 * s)) == 1)
    check("Rminus_full_jacobian_zero", jacobian(Pminus, Qminus) == 0)
    check("Rminus_keller_endpoint_defect", jacobian(Pminus, Qminus) - 1 == -1)
    check("Rminus_weight_failure", min_weight(Pminus) == -12 and
          min_weight(Qminus) == -30)
    check("Rminus_P_face_monomial_no_nonzero_root",
          weighted_face(Pminus) == z ** (-6) and
          sp.simplify(z ** 6 * weighted_face(Pminus)) == 1)


if __name__ == "__main__":
    edge_row_replay()
    common_power_controls()
    print("PASS: q=3 source leading-face obstruction checks")
