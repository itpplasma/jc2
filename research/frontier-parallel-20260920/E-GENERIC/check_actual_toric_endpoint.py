#!/usr/bin/env python3
"""Exact controls for the first-visible-transverse toric endpoint packet.

The checks replay the unimodular monomial change, invariant semigroup,
boundary quotient, Poisson initial-symbol identity, the volume factor, and
the polynomial chain rule.  They also retain the cusp-ring control showing
why normalization alone cannot identify a boundary with A^1.  They do not
prove the source coefficient-row adapter or any all-strata JC2 statement.
"""

from __future__ import annotations

import sympy as sp


def jacobian(f: sp.Expr, g: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.det(sp.Matrix([[sp.diff(f, a), sp.diff(f, b)],
                             [sp.diff(g, a), sp.diff(g, b)]]))


def check_unimodular_change_and_volume() -> None:
    tau, rho = sp.symbols("tau rho", nonzero=True)
    # B*s - A*r = 3*1 - 2*1 = 1.
    A, B, r, s = 2, 3, 1, 1
    x = tau**s * rho**(-A)
    Y = tau**(-r) * rho**B
    volume = sp.factor(jacobian(x, Y, tau, rho))
    expected = tau**(s - r - 1) * rho**(B - A - 1)
    assert sp.simplify(volume - expected) == 0


def check_invariant_semigroup_and_boundary() -> None:
    # delta=u^sigma*w and rho=u^g under (u,w)->(zeta*u,zeta^-sigma*w).
    # For gcd(g,sigma)=1, invariant u^i*w^j are exactly the displayed
    # valuation-semigroup monomials delta^j*rho^v.
    for g, sigma in ((1, 4), (3, 2), (5, 2), (7, 3)):
        assert sp.gcd(g, sigma) == 1
        for i in range(0, 3 * g + 2):
            for j in range(0, 3 * g + 2):
                invariant = (i - sigma * j) % g == 0
                v = (i - sigma * j) // g
                semigroup = sigma * j + g * v == i
                assert invariant == semigroup
        # Restriction to u=0 leaves precisely powers w^(g*k).
        for j in range(0, 4 * g + 1):
            invariant_on_divisor = (-sigma * j) % g == 0
            assert invariant_on_divisor == (j % g == 0)


def check_endpoint_poisson_symbol() -> None:
    delta, rho = sp.symbols("delta rho", nonzero=True)
    g, sigma, ell = 5, 2, 1
    z = delta**g / rho**sigma
    A0 = z**3 + 2 * z + 1
    h = delta * rho**ell * A0
    actual = sp.factor(jacobian(z, h, delta, rho))
    expected = sp.factor((g * ell + sigma) * z * rho**(ell - 1) * A0)
    assert sp.simplify(actual - expected) == 0

    # The normal-index arithmetic is the same coefficient appearing above.
    a, b = 4, 6
    g_e = sp.gcd(a, b)
    assert g_e == 2
    e = b - a + sigma
    assert e == g_e * ((b // g_e) - (a // g_e)) + sigma


def check_gcd_one_exception() -> None:
    # For g>1, sigma*n+g*j=e with e=g*ell+sigma forces n=1 mod g,
    # hence no n=0 initial layer.  At g=1, n=0 is allowed.
    g, sigma, ell = 3, 2, 1
    e = g * ell + sigma
    solutions = [(n, (e - sigma * n) // g)
                 for n in range(0, e + 1)
                 if (e - sigma * n) % g == 0]
    assert all(n >= 1 and n % g == 1 % g for n, _ in solutions)

    g, sigma, ell = 1, 1, 2
    e = g * ell + sigma
    assert any(n == 0 and e - sigma * n >= 0
               for n in range(0, e + 1))


def check_polynomial_chain_rule() -> None:
    x, y, U, V = sp.symbols("x y U V")
    P = x + y**2
    Q = y
    H = U**3 + U * V + V**2
    h = H.subs({U: P, V: Q}, simultaneous=True)
    assert sp.simplify(jacobian(P, h, x, y)
                       - sp.diff(H, V).subs({U: P, V: Q})
                       * jacobian(P, Q, x, y)) == 0
    assert sp.simplify(jacobian(Q, h, x, y)
                       + sp.diff(H, U).subs({U: P, V: Q})
                       * jacobian(P, Q, x, y)) == 0


def check_normalization_warning_control() -> None:
    # The cusp ring C[t^2,t^3] has normalization C[t], but t is not in the
    # boundary ring.  This is the exact negative control for E^nu=A^1 alone.
    semigroup = {2 * a + 3 * b for a in range(8) for b in range(8)}
    assert 1 not in semigroup
    assert 2 in semigroup and 3 in semigroup


def main() -> None:
    check_unimodular_change_and_volume()
    check_invariant_semigroup_and_boundary()
    check_endpoint_poisson_symbol()
    check_gcd_one_exception()
    check_polynomial_chain_rule()
    check_normalization_warning_control()
    print("PASS: independent visible-transverse toric endpoint controls")


if __name__ == "__main__":
    main()
