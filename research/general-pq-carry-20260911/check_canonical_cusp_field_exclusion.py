#!/usr/bin/env python3
"""Bounded behavioral controls; the companion proof supplies all quantifiers."""

import sympy as s

x, y, r, w, T, u, z, v = s.symbols("x y r w T u z v")


def jac(f, g, first, second):
    return s.expand(s.diff(f, first) * s.diff(g, second)
                    - s.diff(f, second) * s.diff(g, first))


def zero(f):
    return s.cancel(s.expand(f)) == 0


def valuation_y(expr, clearing_power):
    cleared = s.Poly(s.expand(expr * y**clearing_power), y)
    return min(power[0] for power, coeff in cleared.terms() if coeff != 0) - clearing_power


def source_model(n, centre, scale, source_c):
    rr = x * y**3 - source_c * y
    tt = rr - centre
    ka = s.Rational(n, n + 1) * T**(n + 1) + centre * T**n
    first = tt**n + scale / y
    second = tt / y + s.Rational(n, n + 1) * tt**(n + 1) / scale
    zz = s.expand(second + centre * first / scale + source_c - ka.subs(T, -centre) / scale)
    b = s.Rational(n, 2) * source_c**2 * (-centre)**(n - 1) / scale
    return first, second, zz, b, ka, rr


def finite_and_jacobian_controls():
    count = 0
    # These contain the zero-centre and nonzero-centre strata, and unequal
    # nonzero scale/source parameters. They are not parameter sampling proof.
    params = ((0, 1, 1), (2, 3, 5), (-1, 2, -3))
    for n in range(2, 7):
        for aa, ll, cc in params:
            centre, scale, source_c = map(s.Integer, (aa, ll, cc))
            first, second, zz, b, ka, rr = source_model(n, centre, scale, source_c)
            assert zero(jac(first, second, x, y) - scale)
            assert zero(jac(first, zz, x, y) - scale)
            quotient = s.cancel(zz / y**2)
            assert s.denom(quotient) == 1 or not s.denom(quotient).has(x, y)
            assert zero(quotient.subs(y, 0) - x - b)
            assert valuation_y(first, 1) == -1
            assert zero(s.expand(first * y).subs(y, 0) - scale)
            assert valuation_y(zz, 0) == 2
            assert zero((first**2 * zz).expand().subs(y, 0) - scale**2 * (x + b))
            for gen in (zz, first * zz, first**2 * zz):
                assert valuation_y(gen, 2) >= 0
            assert zero((first * zz)**2 - zz * (first**2 * zz))
            tt = r - centre
            uu = tt**n + scale * w
            vv = tt * w + s.Rational(n, n + 1) * tt**(n + 1) / scale
            assert zero(tt**(n + 1) - (n + 1) * uu * tt + (n + 1) * scale * vv)
            assert zero(jac(uu, vv, r, w) + scale * w)
            assert s.degree(s.gcd(s.diff(uu.subs(w, 0), r),
                                 s.diff(vv.subs(w, 0), r)), r) == n - 1
            count += 1
    print(f"PASS: {count} exact original-Jacobian, finite-identity, and complete-centre controls")


def laurent_weight_controls():
    count = 0
    for n, aa, ll, cc in ((2, 0, 1, 1), (3, 2, 3, 5)):
        first, second, zz, b, ka, rr = source_model(n, s.Integer(aa), s.Integer(ll), s.Integer(cc))
        for i in range(6):
            for j in range(4):
                assert valuation_y(first**i * zz**j, i) == 2 * j - i
                count += 1
        # Equal-weight terms may cancel their leading CONSTANT at x=0,
        # but cannot cancel as a polynomial in the free original x.
        for k in (-2, -1, 0, 1, 2):
            indices = [(2 * j - k, j) for j in range(4) if 2 * j - k >= 0]
            poly = sum((-1)**j * (j + 1) * u**i * z**j for i, j in indices)
            pulled = poly.subs({u: first, z: zz}, simultaneous=True)
            assert valuation_y(pulled, max(i for i, j in indices)) == k
            count += 1
    print(f"PASS: {count} direct Laurent expansions, including tied minimal weights")


def postcomposition_controls():
    regular_pairs = (
        (z + u**2 * z, u * z + z**2),
        (1 + u**2 * z, 2 + u * z),
        (z**2 + u * z, 3 + u**2 * z + z**3),
    )
    for first, second in regular_pairs:
        det = jac(first, second, u, z)
        assert zero(det.subs(z, 0))
        assert det == 0 or s.Poly(det, u, z).total_degree() > 0
    # Independent original-coordinate differentiation for a descended pair.
    first, second, zz, b, ka, rr = source_model(2, s.Integer(0), s.Integer(1), s.Integer(1))
    aa, bb = regular_pairs[0]
    pp = s.expand(aa.subs({u: first, z: zz}, simultaneous=True))
    qq = s.expand(bb.subs({u: first, z: zz}, simultaneous=True))
    s.Poly(pp, x, y)
    s.Poly(qq, x, y)
    det_original = jac(pp, qq, x, y)
    assert zero(det_original - jac(aa, bb, u, z).subs({u: first, z: zz}, simultaneous=True))
    assert zero(det_original.subs(y, 0) - x)
    assert det_original.subs({x: 0, y: 0}) == 0
    # A genuine polynomial Keller postcomposition is outside the intersection.
    aa = u + z**2
    bb = z + aa**3
    assert jac(aa, bb, u, z) == 1
    assert valuation_y(aa.subs({u: first, z: zz}, simultaneous=True), 1) == -1
    # Without a finite extension, chart polynomiality need not descend.
    # For B=C[r,rw], use independent (u,z)=(r,rw).
    assert zero((z / u)**2 * u**2 - z**2)
    assert s.denom(s.cancel((z / u)**2)) == u**2
    print("PASS: intersection Jacobian obstruction, genuine Keller failure, and nonfinite field control")


if __name__ == "__main__":
    finite_and_jacobian_controls()
    laurent_weight_controls()
    postcomposition_controls()
    print("ALL EXACT BOUNDED CONTROLS PASS; no global cusp normal form is inferred")
