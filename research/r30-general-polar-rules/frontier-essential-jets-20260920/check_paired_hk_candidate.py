#!/usr/bin/env python3
"""Exact audit of the paired-HK coefficient candidate.

The audit is deliberately scoped to the coefficient calculation stated in
the candidate.  It does not decide the global source-algebra adapter.
"""
from __future__ import annotations

import json
import platform

import sympy as s


def main() -> None:
    t, u = s.symbols("t u")
    p0, p1, p2 = s.symbols("p0 p1 p2")
    q0, q1, q2 = s.symbols("q0 q1 q2")
    p0t, p1t, p2t = s.symbols("p0t p1t p2t")
    q0t, q1t, q2t = s.symbols("q0t q1t q2t")

    # P_t Q_s-P_s Q_t at s^1.  This is the row the candidate says is zero.
    J1 = 2*p0t*q2 + p1t*q1 - p1*q1t - 2*p2*q0t
    # For theta=P dQ, Lambda_2=a_2-(1/2)(b_1)'.
    a2 = p0*q2t + p1*q1t + p2*q0t
    b1 = 2*p0*q2 + p1*q1
    lambda2 = s.expand(a2 - (2*p0t*q2 + 2*p0*q2t + p1t*q1 + p1*q1t)/2)
    assert s.expand(lambda2 + J1/2) == 0

    # A concrete formal coefficient tuple satisfies J1=0 but has
    # p0*q2'=1, so the candidate's displayed reduction is false.
    witness = {
        p0: 1, p1: 0, p2: 0, q0: 1, q1: 0,
        q2: t, p0t: 0, p1t: 0, p2t: 0,
        q0t: 0, q1t: 0, q2t: 1,
    }
    assert s.expand(J1.subs(witness)) == 0
    assert s.expand(lambda2.subs(witness)) == 0
    assert s.expand((p0*q2t).subs(witness)) == 1

    # Recompute the exact local surface chart from H A=s^2 and K A=t s,
    # rather than using the invalid inverse in the concurrent HK packet.
    N = 10
    H = u**2
    K = u*t
    for _ in range(8):
        A = (1 + K)**3 + 2*(1 + K)*H**2 + H**4
        H = s.series(u**2/A, u, 0, N).removeO().expand()
        K = s.series(u*t/A, u, 0, N).removeO().expand()
    A = s.series((1 + K)**3 + 2*(1 + K)*H**2 + H**4,
                 u, 0, N).removeO().expand()
    assert s.series(H*A-u**2, u, 0, 8).removeO().expand() == 0
    assert s.series(K*A-t*u, u, 0, 8).removeO().expand() == 0

    x = s.series((1 + K)/H, u, 0, 7).removeO().expand()
    y = s.series(u/H**2, u, 0, 7).removeO().expand()
    R0 = s.Rational(3, 5)*x*y - s.Rational(8, 5)*y*H
    alpha_t = s.series(x*s.diff(y, t) - s.diff(R0, t), u, 0, 3).removeO().expand()
    alpha_u = s.series(x*s.diff(y, u) - s.diff(R0, u), u, 0, 2).removeO().expand()
    assert alpha_t.coeff(u, 0) == s.Rational(8, 5)
    assert alpha_t.coeff(u, 1) == -s.Rational(16, 5)*t
    assert alpha_t.coeff(u, 2) == s.Rational(96, 5)*t**2
    assert alpha_u.coeff(u, 0) == -s.Rational(8, 5)*t**2
    assert alpha_u.coeff(u, 1) == s.Rational(64, 5)*t**3
    exact_lambda_alpha = s.expand(
        alpha_t.coeff(u, 2)
        - s.diff(alpha_u.coeff(u, 1), t)/2
    )
    assert exact_lambda_alpha == 0

    print(json.dumps({
        "schema": "jc2.y2.paired-hk-candidate-audit.v1",
        "status": "PASS_EXACT_PAIRED_HK_COEFFICIENT_AUDIT",
        "coefficient_identity": "Lambda_2(P dQ)=-[s^1](dP wedge dQ)/2",
        "candidate_formula_refuted": "J1=0 does not imply Lambda_2(P dQ)=p0*q2'; it implies Lambda_2(P dQ)=0",
        "formal_witness": {"J1": "0", "Lambda2": "0", "p0*q2_prime": "1"},
        "exact_surface_alpha": {
            "alpha_dt": "8/5-(16/5)t*s+(96/5)t^2*s^2+O(s^3)",
            "alpha_ds": "-(8/5)t^2+(64/5)t^3*s+O(s^2)",
            "Lambda2": "0",
        },
        "first_invalid_bridge": "the candidate's s^1 Jacobian reduction to p0*q2' and its inherited nonzero Lambda_2(alpha) value",
        "python": platform.python_version(),
        "sympy": s.__version__,
    }, indent=2))


if __name__ == "__main__":
    main()
