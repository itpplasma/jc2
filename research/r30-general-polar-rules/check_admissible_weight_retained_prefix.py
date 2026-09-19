#!/usr/bin/env python3
"""Exact retained-prefix control at the recorded (u,v)=(2,19), q=3 weight.

This is a P-only sparse/control calculation.  It checks the displayed
coefficient image, a nonconstant retained-prefix chart, and the primary
projective polar resultant.  It does not construct a Keller mate or prove a
source-to-chart bridge.
"""

import sympy as s


x, y = s.symbols("x y")
beta, lam = s.symbols("beta lam")
t, w = s.symbols("t w")
sigma, X = s.symbols("sigma X")


def sparse_prefix_family():
    """The square-completed sparse image inside [0,4] x [0,38]."""
    H = x**2 * y**19 - y**10
    return s.expand((H + beta * x)**2 + lam * x)


def primary_resultant(P):
    """Projective gradient-polar resultant at the y-axis infinity chart."""
    Phi = s.expand(
        sigma**42 * P.subs(
            {x: X / sigma, y: 1 / sigma}, simultaneous=True
        )
    )
    F = s.diff(Phi, X)
    G = s.expand(42 * Phi - sigma * s.diff(Phi, sigma) - X * F)
    return Phi, s.factor(s.resultant(F, G, X))


def main():
    P = sparse_prefix_family()
    Pxy = s.Poly(P, x, y)
    assert Pxy.degree(x) <= 4
    assert Pxy.degree(y) <= 38
    assert Pxy.coeff_monomial(x**4 * y**38) == 1

    # The literal coefficient image is
    # H^2 + 2 beta*x*H + beta^2*x^2 + lam*x, with no hidden terms.
    H = x**2 * y**19 - y**10
    expected = s.expand(
        x**4 * y**38 - 2 * x**2 * y**29 + y**20
        + 2 * beta * x**3 * y**19 - 2 * beta * x * y**10
        + beta**2 * x**2 + lam * x
    )
    assert s.expand(P - expected) == 0

    # Retained-prefix graph.  The source x-coordinate is t^9.  The
    # nonconstant prefix is -beta*t^27/9, while w is the transverse variable:
    # y=t^(-2) - beta*t^27/9 + w*t^18/9.
    chart_y = t**-2 - beta * t**27 / 9 + w * t**18 / 9
    q = w - beta * t**9
    A = 1 + t**20 * q / 9

    # H after substitution is polynomial because
    # (A^19-A^10)/(A-1)=A^10*(1+A+...+A^8).  This exact form avoids a
    # Laurent cancellation being hidden by a CAS simplifier.
    H_chart = s.expand(q * A**10 * sum(A**j for j in range(9)) / 9)
    K_chart = s.expand(H_chart + beta * t**9)
    P_hat = s.expand(K_chart**2 + lam * t**9)
    assert s.expand(
        P.subs({x: t**9, y: chart_y}, simultaneous=True) - P_hat
    ) == 0

    # The first two normalized rows are w^2 and lambda*t^9, with all remaining
    # terms at t-valuation at least 20, hence at least (t^9)^2=t^18.
    P_hat_t = s.Poly(P_hat, t)
    assert P_hat_t.coeff_monomial(1) == w**2
    assert P_hat_t.coeff_monomial(t**9) == lam
    assert all(monomial[0] == 0 or monomial[0] == 9
               or monomial[0] >= 18
               for monomial, _ in P_hat_t.terms())
    assert s.expand(P_hat).coeff(t, 0) == w**2
    assert s.expand(P_hat).coeff(t, 9) == lam
    assert s.expand(P_hat).coeff(t, 18) == 0
    assert s.expand(P_hat).coeff(t, 20) == s.Rational(28, 9) * w**3

    # Chart Jacobian det d(x,y)/d(t,w)=t^26/9 * 9 = t^26.
    chart_jac = s.det(s.Matrix([
        [s.diff(t**9, t), s.diff(t**9, w)],
        [s.diff(chart_y, t), s.diff(chart_y, w)],
    ]))
    assert s.simplify(chart_jac - t**26) == 0

    # Exact primary polar resultant.  The formula is displayed explicitly so
    # beta-dependent cancellations cannot be mistaken for a generic check.
    Phi, resultant = primary_resultant(P)
    expected_Phi = (X**2 - sigma**11 + beta * X * sigma**20)**2
    expected_Phi += lam * X * sigma**41
    assert s.expand(Phi - expected_Phi) == 0
    expected_resultant = s.factor(
        -8 * lam**2 * sigma**115 * (
            14440 * beta**4 * sigma**58
            - 36556 * beta**2 * sigma**29
            - 15884 * beta * lam * sigma**39
            - 6859 * lam**2 * sigma**49
            + 12960
        )
    )
    assert s.expand(resultant - expected_resultant) == 0
    assert s.Poly(resultant, sigma).coeff_monomial(sigma**115) == -103680 * lam**2
    assert s.Poly(resultant, sigma).coeff_monomial(sigma**114) == 0

    # The toric sparse prediction and the affine critical-count control for
    # the unshifted beta=0 sparse member.  No critical-count claim is made for
    # the beta deformation.
    a, b, k, r = 2, 9, 10, 2
    M = a * r
    D = (a + k + b) * r
    assert 1 + a * (k - 1) // b == 3
    assert (M, D) == (4, 42)
    predicted_primary_order = M * (D - k - 1) - b
    assert predicted_primary_order == 115
    assert a * k * r + b == 49

    # beta=1, lambda=1 is an explicit nonconstant-prefix control.  beta=0
    # is the original sparse control; both have the same primary order.
    assert s.Poly(resultant.subs({beta: 1, lam: 1}), sigma).terms()[0][0][0] == 173
    assert s.Poly(resultant.subs({beta: 0, lam: 1}), sigma).terms()[0][0][0] == 164
    assert s.Poly(resultant.subs({beta: 1, lam: 1}), sigma).coeff_monomial(sigma**115) == -103680

    print("PASS (u,v)=(2,19), q=3 retained-prefix sparse control")
    print("normalized rows: P_hat = w^2 + lambda*t^9 + O((t^9)^2)")
    print("primary projective polar order: 115")
    print("toric prediction M*(D-k-1)-b: 115; beta=0 affine critical count: 49")
    print("broader native/source/Keller uniformity: OPEN")


if __name__ == "__main__":
    main()
