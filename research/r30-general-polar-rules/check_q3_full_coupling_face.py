#!/usr/bin/env python3
"""Exact replay of the q=3 leading full-P,Q face coupling.

The replay checks the weighted Jacobian coefficient, the complete s=3
coefficient elimination, the alpha=0 degree-drop branch, and the general
power-family identity. It is not a universal source-to-chart proof.
"""
from __future__ import annotations

import sympy as sp


T, Z = sp.symbols("T Z")
p0, p1, beta = sp.symbols("p0 p1 beta")
q0, q1, q2 = sp.symbols("q0 q1 q2")
alpha = sp.symbols("alpha")


def relation(cp: sp.Expr, cq: sp.Expr, s: int) -> sp.Expr:
    return sp.factor(s*sp.diff(cp, Z)*cq - 2*cp*sp.diff(cq, Z))


def source_face_support() -> None:
    p_face = [(i, j) for i in range(5) for j in range(7)
              if i - 2*j == -8]
    q_face = [(i, j) for i in range(7) for j in range(10)
              if i - 2*j == -12]
    assert p_face == [(0, 4), (2, 5), (4, 6)]
    assert q_face == [(0, 6), (2, 7), (4, 8), (6, 9)]
    # The rectangles themselves also permit lower-weight monomials.  The
    # leading-face inequalities in the note are therefore hypotheses, not a
    # conclusion of support enumeration.
    p_lower = [(i, j) for i in range(5) for j in range(7)
               if i - 2*j < -8]
    q_lower = [(i, j) for i in range(7) for j in range(10)
               if i - 2*j < -12]
    assert p_lower and q_lower


def leading_determinant() -> None:
    cp = p0*Z**-4 + p1*Z**-3 + Z**-2
    cq = q0*Z**-6 + q1*Z**-5 + q2*Z**-4 + beta*Z**-3
    p_face = T**-8*cp
    q_face = T**-12*cq
    jac_xy = sp.expand(
        T**2*Z*(sp.diff(p_face, T)*sp.diff(q_face, Z)
               - sp.diff(p_face, Z)*sp.diff(q_face, T))
    )
    assert sp.factor(T**19*jac_xy - 4*Z*relation(cp, cq, 3)) == 0


def s3_elimination() -> dict[str, sp.Expr]:
    cp = p0*Z**-4 + p1*Z**-3 + Z**-2
    cq = q0*Z**-6 + q1*Z**-5 + q2*Z**-4 + beta*Z**-3
    numerator = sp.expand(Z**10*relation(cp, cq, 3))
    coefficients = [
        sp.factor(numerator.coeff(Z, 3)),
        sp.factor(numerator.coeff(Z, 2)),
        sp.factor(numerator.coeff(Z, 1)),
        sp.factor(numerator.coeff(Z, 0)),
    ]
    expected = [
        -3*beta*p1 + 2*q2,
        -6*beta*p0 - p1*q2 + 4*q1,
        -4*p0*q2 + p1*q1 + 6*q0,
        -2*p0*q1 + 3*p1*q0,
    ]
    assert coefficients == [sp.factor(item) for item in expected]

    q2_value = sp.Rational(3, 2)*beta*p1
    q1_value = sp.Rational(3, 2)*beta*p0 + sp.Rational(3, 8)*beta*p1**2
    q0_value = (
        sp.Rational(3, 4)*beta*p0*p1
        - sp.Rational(1, 16)*beta*p1**3
    )
    residual = sp.factor(coefficients[3].subs(
        {q2: q2_value, q1: q1_value, q0: q0_value},
        simultaneous=True,
    ))
    assert sp.factor(
        residual + 3*beta*(p0 - p1**2/sp.Integer(4))**2
    ) == 0

    return {
        "q2": q2_value,
        "q1": q1_value,
        "q0": q0_value,
        "residual": residual,
    }


def face_branches() -> None:
    cp_power = Z**-4*(Z - alpha)**2
    cq_power = beta*Z**-6*(Z - alpha)**3
    assert relation(cp_power, cq_power, 3) == 0
    assert sp.expand(
        (p0*Z**-4 + p1*Z**-3 + Z**-2).subs(
            {p0: alpha**2, p1: -2*alpha}
        ) - cp_power
    ) == 0
    assert sp.expand(
        (q0*Z**-6 + q1*Z**-5 + q2*Z**-4 + beta*Z**-3).subs(
            {q0: -beta*alpha**3,
             q1: 3*beta*alpha**2,
             q2: -3*beta*alpha},
            simultaneous=True,
        ) - cq_power
    ) == 0

    # alpha=0 is the monomial branch, with no root in C*.
    assert sp.expand(cp_power.subs(alpha, 0) - Z**-2) == 0
    assert sp.expand(cq_power.subs(alpha, 0) - beta*Z**-3) == 0

    # A non-square degree-one face cannot satisfy the leading equation.
    bad = relation(
        Z**-4*(1 + Z),
        beta*Z**-6*(Z + 1)**3,
        3,
    )
    assert bad != 0


def general_power_identity() -> None:
    for s in (3, 5, 7):
        cp = Z**-4*(Z - alpha)**2
        cq = beta*Z**(-2*s)*(Z - alpha)**s
        assert relation(cp, cq, s) == 0
        assert sp.expand(
            sp.Poly(sp.expand(Z**(2*s)*cq), Z).LC() - beta
        ) == 0


def main() -> int:
    source_face_support()
    leading_determinant()
    eliminated = s3_elimination()
    face_branches()
    general_power_identity()
    print("PASS q=3 full P,Q leading-face coupling")
    print("s=3 elimination:", eliminated)
    print("dichotomy: alpha!=0 square face; alpha=0 monomial face")
    print("leading-face absence is a source hypothesis; direct m=1 residual and retained-prefix bridge: OPEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
