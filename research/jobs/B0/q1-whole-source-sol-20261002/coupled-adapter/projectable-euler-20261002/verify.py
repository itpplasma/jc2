#!/usr/bin/env python3
"""Exact corroboration, not certification, of result.md.

Run: python verify.py --output checks.json
Only rational/symbolic arithmetic is used. No theorem status is promoted.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

import sympy as s

x, y, u, v, r, t = s.symbols("x y u v r t")
counts: Counter[str] = Counter()


def check(expr: s.Expr | bool, label: str) -> None:
    ok = expr if isinstance(expr, bool) else s.cancel(s.expand(expr)) == 0
    if not ok:
        raise AssertionError(f"Failed {label}: {expr}")
    counts[label] += 1


def jac(P: s.Expr, Q: s.Expr) -> s.Expr:
    return s.expand(s.diff(P, x) * s.diff(Q, y) - s.diff(P, y) * s.diff(Q, x))


def lift(P: s.Expr, Q: s.Expr, alpha: int, beta: int) -> tuple[s.Expr, s.Expr, s.Expr]:
    kappa = s.cancel(jac(P, Q))
    if not kappa or kappa.free_symbols.intersection({x, y}):
        raise ValueError("The determinant is not a nonzero constant.")
    ex = s.cancel((alpha * P * s.diff(Q, y) - beta * Q * s.diff(P, y)) / kappa)
    ey = s.cancel((beta * Q * s.diff(P, x) - alpha * P * s.diff(Q, x)) / kappa)
    return ex, ey, kappa


def projectable_inverse(P: s.Expr, Q: s.Expr, alpha: int, beta: int) -> tuple[s.Expr, s.Expr]:
    """Construct the inverse at the exact projectability hypothesis.

    This routine verifies rather than assumes all normal-form conditions.
    It does not decide invertibility outside this hypothesis.
    """
    if alpha <= 0 or beta <= 0:
        raise ValueError("Both Euler weights must be positive.")
    P, Q = s.sympify(P), s.sympify(Q)
    if not P.is_polynomial(x, y) or not Q.is_polynomial(x, y):
        raise ValueError("Both outputs must be polynomials on the original plane.")
    ex, ey, _ = lift(P, Q, alpha, beta)
    if s.diff(ex, y) != 0:
        raise ValueError("The lift is not projectable in x.")
    if s.Poly(ex, x).degree() != 1:
        raise ValueError("Expected the linear base field proved in the theorem.")
    gamma = s.diff(ex, x)
    z0 = -ex.subs(x, 0) / gamma
    eta = alpha + beta - gamma
    if {gamma, eta} != {s.Integer(alpha), s.Integer(beta)}:
        raise ValueError("The retained-source eigenvalues do not match.")
    C = s.expand((ey - eta * y).subs(x, u + z0))
    if C.has(y):
        raise ValueError("Constant-divergence triangular form failed.")
    f, residual = s.S.Zero, s.S.Zero
    for (j,), coefficient in s.Poly(C, u).terms():
        denominator = gamma * j - eta
        if denominator:
            f -= coefficient * u**j / denominator
        else:
            residual += coefficient * u**j
    if residual != 0:
        raise ValueError("A nonzero resonant forcing cannot admit the Keller eigenpair.")
    Phat = s.expand(P.subs({x: u + z0, y: v - f}, simultaneous=True))
    Qhat = s.expand(Q.subs({x: u + z0, y: v - f}, simultaneous=True))
    if gamma == eta:
        mat = s.Matrix([[s.diff(Phat, u), s.diff(Phat, v)],
                        [s.diff(Qhat, u), s.diff(Qhat, v)]])
        if any(entry.has(u, v) for entry in mat):
            raise ValueError("Repeated-weight outputs are not linear.")
        check(Phat - mat[0, 0] * u - mat[0, 1] * v, "normal_form_identity")
        check(Qhat - mat[1, 0] * u - mat[1, 1] * v, "normal_form_identity")
        U, V = mat.inv() * s.Matrix([r, t])
    else:
        small_var, large_var = (u, v) if gamma < eta else (v, u)
        small_weight, large_weight = min(gamma, eta), max(gamma, eta)
        if alpha == small_weight:
            small, large, Rsmall, Rlarge = Phat, Qhat, r, t
        else:
            small, large, Rsmall, Rlarge = Qhat, Phat, t, r
        A = s.diff(small, small_var)
        B = s.diff(large, large_var)
        if not A or not B or A.has(u, v) or B.has(u, v):
            raise ValueError("The required nonzero linear coefficients are absent.")
        check(small - A * small_var, "normal_form_identity")
        remainder = s.expand(large - B * large_var)
        ratio = s.cancel(large_weight / small_weight)
        if ratio.is_Integer:
            k = int(ratio)
            coefficient = s.expand(remainder).coeff(small_var, k)
            check(remainder - coefficient * small_var**k, "normal_form_identity")
        else:
            check(remainder, "normal_form_identity")
        Sinv = Rsmall / A
        Tinv = s.expand((Rlarge - remainder.subs(small_var, Sinv)) / B)
        U, V = (Sinv, Tinv) if small_var == u else (Tinv, Sinv)
    return s.expand(U + z0), s.expand(V - f.subs(u, U))


def run() -> dict[str, object]:
    # Constructive inverses, in both cofactor orders and all resonance types.
    pairs = [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (2, 6), (6, 2), (3, 3)]
    inverse_cases = 0
    for alpha, beta in pairs:
        for gamma in sorted({alpha, beta}):
            eta = alpha + beta - gamma
            for shift, shear in [(0, 0), (2, u**3 + 2*u - 1)]:
                if gamma == eta:
                    Puv, Quv = 2*u + v, 3*u + 2*v
                else:
                    small_var, large_var = (u, v) if gamma < eta else (v, u)
                    lo, hi = min(gamma, eta), max(gamma, eta)
                    small = 2 * small_var
                    large = -3 * large_var
                    if hi % lo == 0:
                        large += 5 * small_var**(hi // lo)
                    Puv, Quv = (small, large) if alpha == lo else (large, small)
                U = x - shift
                V = y + s.sympify(shear).subs(u, U)
                P = s.expand(Puv.subs({u: U, v: V}, simultaneous=True))
                Q = s.expand(Quv.subs({u: U, v: V}, simultaneous=True))
                ex, ey, _ = lift(P, Q, alpha, beta)
                check(ex - gamma*(x-shift), "projectable_source")
                check(s.diff(ex, x) + s.diff(ey, y) - alpha - beta, "lift_divergence")
                check(ex*s.diff(P,x)+ey*s.diff(P,y)-alpha*P, "full_eigenoutput")
                check(ex*s.diff(Q,x)+ey*s.diff(Q,y)-beta*Q, "full_eigenoutput")
                g1, g2 = projectable_inverse(P, Q, alpha, beta)
                check(g1.subs({r: P, t: Q}, simultaneous=True)-x, "inverse_identity")
                check(g2.subs({r: P, t: Q}, simultaneous=True)-y, "inverse_identity")
                check(P.subs({x: g1, y: g2}, simultaneous=True)-r, "inverse_identity")
                check(Q.subs({x: g1, y: g2}, simultaneous=True)-t, "inverse_identity")
                inverse_cases += 1

    # A genuine automorphism is not automatically projectable in a chosen x.
    for k in (2, 3, 4):
        P = x+y**k
        Q = y+P**2
        check(jac(P,Q)-1, "genuine_nonprojectable_control")
        try:
            projectable_inverse(P,Q,k,2*k)
        except ValueError as error:
            check("not projectable" in str(error), "rejected_universal_selector")
        else:
            raise AssertionError("A nonprojectable pair was silently admitted.")

    # The degree-one boundary must not be excluded.
    for k in (1, 2, 3, 5):
        P, Q = y, x+y**k
        check(jac(P,Q)+1, "degree_one_boundary")
        check(P*s.diff(Q,y)-k*Q*s.diff(P,y)+k*x, "degree_one_boundary")

    # Exact cutoff identity, with symbolic rho, its derivative, and full delta.
    z, zy, de, dey, c, b0 = s.symbols("z zy de dey c b0", nonzero=True)
    for d,e in [(6,9),(8,12),(9,12),(10,25)]:
        pz = z**d
        qz = b0*z**e+c*z**(1-d)-de
        dyq = s.diff(qz,z)*zy-dey
        lhs = d*pz*dyq-e*qz*s.diff(pz,z)*zy
        rhs = d*c*(1-d-e)*zy+d*e*z**(d-1)*zy*de-d*z**d*dey
        check(s.cancel(lhs-rhs), "full_gap_identity")
        check(s.cancel(lhs-(rhs+d*z**d*dey)) != 0, "rejected_gap_mutation")
        # N=2 supplies a genuine positive-y term; deleting it is forbidden.
        extra = d*((2-d)-e)*z**(d+(2-d)-1)*zy
        check(s.degree(extra,z) == 1, "higher_N_not_excluded")

    # A higher-degree projectable polynomial field with only one eigenoutput.
    ex, ey = x*x-x, (3-2*x)*y
    P = x*x*y
    check(s.diff(ex,x)+s.diff(ey,y)-2, "one_output_control")
    check(ex*s.diff(P,x)+ey*s.diff(P,y)-P, "one_output_control")
    check(s.degree(ex,x)==2, "one_output_control")

    # Nonzero resonant forcing is detected on the full two-output normal form.
    for a,k in [(1,1),(1,3),(2,2)]:
        small, large = u, v+u**k
        op = lambda F: a*u*s.diff(F,u)+(a*k*v+7*u**k)*s.diff(F,v)
        check(op(small)-a*small, "resonance_control")
        check(op(large)-a*k*large-7*u**k, "resonance_control")
        check(op(large)-a*k*large != 0, "rejected_resonance_deletion")

    # Full-J rational controls have an affine pole; they are not polynomial sources.
    rational_cases = 0
    for p,d,e in [(2,6,9),(3,8,12),(5,9,12)]:
        M = x**p*y
        P = M**d
        Q = 2*M**e+3*M**(1-d)+s.Rational(5,d*(p-1))*x*y*M**(-d)
        check(s.cancel(jac(P,Q))-5, "rational_full_J_control")
        W = s.cancel(d*P*s.diff(Q,y)-e*Q*s.diff(P,y))
        check(s.diff(W,y), "rational_projectable_control")
        check(not s.cancel(Q).is_polynomial(x,y), "affine_pole_retained")
        try:
            projectable_inverse(P,Q,d,e)
        except ValueError as error:
            check("polynomials" in str(error), "rejected_rational_source")
        else:
            raise AssertionError("A rational control was promoted to a polynomial pair.")
        rational_cases += 1

    # Check the elementary sign contradiction, not a bounded family exclusion.
    for n,m in [(2,2),(2,3),(6,9),(8,12),(13,17)]:
        for gamma in (n,m):
            check(n*(gamma-(n+m-1)) < 0, "leading_coefficient_sign")

    return {
        "status": "PASS",
        "scope": "Exact supporting identities, explicit inverse examples, and hostile controls; not universal theorem certification.",
        "inverse_examples": inverse_cases,
        "four_identities_per_inverse": 4,
        "rational_full_J_controls": rational_cases,
        "checks_by_type": dict(sorted(counts.items())),
        "total_checks": sum(counts.values()),
        "independent_mathematical_review": "NOT RUN",
        "repository_wide_gate": "NOT RUN",
        "unrestricted_JC2": "NOT PROVED",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run()
    text = json.dumps(result, sort_keys=True, indent=2)+"\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")
