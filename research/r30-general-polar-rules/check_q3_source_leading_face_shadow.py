#!/usr/bin/env python3
"""Exact q=3 leading-face/source-bridge shadow controls.

This checker keeps the full inhomogeneous Jacobian identity in the native
rectangle, but only to a prescribed finite depth.  It also records the
nominal-mate degree-drop (beta=0) embedding and a nonconstant-prefix P-only
control.  No control asserted here is a Keller pair.
"""
from __future__ import annotations

import math
import sympy as sp


x, y, z, Z, t, W, u = sp.symbols("x y z Z t W u")


def jacobian(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                     - sp.diff(P, y) * sp.diff(Q, x))


def support(poly, xmax, ymax):
    return all(0 <= i <= xmax and 0 <= j <= ymax
               for (i, j), _ in sp.Poly(sp.expand(poly), x, y).terms())


def min_weight(poly):
    return min(i - 2 * j
               for (i, j), _ in sp.Poly(sp.expand(poly), x, y).terms())


def toric_face(poly):
    terms = sp.Poly(sp.expand(poly), x, y).terms()
    w0 = min(i - 2 * j for (i, j), _ in terms)
    return sp.expand(sum(coef * Z**(i - j)
                         for (i, j), coef in terms
                         if i - 2 * j == w0))


def c_j(j):
    return (-1)**j * sp.binomial(3 * j + 1, j)


def m_j(j):
    return 4 * j + 2


def s_j(j):
    return 9 * j + 5


def shadow_term(j, P, H):
    M = m_j(j)
    return sp.expand(c_j(j) * sum(
        (-1)**ell * sp.binomial(M, ell) * P**(M - ell)
        * H**(j + 2 * ell + 1) / sp.Integer(j + 2 * ell + 1)
        for ell in range(M + 1)
    ))


def shadow_control(N):
    H = y**2 * (x**2 * y - 1)
    P = sp.expand(H**2 + x)
    Q = sp.expand(sum(shadow_term(j, P, H) for j in range(N + 1)))
    s_actual = s_j(N)
    F = z**2 * (z - 1)
    F_prime = sp.diff(F, z)
    target = sp.expand(F_prime * sum(c_j(j) * F**j
                                    for j in range(N + 1)))
    J = jacobian(P, Q)
    require(sp.factor(J - target.subs(z, x**2 * y)) == 0,
            f"full native Jacobian shadow identity N={N}")
    require(support(P, 4, 6), "P support")
    require(support(Q, 2 * s_actual, 3 * s_actual),
            f"Q support N={N}")
    require(sp.Poly(P, x, y).coeff_monomial(x**4 * y**6) == 1,
            "P northeast corner")
    beta = sp.Poly(Q, x, y).coeff_monomial(
        x**(2 * s_actual) * y**(3 * s_actual))
    require(beta != 0, f"nonzero actual Q corner N={N}")
    require(min_weight(P) == -8, f"P leading weight N={N}")
    require(sp.factor(toric_face(P) - (Z - 1)**2 / Z**4) == 0,
            f"finite P face N={N}")
    require(sp.factor(toric_face(Q)
                     - beta * (Z - 1)**s_actual / Z**(2 * s_actual)) == 0,
            f"finite Q face N={N}")

    w = sp.symbols("w")
    defect_z = sp.expand(target - 1)
    defect_at_face = sp.expand(defect_z.subs(z, 1 + w))
    require(all(defect_at_face.coeff(w, q) == 0 for q in range(N + 1)),
            f"inhomogeneous rows through N={N}")
    require(defect_at_face.coeff(w, N + 1) == -c_j(N + 1),
            f"first shadow defect N={N}")

    terminal = sp.factor(
        t**2 / (1 + t**4 * W)
        * defect_z.subs(z, 1 + t**4 * W)
    )
    numerator = sp.together(terminal).as_numer_denom()[0]
    valuation = min(m[0] for m, _ in sp.Poly(numerator, t).terms())
    require(valuation == 4 * N + 6,
            f"terminal transformed defect order N={N}")

    return {
        "N": N,
        "actual_scale": s_actual,
        "actual_beta": str(beta),
        "P_weight": min_weight(P),
        "terminal_defect_order": valuation,
    }


