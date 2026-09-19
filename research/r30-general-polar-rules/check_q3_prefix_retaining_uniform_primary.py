#!/usr/bin/env python3
"""Exact bounded replay of the q=3 uniform primary-order candidate.

This is a scoped symbolic/checker artifact.  It verifies the enlarged family,
the weighted (sigma=t^2, X=t^3 U) rows, both formal +/-1 branches through the
first nonzero residual, and exact lambda=0/common-component controls.  It
does not assert a passport/source bridge, a Keller mate, or JC2.
"""

import sympy as s


x, y, sigma, X, t, U = s.symbols("x y sigma X t U")
names = (
    "a0 a1 a2 a3 a4 a5 b0 b1 b2 c0 c1 c2 d0 "
    "beta gamma delta"
).split()
(a0, a1, a2, a3, a4, a5, b0, b1, b2, c0, c1, c2, d0,
 beta, gamma, delta) = s.symbols(" ".join(names))


def family():
    A = y**6 + a5*y**5 + a4*y**4 + a3*y**3 + a2*y**2 + a1*y + a0
    B = b0 + b1*y + b2*y**2 - 2*(beta*a5 + delta)*y**3 - 2*beta*y**4
    C = (c0 + c1*y + c2*y**2 - 2*(a4 + gamma)*y**3
         - 2*a5*y**4 - 2*y**5)
    D = (d0 + (2*beta*gamma - b2)*y + 2*(beta*a5 + delta)*y**2
         + 2*beta*y**3)
    E = (y**4 + a5*y**3 + (a4 + 2*gamma)*y**2
         + (beta**2 - c2 - a3)*y - (c1 + a2)
         + beta**2*a5 + 2*beta*delta + gamma**2)
    return s.expand(x**4*A + x**3*B + x**2*C + x*D + E)


def coeff(poly, var, k):
    return s.expand(poly).coeff(var, k)


def main():
    P = family()
    Pxy = s.Poly(P, x, y)
    assert Pxy.degree(x) == 4
    assert Pxy.degree(y) == 6
    assert Pxy.total_degree() == 10
    assert Pxy.coeff_monomial(x**4*y**6) == 1

    lam = d0 + b1 + beta*c2 + 2*beta*a3 - beta**3 - 2*gamma*delta

    Phi = s.expand(
        sigma**10 * P.subs({x: X/sigma, y: 1/sigma}, simultaneous=True)
    )
    F = s.diff(Phi, X)
    G = s.expand(10*Phi - sigma*s.diff(Phi, sigma) - X*F)
    assert s.Poly(F, X).degree() == 3
    assert s.Poly(G, X).degree() == 4

    f = s.expand(F.subs({sigma: t**2, X: t**3*U}, simultaneous=True) / t**9)
    g = s.expand(G.subs({sigma: t**2, X: t**3*U}, simultaneous=True) / t**12)
    assert s.expand(coeff(f, t, 0) - 4*U*(U - 1)*(U + 1)) == 0
    assert s.expand(
        coeff(g, t, 0) - 2*(U - 1)*(U + 1)*(3*U**2 - 2)
    ) == 0

    N6 = 4*a3 + 4*a5*gamma - 3*beta**2 + 2*c2
    N7 = 2*a4*beta + 2*a5*delta + b2
    N8 = (4*a2 - 4*a3*a5 + 4*a4*gamma - 4*a5**2*gamma
          - 2*a5*c2 - 6*beta*delta + 2*c1 + gamma**2)
    N9 = (6*a3*beta - 4*a4*a5*beta + 4*a4*delta
          - 4*a5**2*delta - 2*a5*b2 + 3*b1 - beta**3
          + beta*c2 + d0 - 2*delta*gamma)

    for eps in (1, -1):
        Ueps = (eps + beta*t**3/2 + eps*gamma*t**4/2 + delta*t**5/2
                - eps*N6*t**6/8 - N7*t**7/4 - eps*N8*t**8/8
                - N9*t**9/8)
        f_res = s.series(f.subs(U, Ueps), t, 0, 10).removeO().expand()
        g_res = s.series(g.subs(U, Ueps), t, 0, 10).removeO().expand()
        assert f_res == 0
        expected = -eps*lam/2
        assert s.expand(g_res.coeff(t, 9) - expected) == 0
        assert all(g_res.coeff(t, k) == 0 for k in range(9))

    # The third branch is a unit for the resultant calculation.
    assert coeff(g, t, 0).subs(U, 0) == 4

    # Exact generic-looking specialization: primary coefficient is -256*lambda^2.
    sample = {
        a0: 1, a1: -1, a2: 2, a3: 1, a4: -2, a5: 1,
        b0: 2, b1: 3, b2: -1, c0: 1, c1: -2, c2: 2, d0: -1,
        beta: 1, gamma: -1, delta: 2,
    }
    Ps = s.expand(P.subs(sample))
    lams = s.expand(lam.subs(sample))
    assert lams == 9
    Phis = s.expand(
        sigma**10 * Ps.subs({x: X/sigma, y: 1/sigma}, simultaneous=True)
    )
    Rs = s.factor(s.resultant(s.diff(Phis, X),
                              s.expand(10*Phis - sigma*s.diff(Phis, sigma)
                                       - X*s.diff(Phis, X)), X))
    assert s.limit(Rs/sigma**27, sigma, 0) == -256*lams**2
    assert s.limit(Rs/sigma**26, sigma, 0) == 0

    # lambda=0 is a genuine boundary: this exact member has order 30.
    lam0 = {
        a0: 1, a1: 0, a2: 0, a3: 0, a4: 0, a5: 0,
        b0: 0, b1: 0, b2: 0, c0: 0, c1: 0, c2: 0, d0: 0,
        beta: 0, gamma: 0, delta: 0,
    }
    P0 = s.expand(P.subs(lam0))
    Phi0 = s.expand(
        sigma**10 * P0.subs({x: X/sigma, y: 1/sigma}, simultaneous=True)
    )
    R0 = s.factor(s.resultant(s.diff(Phi0, X),
                              s.expand(10*Phi0 - sigma*s.diff(Phi0, sigma)
                                       - X*s.diff(Phi0, X)), X))
    assert R0 == 4096*sigma**30*(2*sigma**6 - 1)**2

    # A lambda=1 member with a global common component at the opposite point.
    common = {
        a0: 0, a1: 0, a2: 0, a3: 1, a4: 0, a5: 0,
        b0: 0, b1: 0, b2: 0, c0: 0, c1: 0, c2: 0, d0: 0,
        beta: 1, gamma: 0, delta: 0,
    }
    Pc = s.expand(P.subs(common))
    assert s.expand(lam.subs(common)) == 1
    assert s.factor(s.gcd(s.diff(Pc, x), s.diff(Pc, y))) == y**2
    Phic = s.expand(
        sigma**10 * Pc.subs({x: X/sigma, y: 1/sigma}, simultaneous=True)
    )
    Rc = s.factor(s.resultant(s.diff(Phic, X),
                              s.expand(10*Phic - sigma*s.diff(Phic, sigma)
                                       - X*s.diff(Phic, X)), X))
    assert Rc == -16*sigma**27*(729*sigma**6 - 362*sigma**3 + 16)

    print("PASS q=3 uniform primary-order candidate")
    print("symbolic +/- branch residuals: -lambda/2, +lambda/2 at t^9")
    print("sample primary resultant coefficient: -256*lambda^2")
    print("lambda=0 control order: 30")
    print("common-component control: opposite chart only; primary order 27")
    print("fresh independent Luna review: REQUIRED")


if __name__ == "__main__":
    main()
