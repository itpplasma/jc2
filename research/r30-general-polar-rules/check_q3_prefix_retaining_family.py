#!/usr/bin/env python3
"""Bounded exact replay of the q=3 prefix-retaining family.

This checks coefficient identities and one P-only nonconstant-prefix control.
It does not prove the passport-to-chart bridge, a Keller mate, or a
parameter-uniform primary polar order.
"""

import sympy as s


x, y, w = s.symbols("x y w")
beta, gamma, delta = s.symbols("beta gamma delta")
a0, a1, a2, a3, a4, a5 = s.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2 = s.symbols("b0 b1 b2")
c0, c1, c2 = s.symbols("c0 c1 c2")
d0 = s.symbols("d0")


def enlarged_family():
    A = y**6 + a5*y**5 + a4*y**4 + a3*y**3 + a2*y**2 + a1*y + a0
    B = (b0 + b1*y + b2*y**2 - 2*(beta*a5 + delta)*y**3
         - 2*beta*y**4)
    C = (c0 + c1*y + c2*y**2 - 2*(a4 + gamma)*y**3
         - 2*a5*y**4 - 2*y**5)
    D = (d0 + (2*beta*gamma - b2)*y + 2*(beta*a5 + delta)*y**2
         + 2*beta*y**3)
    E = (y**4 + a5*y**3 + (a4 + 2*gamma)*y**2
         + (beta**2 - c2 - a3)*y - (c1 + a2)
         + beta**2*a5 + 2*beta*delta + gamma**2)
    return s.expand(x**4*A + x**3*B + x**2*C + x*D + E)


def coeff(poly, n):
    return s.expand(poly).coeff(x, n)


def main():
    P = enlarged_family()
    Pxy = s.Poly(P, x, y)
    assert Pxy.degree(x) <= 4
    assert Pxy.degree(y) <= 6
    assert Pxy.coeff_monomial(x**4*y**6) == 1
    assert Pxy.total_degree() == 10

    lam = d0 + b1 + beta*c2 + 2*beta*a3 - beta**3 - 2*gamma*delta
    chart_y = x**-2 + beta*x + (gamma + w)*x**2 + delta*x**3
    P_hat = s.expand(P.subs(y, chart_y))
    # Poly(...) is also a check that the prescribed cancellations remove all
    # negative x-powers, rather than merely hiding them in a Laurent series.
    P_hat_x = s.Poly(P_hat, x)
    assert P_hat_x.coeff_monomial(1) == w**2
    assert P_hat_x.coeff_monomial(x) == lam
    assert s.expand(P_hat - w**2 - lam*x).subs(x, 0) == 0
    assert s.diff(P_hat - w**2 - lam*x, x).subs(x, 0) == 0

    # The chart map (x,w) -> (x,y) has determinant x^2.
    chart_jac = s.det(s.Matrix([[s.diff(x, x), s.diff(x, w)],
                                [s.diff(chart_y, x), s.diff(chart_y, w)]]))
    assert s.simplify(chart_jac - x**2) == 0

    # Exact nonconstant-prefix control: beta=1, gamma=delta=0.
    P_ctrl = s.expand(
        x**4*(y**6 + 1) - 2*x**3*y**4 - 2*x**2*y**5
        + x*(2*y**3 + 2) + y**4 + y
    )
    control_params = {
        beta: 1, gamma: 0, delta: 0,
        a0: 1, a1: 0, a2: 0, a3: 0, a4: 0, a5: 0,
        b0: 0, b1: 0, b2: 0,
        c0: 0, c1: 0, c2: 0, d0: 2,
    }
    assert s.expand(P.subs(control_params) - P_ctrl) == 0
    control_hat = s.expand(P_ctrl.subs(y, x**-2 + x + x**2*w))
    assert coeff(control_hat, 0) == w**2
    assert coeff(control_hat, 1) == 1

    # Projective polar resultant at [0:1:0] for the control.
    sigma, X = s.symbols("sigma X")
    Phi = s.expand(
        sigma**10 * P_ctrl.subs({x: X/sigma, y: 1/sigma}, simultaneous=True)
    )
    F = s.diff(Phi, X)
    G = s.expand(10*Phi - sigma*s.diff(Phi, sigma) - X*F)
    resultant = s.factor(s.resultant(F, G, X))
    primary = s.factor(resultant / sigma**27)
    resultant_poly = s.Poly(resultant, sigma)
    assert min(monomial[0] for monomial, _ in resultant_poly.terms()) == 27
    assert s.limit(primary, sigma, 0) == -256
    expected = (
        8*sigma**24 + 192*sigma**21 + 152*sigma**18 + 312*sigma**15
        + 396*sigma**12 - 48*sigma**9 - 368*sigma**6 - 69*sigma**3 - 8
    )
    assert s.expand(primary - 32*expected) == 0

    print("PASS q=3 prefix-retaining family and control")
    print("normalized rows: P_hat = w^2 + lambda*x + O(x^2)")
    print("control primary projective polar order: 27")
    print("uniform-primary-27 for the enlarged family: OPEN")


if __name__ == "__main__":
    main()
