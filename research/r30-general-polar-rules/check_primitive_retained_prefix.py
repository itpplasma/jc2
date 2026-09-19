#!/usr/bin/env python3
"""Bounded exact replay of the primitive retained-prefix candidate.

The canonical low-jet family is the literal kernel of

    (x,y)=(t**b,t**(-a)+t**(a*(k-1))*w)

through t**b, inside the rectangle 0<=i<=a*r and 0<=j<=(k+b)*r.
For gcd(a,b)=1 this checker takes a genuinely full-kernel specialization
(every nullspace basis direction has a nonzero coefficient), verifies its
retained rows by direct substitution, and computes the projective primary
polar resultant.  It also records the t=s**g base-cover conversion on the
known nonprimitive falsifier and separates the q=3 translated-prefix slice.

This is an exact bounded candidate/control, not a proof of a uniform
primitive theorem, a source-to-chart bridge, a Keller assertion, or JC2.
"""
from __future__ import annotations

import hashlib

import sympy as sp


x, y, t, w = sp.symbols("x y t w")
sigma, X, Y, s = sp.symbols("sigma X Y s")


def jet_matrix(a: int, b: int, k: int, r: int):
    """Exact rows (e,h), e<=b, of the canonical truncated toric jet map."""
    M, N = a * r, (k + b) * r
    monomials = [(i, j) for i in range(M + 1) for j in range(N + 1)]
    keys = sorted({
        (b * i - a * j + a * k * h, h)
        for i, j in monomials
        for h in range(j + 1)
        if b * i - a * j + a * k * h <= b
    })
    rows = []
    for e, h in keys:
        rows.append([
            sp.binomial(j, h)
            if b * i - a * j + a * k * h == e
            else 0
            for i, j in monomials
        ])
    return monomials, keys, sp.Matrix(rows)


def sparse_base(a: int, b: int, k: int, r: int):
    return sp.expand((y**k * (x**a * y**b - 1))**r + x)


def coefficient_vector(poly, monomials):
    p = sp.Poly(sp.expand(poly), x, y)
    return sp.Matrix([p.coeff_monomial(x**i * y**j) for i, j in monomials])


def full_kernel_sample(a: int, b: int, k: int, r: int):
    """Use every nullspace basis direction with a nonzero exact coefficient."""
    monomials, keys, rows = jet_matrix(a, b, k, r)
    basis = rows.nullspace()
    # The periodic positive coefficients avoid the zero directions used by the
    # older replay while keeping all resultants small enough for exact SymPy.
    coefficients = tuple(index % 5 + 1 for index in range(len(basis)))
    delta = sp.expand(sum(
        coefficient * sum(
            vector[pos] * x**i * y**j
            for pos, (i, j) in enumerate(monomials)
        )
        for coefficient, vector in zip(coefficients, basis)
    ))
    assert all(coefficient != 0 for coefficient in coefficients)
    assert delta != 0
    assert rows * coefficient_vector(delta, monomials) == sp.zeros(rows.rows, 1)
    return sp.expand(sparse_base(a, b, k, r) + delta), delta, len(basis), len(keys)


def valuation(poly, variable):
    terms = sp.Poly(sp.expand(poly), variable).terms()
    assert terms
    return min(monomial[0] for monomial, _ in terms)


def primary_resultant(poly, D):
    phi = sp.expand(
        sigma**D * poly.subs(
            {x: X / sigma, y: 1 / sigma}, simultaneous=True
        )
    )
    F = sp.diff(phi, X)
    G = sp.expand(D * phi - sigma * sp.diff(phi, sigma) - X * F)
    return phi, F, G, sp.factor(sp.resultant(F, G, X))


def chart_low_terms(poly, a: int, b: int, k: int, r: int):
    """Return the nonzero canonical-chart terms with exponent e<=b."""
    M, N = a * r, (k + b) * r
    chart = sp.expand(poly.subs(
        {x: t**b, y: t**(-a) + t**(a * (k - 1)) * w},
        simultaneous=True,
    ))
    shift = a * N
    cleared = sp.Poly(sp.expand(t**shift * chart), t, w)
    low = []
    for (shifted_e, h), coefficient in cleared.terms():
        e = shifted_e - shift
        if e <= b:
            low.append((e, h, sp.expand(coefficient)))
    return sorted(low)


def digest(poly):
    """Stable short digest for the exact full-kernel specialization."""
    canonical = str(sp.Poly(sp.expand(poly), x, y).as_expr())
    return hashlib.sha256(canonical.encode()).hexdigest()[:16]


def translated_q3_control():
    """Return the explicit beta=1 translated-prefix q=3 control."""
    return sp.expand(
        x**4 * (y**6 + 1) - 2 * x**3 * y**4 - 2 * x**2 * y**5
        + x * (2 * y**3 + 2) + y**4 + y
    )


