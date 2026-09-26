#!/usr/bin/env python3
"""Finite exact corroboration of the displayed Laurent degree formulas."""

import sympy as sp

t, c = sp.symbols("t c")

for q in range(3, 9):
    for m in range(1, 7):
        # Exact sample with a(0)=1 and degree m. The proof in result.md is
        # symbolic in all coefficients; this grid only checks substitutions.
        a = 1 + 2 * t + (3 * t**m if m > 1 else 0)
        lam = sp.Poly(a, t).LC()
        D = c / t - a
        H = (-1) ** q * (a**q - 1) / t
        F_from_source = sp.expand((t**-1) * D**q - H)
        F_expanded = (-1) ** q / t + sum(
            sp.binomial(q, k) * (-1) ** (q - k) * a ** (q - k)
            * c**k * t ** (-k - 1)
            for k in range(1, q + 1)
        )
        assert sp.simplify(F_from_source - F_expanded) == 0
        nu = (q - 1) * m - 2
        fpoly = sp.Poly(sp.expand(t ** (q + 1) * F_expanded), t, domain="EX")
        assert fpoly.degree() == nu + q + 1
        assert sp.simplify(fpoly.coeff_monomial(t ** (nu + q + 1)) -
                           q * (-1)**(q - 1) * lam**(q - 1) * c) == 0
        dpoly = sp.Poly(sp.expand(t * D), t, domain="EX")
        assert dpoly.degree() == m + 1
        assert dpoly.coeff_monomial(t**(m + 1)) == -lam
        for epsilon in range(1, q):
            assert sp.Poly(sp.expand((t * D)**epsilon), t, domain="EX").degree() == epsilon * (m + 1)

print("PASS: exact Laurent formulas and leading degrees for q=3..8, m=1..6")
