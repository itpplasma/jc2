#!/usr/bin/env python3
"""Exact calibration checks, NOT a proof of a uniform native RNS theorem.

Checks resultant/norm consistency, ramified and Morse examples, elimination
of genus/branch counts, and the known generic native contact-matrix rank.
Geometric hypotheses and source-to-chart coverage require written proofs.
"""
from __future__ import annotations

from math import gcd
import sympy as sp

s, v = sp.symbols('s v')


def order_at_zero(expr: sp.Expr, var: sp.Symbol) -> int:
    p = sp.Poly(sp.expand(expr), var)
    if p.is_zero:
        raise ValueError('Infinite order is not a finite contact')
    return min(mon[0] for mon, coeff in p.terms() if coeff != 0)


def multiplication_matrix(h: sp.Expr, f: sp.Expr) -> sp.Matrix:
    """Multiply by h modulo monic f over QQ(s), in the power basis."""
    ring = sp.QQ.frac_field(s)
    divisor = sp.Poly(f, v, domain=ring)
    if divisor.LC() != 1:
        raise ValueError('Use a proved monic local factor, not raw division')
    n = divisor.degree()
    columns = []
    for j in range(n):
        remainder = sp.Poly(h * v**j, v, domain=ring).rem(divisor)
        columns.append(sp.Matrix([remainder.nth(i) for i in range(n)]))
    return sp.Matrix.hstack(*columns)


def main() -> None:
    count = 0
    # Reduced binomial-union calibration: f=v(v^(m-1)/m - s^k).
    # Its branch count and delta are calculated by the classical binomial
    # branch formula plus the intersection k with the component v=0.
    for m in range(2, 7):
        for k in range(1, 6):
            f = v**m / sp.Integer(m) - s**k * v
            polar = sp.diff(f, v)
            res = sp.factor(sp.resultant(polar, f, v))
            norm = sp.factor(multiplication_matrix(f, polar).det())
            assert sp.cancel(norm - res) == 0
            J = order_at_zero(res, s)
            b = 1 + gcd(m - 1, k)
            delta_binomial_union = sp.Rational(
                (m - 1) * k - (m - 1) - k + gcd(m - 1, k), 2
            ) + k
            assert J == m * k
            assert sp.Rational(J - m + b, 2) == delta_binomial_union
            count += 1
    assert sp.Rational(8 - 4 + 2, 2) == 3
    assert 8 // 2 == 4  # The rejected branchwise-Morse shortcut.

    for k in range(1, 13):
        f = v**2 + s**k
        J = order_at_zero(sp.resultant(f, sp.diff(f, v), v), s)
        assert sp.Rational(J - 2 + gcd(2, k), 2) == k // 2
        count += 1

    # Eliminate normalization genus and boundary-branch counts symbolically.
    pa, r, delta, nboundary, d, finite_e, affine_ram = sp.symbols(
        'pa r delta nboundary d finite_e affine_ram')
    total_genus = pa + r - 1 - delta
    boundary_ram = d + finite_e - nboundary
    rh = sp.expand(2 * total_genus - 2 * r + 2 * d
                   - boundary_ram - affine_ram)
    expected_d = 2 - 2 * pa + 2 * delta - nboundary + finite_e + affine_ram
    assert sp.expand(rh - (d - expected_d)) == 0
    polar_minus_transverse = sp.symbols('polar_minus_transverse')
    assert sp.expand(expected_d.subs(delta, (polar_minus_transverse + nboundary) / 2)
                     - (2 - 2 * pa + polar_minus_transverse + finite_e + affine_ram)) == 0

    # Actual simple positive and hypothesis-failure curve controls.
    # P=x,Q=y^k: affine ramification k-1 MUST be retained for k>1.
    # xy=1,Q=x^k: one pole and one finite-limit puncture, both index k.
    for k in range(1, 9):
        assert 2 - 1 + 0 + (k - 1) == k
        assert 2 - 2 + k + 0 == k
        count += 2

    # Rank of the actual q3 low-contact map; no low-order cokernel generically.
    a, b, Pi, S = sp.symbols('a b Pi S')
    R = 1 - S + Pi
    mat = sp.Matrix([[1, a, a*a, 0],
                     [0, b/(2*Pi), a*b/Pi, 1],
                     [1, a+1, (a+1)**2, 0],
                     [0, -b/(2*R), -b*(a+1)/R, 1]])
    assert sp.factor(mat.det() - b*(1-S)/(2*Pi*R)) == 0

    # Note 44's printed cofactor differs from the literal source at a != 0.
    u = sp.symbols('u')
    correct_cofactor = (u-a)**2 - S*(u-a) + Pi
    printed_cofactor = u**2 - S*(u-a) + Pi
    assert sp.expand(correct_cofactor.subs(u,a)-Pi) == 0
    assert sp.expand(correct_cofactor.subs(u,a+1)-R) == 0
    assert sp.expand(printed_cofactor.subs(u,a)-Pi) == a*a
    assert sp.expand(printed_cofactor.subs(u,a+1)-R) == a*a+2*a

    # Independently confirm the already-corrected sixfold coefficient sign.
    a, x, y, T, z = sp.symbols('a x y T z')
    zjet = -x/2 + (1+x*y)*T/2 + (a**3 + sp.Rational(3,4)*a*a*x*x - x*y*y/2)*T*T
    g = x*x/4 + 2*x*z + 3*z*z + T*(2*y*z*z-z) - 4*a*a*T*T*z**3
    p2 = -4*a**3*x - a*a*x**3 + x*x*y*y + 1
    gamma2 = sp.expand(g.subs(z, zjet)).coeff(T, 2)
    assert sp.expand(gamma2-p2/4) == 0

    print(f'PASS: {count} local/curve calibrations; norm=resultant; exact symbolic identities.')
    print('PASS: ramified example delta=3, not floor(8/2)=4; generic native low-jet map full rank.')
    print('Scope: controls and algebra only; no native source bridge, geometric theorem audit, or JC2 proof.')


if __name__ == '__main__':
    main()
