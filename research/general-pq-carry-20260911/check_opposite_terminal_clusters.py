#!/usr/bin/env python3
"""Exact hostile checks of the original-source branch adapters.

This is NOT a bounded search for Keller pairs and NOT a proof of Nguyen's
theorem. Predictions are stated in the companion note before these checks.
"""

from math import gcd

import sympy as S

x, y, t, z, s = S.symbols("x y t z s")


def trunc(expr, order):
    return S.series(expr, t, 0, order).removeO().expand()


def hensel(poly, root, order):
    """Finite coefficient recursion, preserving the target symbol s."""
    deriv = S.diff(poly, z).subs({t: 0, z: root})
    assert deriv != 0 and not deriv.has(s)
    out = S.sympify(root)
    for k in range(1, order):
        residual = S.Poly(S.expand(poly.subs(z, out)), t).nth(k)
        out = S.expand(out - residual * t**k / deriv)
    assert trunc(poly.subs(z, out), order) == 0
    for coeff in S.Poly(out, t).all_coeffs():
        assert S.denom(S.cancel(coeff)).is_number
        S.Poly(coeff, s)
    return out


def valuation(expr):
    expanded = S.expand(expr)
    if expanded == 0:
        return S.oo
    return min(term.as_powers_dict().get(t, 0) for term in S.Add.make_args(expanded))


def branch_test(P, h, e, omega, root, order):
    L = S.expand(t**omega * P.subs({x: t**(-h) * z, y: t**e}))
    S.Poly(L, t, z)
    poly = L - s * t**omega
    branch = hensel(poly, root, order)
    source_x = t**(-h) * branch
    assert valuation(source_x) == -h
    # Original differentiation is an independent source-coordinate oracle.
    actual_px = S.diff(P, x).subs({x: t**(-h) * z, y: t**e})
    predicted_px = t**(h - omega) * S.diff(L, z)
    assert S.simplify(actual_px - predicted_px) == 0
    assert valuation(trunc(actual_px.subs(z, branch), order)) == h - omega
    K = omega - h + e
    rhs = e * t**(e - 1) / actual_px.subs(z, branch)
    leading = trunc(rhs, max(K + 3, 2))
    assert valuation(leading) == K - 1
    assert S.expand(leading).coeff(t, K - 1) == e / S.diff(L, z).subs({t: 0, z: root})
    # The lifted original P equals the target to its justified depth.
    assert trunc(P.subs({x: source_x, y: t**e}) - s, order - omega) == 0
    return branch, rhs, K


def main():
    # Rational and genuinely ramified simple-binomial branches. These P's
    # are deliberately not claimed to possess polynomial Keller mates.
    cases = [(2, 1, 6), (3, 1, 5), (4, 1, 5), (5, 2, 4)]
    for p, m, N in cases:
        k = p - m
        common = gcd(N, k)
        h, e = N // common, k // common
        omega = h * m
        P = y**N * x**p - x**m
        order = omega + 5
        branch, rhs, K = branch_test(P, h, e, omega, 1, order)
        assert K == h * (m - 1) + e > 0
        assert not trunc(rhs, max(K + 2, 3)).has(S.log(t))
    print("PASS: four exact symbolic-target branches, including ramification e=2,3")

    # Independent closed-form branch at the p=2 equality-of-derivative-order
    # stratum; no p-2 division and no generic lower-coefficient assumption.
    P = y**6 * x**2 - x
    branch, _, K = branch_test(P, 6, 1, 6, 1, 14)
    exact = (1 + S.sqrt(1 + 4 * s * t**6)) / 2
    assert branch == trunc(exact, 14)
    assert K == 1
    # Nonzero lower coefficients and zero target/constant strata retained.
    P = y**6 * x**2 + (-2 + 3*y)*x + 5 + y**2
    branch, _, K = branch_test(P, 6, 1, 6, 2, 10)
    exact = (2 - 3*t + S.sqrt((2 - 3*t)**2 - 4*(5+t**2-s)*t**6)) / 2
    assert branch == trunc(exact, 10)
    assert K == 1
    assert branch.subs(s, 5) == trunc(exact.subs(s, 5), 10)
    print("PASS: independent quadratic roots, p=2, lower coefficients and zero stratum")

    # Exact reciprocal-z identity in the degree-loss-one construction.
    for p in (2, 3, 4):
        P = y**(3*p)*x**p + (-2+3*y)*x**(p-1) + 5+y**2
        M = S.expand(z**p * (P.subs(x, 1/z) - s))
        # Off the fibre the extra term is p*z^(1-p)*M; on M=0 it vanishes.
        defect = S.expand(S.diff(P, x).subs(x, 1/z) + z**(2-p)*S.diff(M, z))
        assert S.simplify(defect - p*z**(1-p)*M) == 0
    print("PASS: original reciprocal Px identity in three degrees")

    # Threshold equality is a residue obstruction, not a finite graph.
    P = x**2*y**3 - x*y
    _, rhs, K = branch_test(P, 2, 1, 1, 1, 6)
    assert K == 0
    assert S.expand(trunc(rhs, 3)).coeff(t, -1) == 1
    # Strictly below threshold a polar leading term survives. An additional
    # later residue may also obstruct this control; none is suppressed.
    P = x**2*y**5 - x*y**2
    _, rhs, K = branch_test(P, 3, 1, 1, 1, 6)
    assert K == -1 and valuation(trunc(rhs, 2)) == -2
    assert S.expand(trunc(rhs, 2)).coeff(t, -1) == -2*s
    print("PASS: equality nonzero-residue and strict polar threshold controls")

    # A literal rational Keller map falsifies replacement of global original
    # polynomiality by rational symplectic or field hypotheses.
    P = x**3*y**6 - x**2*y**3
    Q = 1 / (x*y**2)
    jac = S.diff(P, x)*S.diff(Q, y) - S.diff(P, y)*S.diff(Q, x)
    assert S.simplify(jac) == 1
    branch, rhs, K = branch_test(P, 3, 1, 3, 1, 11)
    actual_Q = t / branch
    assert K == 1 and trunc(actual_Q, 2) == t
    assert trunc(S.diff(actual_Q, t) - rhs, 7) == 0
    assert S.denom(Q).has(x, y)
    print("PASS: exact rational Keller graph hostile control; global polynomiality essential")

    # Terminal-chart lowest coefficient cannot vanish at a generic target
    # root, though an isolated specialization can kill it.
    P = (x*y**2)**2 - x*y**2 + y
    Q = x**2 + y
    P_chart = S.expand(P.subs({x: t**(-2)*z, y: t}))
    Q_chart = S.expand(Q.subs({x: t**(-2)*z, y: t}))
    assert P_chart == z**2-z+t
    assert Q_chart == t**(-4)*z**2+t
    rem = S.rem(z**2, z**2-z-s, z)
    assert rem == z+s and rem != 0
    assert rem.subs({s: 0, z: 0}) == 0
    # Nonprimitive parametrizations multiply BOTH degrees, not one degree.
    for A, B, h in ((z**4+z, z**6+1, z**3+z),
                    (z**6+2*z, z**9-z**2, z**2+1)):
        AA, BB = A.subs(z, h), B.subs(z, h)
        assert S.degree(AA, z)*S.degree(B, z) == S.degree(BB, z)*S.degree(A, z)
    print("PASS: generic terminal pole detection and nonprimitive degree ratios")
    print("All behavioral checks passed; universal statements rest on the written proof.")


if __name__ == "__main__":
    main()