def check_primitive_controls():
    controls = (
        (2, 1, 2, 2),
        (2, 1, 2, 3),
        (2, 1, 2, 4),
        (3, 2, 2, 2),
        (2, 9, 10, 2),
    )
    results = []
    for a, b, k, r in controls:
        assert sp.gcd(a, b) == 1
        M, N, D = a * r, (k + b) * r, (a + k + b) * r
        P, delta, dimension, row_count = full_kernel_sample(a, b, k, r)
        Pxy = sp.Poly(P, x, y)
        assert Pxy.degree(x) == M
        assert Pxy.degree(y) == N
        assert Pxy.coeff_monomial(x**M * y**N) == 1

        # Directly replay the retained prefix.  The full kernel contributes no
        # term at e<=b; the sparse base contributes b**r*w**r+t**b.
        low = chart_low_terms(P, a, b, k, r)
        assert low == [(0, r, b**r), (b, 0, 1)]

        phi, F, G, resultant = primary_resultant(P, D)
        got = valuation(resultant, sigma)
        expected = M * (D - k - 1) - b
        assert got == expected
        assert sp.Poly(F, X).degree() == M - 1
        assert sp.Poly(G, X).degree() == M
        assert sp.factor(sp.gcd(sp.diff(P, x), sp.diff(P, y))) == 1
        assert sp.factor(sp.gcd(F, G)) == 1

        # Projective sigma versus the canonical t parameter.  For primitive
        # (a,b), sigma=t**a and no additional base-cover factor remains.
        pulled_t = sp.expand(resultant.subs(sigma, t**a))
        assert valuation(pulled_t, t) == a * got
        results.append({
            "parameters": (a, b, k, r),
            "kernel_dimension": dimension,
            "retained_rows": row_count,
            "delta_terms": len(sp.Poly(delta, x, y).terms()),
            "delta_digest": digest(delta),
            "primary_order": got,
            "predicted": expected,
            "t_order": valuation(pulled_t, t),
        })
    return results


def check_base_cover_correction():
    """Replay the nonprimitive note64 member and the valuation conversion."""
    a = b = k = r = 2
    M, N, D = a * r, (k + b) * r, (a + k + b) * r
    base = sparse_base(a, b, k, r)
    delta = sp.expand((x * y - 1) * (x * y**2 - y - 1))
    P = sp.expand(base + delta)
    monomials, _, rows = jet_matrix(a, b, k, r)
    assert rows * coefficient_vector(delta, monomials) == sp.zeros(rows.rows, 1)
    assert chart_low_terms(P, a, b, k, r) == [(0, r, b**r), (b, 0, 1)]
    _, _, _, resultant = primary_resultant(P, D)
    got = valuation(resultant, sigma)
    assert got == 32
    assert got != M * (D - k - 1) - b

    # The canonical map factors through s=t**g, g=gcd(a,b):
    # (t**b,t**(-a)+t**(a*(k-1))*w)=(s**(b/g),s**(-a/g)+s**((a/g)*(k-1))*w).
    g = int(sp.gcd(a, b))
    abar, bbar = a // g, b // g
    assert sp.expand(
        (t**b) - (t**g)**bbar
    ) == 0
    assert sp.expand(
        (t**(-a) + t**(a * (k - 1)) * w)
        - ((t**g)**(-abar) + (t**g)**(abar * (k - 1)) * w)
    ) == 0
    pulled_t = sp.expand(resultant.subs(sigma, t**a))
    pulled_s = sp.expand(resultant.subs(sigma, s**abar))
    assert valuation(pulled_t, t) == a * got
    assert valuation(pulled_s, s) == abar * got
    return {
        "parameters": (a, b, k, r),
        "g": g,
        "projective_order": got,
        "t_order": valuation(pulled_t, t),
        "primitive_base_order": valuation(pulled_s, s),
        "unrepaired_formula": M * (D - k - 1) - b,
    }


def check_translated_slice():
    """Keep the q=3 translated prefix separate from the canonical kernel."""
    P = translated_q3_control()
    # y=t**(-2)+t+t**2*w is the beta=1 translated graph; its retained
    # prefix rows through t**1 are w**2+t (higher terms remain).
    translated = sp.expand(P.subs(
        {x: t, y: t**-2 + t + t**2 * w}, simultaneous=True
    ))
    assert translated.coeff(t, 0) == w**2
    assert translated.coeff(t, 1) == 1
    assert all(translated.coeff(t, e) == 0 for e in range(-20, 0))

    # The same polynomial is not in the canonical (beta=0) kernel: it leaks
    # at t**(-2) and t**(-1)*w, although the translated slice is retained.
    canonical = sp.expand(P.subs(
        {x: t, y: t**-2 + t**2 * w}, simultaneous=True
    ))
    assert canonical.coeff(t, -2) == 1
    assert canonical.coeff(t, -1) == -2 * w

    _, F, G, resultant = primary_resultant(P, D=10)
    assert valuation(resultant, sigma) == 27
    assert sp.factor(sp.gcd(F, G)) == 1
    return {
        "translated_primary_order": 27,
        "canonical_leakage": {"t^-2": 1, "t^-1*w": -2},
    }


def main():
    primitive = check_primitive_controls()
    cover = check_base_cover_correction()
    translated = check_translated_slice()
    print("PASS bounded primitive retained-prefix candidate")
    print("canonical full-kernel controls:", primitive)
    print("base-cover conversion:", cover)
    print("translated-prefix control:", translated)
    print("uniform primitive theorem and source/Keller bridge: OPEN")


if __name__ == "__main__":
    main()