def degree_drop_control():
    H = y**2 * (x**2 * y - 1)
    P = sp.expand(H**2 + x)
    N = 0
    Q = sp.expand(shadow_term(N, P, H))
    actual = s_j(N)
    nominal = actual + 2
    require(math.gcd(2, nominal) == 1, "nominal odd degree-drop scale")
    require(support(Q, 2 * nominal, 3 * nominal),
            "degree-drop Q remains in nominal rectangle")
    require(sp.Poly(Q, x, y).coeff_monomial(
        x**(2 * nominal) * y**(3 * nominal)) == 0,
            "nominal beta=0")
    require(sp.Poly(Q, x, y).coeff_monomial(
        x**(2 * actual) * y**(3 * actual)) != 0,
            "actual lower Q corner remains nonzero")
    return {"actual_scale": actual, "nominal_scale": nominal,
            "nominal_beta": 0, "actual_beta_nonzero": True}


def first_row_control():
    s = 5
    beta = sp.symbols("beta", nonzero=True)
    b = x**2
    p0, p1, p2, p3, p4 = sp.symbols("p0:5")
    q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10 = sp.symbols("q0:11")
    p = sum(v * x**i for i, v in enumerate((p0, p1, p2, p3, p4)))
    q = sum(v * x**i for i, v in enumerate(
        (q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10)))
    P = b**2 * y**6 + p * y**5
    Q = beta * b**s * y**(3 * s) + q * y**(3 * s - 1)
    coefficient = sp.Poly(jacobian(P, Q), y).coeff_monomial(y**(3 * s + 4))
    d = 2 * q - beta * s * b**(s - 2) * p
    expected = -b * (3 * b * sp.diff(d, x)
                     - (3 * s - 1) * sp.diff(b, x) * d)
    require(sp.expand(coefficient - expected) == 0,
            "full first lower-y row")
    p_bad = sp.Integer(1)
    q_bad = sp.Rational(s, 2) * beta * b**(s - 2) * p_bad
    P_bad = b**2 * y**6 + p_bad * y**5
    Q_bad = beta * b**s * y**(3 * s) + q_bad * y**(3 * s - 1)
    require(sp.Poly(jacobian(P_bad, Q_bad), y)
            .coeff_monomial(y**(3 * s + 4)) == 0,
            "lower-weight first-row specialization")
    require(min_weight(P_bad) == -10 and min_weight(Q_bad) == -4 * s - 2,
            "first-row lower weights")
    return {"s": s, "P_weight": -10, "Q_weight": -4 * s - 2,
            "full_J1_status": "only this row; later rows unresolved"}


def lower_prefix_control():
    H = y**2 * (x**2 * y - 1)
    K = sp.expand(H + y + x * y)
    P = sp.expand(K**2 + K + x)
    require(support(P, 4, 6), "lower-prefix P support")
    require(sp.Poly(P, x, y).coeff_monomial(x**4 * y**6) == 1,
            "lower-prefix corner")
    chart = sp.cancel(K.subs({x: t * Z, y: t**-2 / Z}, simultaneous=True)
                      * t**4)
    require(sp.cancel(chart - ((Z - 1) / Z**2 + t**2 / Z + t**3)) == 0,
            "lower-prefix chart")
    u0 = -t**2 - t**3
    E = u / (1 + u)**2 + t**2 / (1 + u) + t**3
    residual = sp.factor(sp.together(E.subs(u, u0)))
    numerator = sp.fraction(sp.cancel(residual))[0]
    require(min(m[0] for m, _ in sp.Poly(numerator, t).terms()) == 4,
            "nonconstant prefix begins at order four residual")
    basis = sp.groebner([sp.diff(P, x), sp.diff(P, y)], x, y, order="lex")
    require(basis.is_zero_dimensional and basis.reduce(sp.Integer(1))[1] != 0,
            "lower-prefix P has an affine critical point")
    return {"prefix": "Z=1-t^2-t^3+O(t^4)",
            "critical_point_certificate": True,
            "keller_mate": False}


def require(condition, label):
    if not bool(condition):
        raise AssertionError(label)


def main():
    shadows = [shadow_control(N) for N in (0, 2, 4)]
    print("PASS q=3 source-leading-face shadow controls")
    print("finite-depth full-J shadows:", shadows)
    print("degree-drop control:", degree_drop_control())
    print("first-row lower-band control:", first_row_control())
    print("lower-prefix control:", lower_prefix_control())
    print("scope: source-shaped finite shadows; no legal Keller source")


if __name__ == "__main__":
    main()
