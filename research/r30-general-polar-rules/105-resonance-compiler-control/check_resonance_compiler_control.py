#!/usr/bin/env python3
"""Independent exact controls for the resonant native compiler.

This file deliberately does not import the author checker.  It reconstructs
the quotient normal form with an explicit lambda parameter, checks the
module/ideal distinction, verifies the weighted recursion on finite rows, and
replays the original-source moment on two canonical sources.  A PASS is only
an exact finite regression; the accompanying note carries the universal
algebra and its scope.
"""
from __future__ import annotations

from functools import lru_cache
import json
import sympy as sp


t, v, z = sp.symbols("t v z")


def bracket(f: sp.Expr, g: sp.Expr) -> sp.Expr:
    """J_(t,v)(f,g), with the source convention used by the notes."""
    return sp.expand(sp.diff(f, t) * sp.diff(g, v)
                     - sp.diff(f, v) * sp.diff(g, t))


def _field_lambda(lam: sp.Expr) -> sp.Expr:
    lam = sp.sympify(lam)
    if lam == 0:
        raise ValueError("lambda must be nonzero in the compiler field")
    return lam


@lru_cache(maxsize=None)
def monomial_certificate(i: int, j: int, b: int, r: int,
                         lam: sp.Expr) -> tuple[sp.Expr, sp.Expr]:
    """Return (normal form in z, explicit primitive) for t^i v^j.

    The recursion is derived directly from D_lambda(t^(I+1)v^(J+1)); it is
    intentionally separate from the rising-factorial implementation in the
    author checker.
    """
    lam = _field_lambda(lam)
    if b < 1 or r < 2 or i < 0 or j < 0:
        raise ValueError("invalid monomial or principal exponents")
    f0 = v**r + lam * t**b

    # Boundary classes are exact, including the lambda factor in the first
    # primitive.  For b=1 every monomial reaches this boundary.
    if i == b - 1:
        return sp.Integer(0), v**(j + 1) / (lam * b * (j + 1))
    if j == r - 1:
        return sp.Integer(0), -t**(i + 1) / (r * (i + 1))

    if i >= b:
        I, J = i - b, j
        a = r * (I + 1)
        c = b * (J + 1)
        den = a + c
        nf, prim = monomial_certificate(I, J, b, r, lam)
        # D_lambda(t^(I+1)v^(J+1)) + a*f0*t^I v^J
        #       = lambda*(a+c)*t^(I+b)v^J.
        return (sp.expand(sp.Rational(a, 1) / (lam * den) * z * nf),
                sp.expand(sp.Rational(a, 1) / (lam * den) * f0 * prim
                          + t**(I + 1) * v**(J + 1) / (lam * den)))

    if j >= r:
        I, J = i, j - r
        a = r * (I + 1)
        c = b * (J + 1)
        den = a + c
        nf, prim = monomial_certificate(I, J, b, r, lam)
        # D_lambda(t^(I+1)v^(J+1)) - c*f0*t^I v^J
        #       = -(a+c)*t^I v^(J+r).
        return (sp.expand(sp.Rational(c, den) * z * nf),
                sp.expand(sp.Rational(c, den) * f0 * prim
                          - t**(I + 1) * v**(J + 1) / den))

    return t**i * v**j, sp.Integer(0)


def normal_form(poly: sp.Expr, b: int, r: int,
                lam: sp.Expr) -> tuple[sp.Expr, sp.Expr]:
    """Return (Pi_lambda(poly), primitive) by monomial assembly."""
    nf = sp.Integer(0)
    prim = sp.Integer(0)
    for (i, j), coeff in sp.Poly(sp.expand(poly), t, v).terms():
        one_nf, one_prim = monomial_certificate(i, j, b, r, lam)
        nf += coeff * one_nf
        prim += coeff * one_prim
    return sp.expand(nf), sp.expand(prim)


def closed_normal_form(i: int, j: int, b: int, r: int,
                      lam: sp.Expr) -> sp.Expr:
    """Closed rising-factorial formula, including lambda^{-A}."""
    lam = _field_lambda(lam)
    A, ii = divmod(i, b)
    B, jj = divmod(j, r)
    if ii == b - 1 or jj == r - 1:
        return sp.Integer(0)
    alpha = sp.Rational(ii + 1, b)
    beta = sp.Rational(jj + 1, r)
    coeff = (lam**(-A) * sp.rf(alpha, A) * sp.rf(beta, B)
             / sp.rf(alpha + beta, A + B))
    return sp.expand(coeff * z**(A + B) * t**ii * v**jj)


def weight(poly: sp.Expr, b: int, r: int) -> int | None:
    terms = sp.Poly(sp.expand(poly), t, v).terms()
    if not terms:
        return None
    return min(r * i + b * j for (i, j), coeff in terms if coeff != 0)


def weight_part(poly: sp.Expr, target: int, b: int, r: int) -> sp.Expr:
    out = sp.Integer(0)
    for (i, j), coeff in sp.Poly(sp.expand(poly), t, v).terms():
        if r * i + b * j == target:
            out += coeff * t**i * v**j
    return sp.expand(out)


def leading_primitive(b: int, r: int, q: int, lam: sp.Expr,
                      kappa: sp.Expr = sp.Integer(1)) -> sp.Expr:
    """Q with J(v^r+lambda*t^b,Q)=kappa*t^(b*q-1)."""
    lam = _field_lambda(lam)
    if q < 1:
        raise ValueError("q must be positive")
    coeff = sp.sympify(kappa) / (lam * b)
    out = sp.Integer(0)
    for j in range(q):
        if j:
            coeff *= sp.Rational(r * (q - j), 1) / (lam * (r * j + 1))
        out += coeff * t**(b * (q - 1 - j)) * v**(r * j + 1)
    return sp.expand(out)


def formal_compile(B: sp.Expr, rhs: sp.Expr, b: int, r: int,
                   lam: sp.Expr, extra: int) -> tuple[sp.Expr, dict | None]:
    """Compile a finite weight window; never claims an infinite solution."""
    lam = _field_lambda(lam)
    f0 = v**r + lam * t**b
    tail = sp.expand(B - f0)
    principal_weight = r * b
    if any(r * i + b * j <= principal_weight
           for (i, j), coeff in sp.Poly(tail, t, v).terms()
           if coeff != 0):
        raise ValueError("B has a term on or below the principal weight")
    rhs = sp.expand(rhs)
    if rhs == 0:
        return sp.Integer(0), None
    start = weight(rhs, b, r)
    assert start is not None
    shift = r * b - r - b
    Q = sp.Integer(0)
    for target in range(start, start + extra + 1):
        current = sp.expand(rhs - bracket(B, Q))
        residual = weight_part(current, target, b, r)
        nf, correction = normal_form(residual, b, r, lam)
        if nf != 0:
            return Q, {"weight": target, "class": sp.expand(nf)}
        assert sp.expand(bracket(f0, correction) - residual) == 0
        if correction != 0:
            expected = target - shift
            assert all(r * i + b * j == expected
                       for (i, j), coeff in sp.Poly(correction, t, v).terms()
                       if coeff != 0)
        Q = sp.expand(Q + correction)
    return Q, None


def weighted_kernel_dimension(b: int, r: int, lam: sp.Expr,
                              max_weight: int) -> int:
    """Check ker D_lambda on each weight and return tested dimensions."""
    lam = _field_lambda(lam)
    f0 = v**r + lam * t**b
    checked = 0
    for w in range(max_weight + 1):
        source = [(i, j) for i in range(w // r + 1)
                  for j in range(w // b + 1) if r * i + b * j == w]
        outputs = set()
        columns = []
        for i, j in source:
            image = sp.Poly(bracket(f0, t**i * v**j), t, v)
            data = {(a, c): coeff for (a, c), coeff in image.terms()
                    if coeff != 0}
            columns.append(data)
            outputs.update(data)
        rows = sorted(outputs)
        matrix = (sp.zeros(0, len(columns)) if not rows else
                  sp.Matrix([[col.get(row, 0) for col in columns]
                             for row in rows]))
        nullity = len(matrix.nullspace())
        expected = int(w % (r * b) == 0)
        assert nullity == expected, (b, r, w, nullity, expected)
        if expected:
            m = w // (r * b)
            vec = sp.Matrix([sp.Poly(f0**m, t, v).coeff_monomial(t**i * v**j)
                             for i, j in source])
            assert vec != sp.zeros(len(source), 1)
            assert matrix * vec == sp.zeros(len(rows), 1)
        checked += 1
    return checked


def canonical_pullback(a: int, b: int, k: int, r: int,
                       lam: sp.Expr, delta_terms: list[tuple[sp.Expr, int, int]]) -> sp.Expr:
    """P pulled back by x=t^b, y=t^-a(1+t^(ak)v/b)."""
    Y = 1 + t**(a * k) * v / sp.Integer(b)
    H = sp.expand(sp.cancel(t**(-a * k) * Y**k * (Y**b - 1)))
    delta = sp.Add(*(coeff * t**(b * i - a * j) * Y**j
                     for coeff, i, j in delta_terms), evaluate=False)
    return sp.expand(sp.cancel(H**r + lam * t**b + delta))


def source_moment(a: int, b: int, k: int, r: int,
                  lam: sp.Expr, kappa: sp.Expr,
                  delta_terms: list[tuple[sp.Expr, int, int]]) -> dict:
    B = canonical_pullback(a, b, k, r, lam, delta_terms)
    h = b + a * (k - 1) - 1
    jacobian = sp.expand(
        sp.diff(t**b, t) * sp.diff(t**(-a) + t**(a * (k - 1)) * v / b, v))
    assert jacobian == t**h
    mu = sp.expand(sum(coeff for coeff, i, j in delta_terms
                        if b * i - a * j == b + 1))
    low = sp.Add(*(weight_part(B, W, b, r)
                   for W in range(0, r * b + r + 1)), evaluate=False)
    expected_low = v**r + lam * t**b + mu * t**(b + 1)
    assert sp.expand(low - expected_low) == 0
    assert (h + 1) % b == 0
    q = (h + 1) // b
    Q = leading_primitive(b, r, q, lam, kappa)
    first = normal_form(bracket(mu * t**(b + 1), Q), b, r, lam)[0]
    C = (sp.Rational(b + 1, b) + q - 1)
    C *= sp.rf(sp.Rational(1, b), q) / sp.rf(
        sp.Rational(1, b) + sp.Rational(1, r), q)
    expected_first = (sp.sympify(kappa) * mu * C * lam**(-(q + 1))
                      * z**q)
    assert sp.expand(first - expected_first) == 0
    return {"h": h, "q": q, "mu": mu, "first_class": sp.factor(first),
            "cleared_class": sp.factor(sp.expand(first * lam**(q + 1)))}


def main() -> None:
    counts: dict[str, int] = {}

    # Independent primitive certificates and the lambda-aware closed form.
    count = 0
    for b in range(1, 5):
        for r in range(2, 5):
            for lam in (sp.Integer(2), sp.Integer(3)):
                f0 = v**r + lam * t**b
                for i in range(7):
                    for j in range(7):
                        nf, prim = monomial_certificate(i, j, b, r, lam)
                        assert sp.expand(t**i * v**j
                                         - nf.subs(z, f0)
                                         - bracket(f0, prim)) == 0
                        assert sp.expand(nf - closed_normal_form(
                            i, j, b, r, lam)) == 0
                        count += 1
    counts["lambda_normal_form_certificates"] = count

    # Image annihilation and module-vs-ideal: im(D) is a K[z]-submodule,
    # but not an ideal in K[t,v].
    count = 0
    for b in range(2, 5):
        for r in range(2, 5):
            f0 = v**r + 2 * t**b
            for i in range(6):
                for j in range(6):
                    assert normal_form(bracket(f0, t**i * v**j), b, r, 2)[0] == 0
                    count += 1
    counts["image_annihilation_controls"] = count
    f02 = v**3 + t**2
    g = bracket(f02, t * v)
    assert normal_form(g, 2, 3, 1)[0] == 0
    nonideal_class = normal_form(v * g, 2, 3, 1)[0]
    assert nonideal_class == -sp.Rational(6, 7) * z * v
    assert normal_form(f02 * g, 2, 3, 1)[0] == 0
    counts["module_not_ideal_controls"] = 1

    # Invariant gauge: the bounded homogeneous kernels are exactly powers of
    # f0, and exact B-powers remove the same ambiguity for a deformed B.
    counts["kernel_weight_rows"] = weighted_kernel_dimension(2, 3, 2, 32)
    counts["kernel_weight_rows"] += weighted_kernel_dimension(3, 2, 2, 32)
    Bmixed = v**2 + 2 * t**3 + t**4 + t**2 * v
    assert bracket(Bmixed, Bmixed**3) == 0
    counts["invariant_gauge_controls"] = 1

    # A mixed term can cancel the apparent separable obstruction; the full
    # recursion therefore retains every native monomial at a weight.
    Bmix = t**3 + (v + t**2)**2
    qmix = leading_primitive(3, 2, 2, 1).subs(v, v + t**2)
    assert bracket(Bmix, qmix) == t**5
    _, failure = formal_compile(Bmix, t**5, 3, 2, 1, extra=16)
    assert failure is None
    _, sep_failure = formal_compile(t**3 + v**2 + t**4, t**5,
                                    3, 2, 1, extra=4)
    assert sep_failure and sep_failure["weight"] == 12
    counts["mixed_cancellation_controls"] = 2

    # First post-resonance classes, including k=1 (q=1), arbitrary nonunit
    # integer lambda values, and a finite recursion failure independent of a
    # guessed mate degree.
    source_b2 = source_moment(2, 3, 1, 2, 2, 5, [(5, 2, 1)])
    assert source_b2["q"] == 1 and source_b2["mu"] == 5
    assert source_b2["first_class"] != 0
    source_weight21 = source_moment(2, 9, 10, 2, 2, 3, [(5, 2, 4)])
    assert source_weight21["q"] == 3 and source_weight21["mu"] == 5
    assert source_weight21["cleared_class"] == (
        sp.Rational(42560, 134937) * 3 * 5 * z**3)
    counts["original_source_moment_controls"] = 2

    # Direct compiler failures at the first post-resonance target.  The full
    # source Q is irrelevant: a nonzero class already rules out every formal,
    # hence every finite-pole polynomial pullback.
    Bneg = v**3 + 2 * t**2 + 5 * t**3
    _, failure = formal_compile(Bneg, 3 * t**3, 2, 3, 2, extra=5)
    assert failure and failure["weight"] == 12
    Bweight21 = v**2 + 2 * t**9 + 5 * t**10
    _, failure21 = formal_compile(Bweight21, 3 * t**26, 9, 2, 2, extra=4)
    assert failure21 and failure21["weight"] == 54
    counts["first_obstruction_recursion_controls"] = 2

    # b=1 has zero principal cokernel and is formally surjective; this is a
    # limit of the local method, not an exclusion of global polynomial mates.
    B1 = v**2 + 2 * t + t**2 + t * v
    _, b1_failure = formal_compile(B1, t**3 + 2 * v**2 + t * v, 1, 2, 2,
                                   extra=18)
    assert b1_failure is None
    counts["b1_formal_surjectivity_controls"] = 1

    print(json.dumps({
        "status": "PASS exact independent controls",
        "counts": counts,
        "nonideal_class": str(nonideal_class),
        "k1_control": {key: str(value) for key, value in source_b2.items()},
        "weight21_control": {key: str(value)
                              for key, value in source_weight21.items()},
        "scope": (
            "field-level compiler algebra and finite source controls; "
            "no arbitrary-RNS coverage, no mu=0 closure, no global mate "
            "theorem, no JC2 conclusion"),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
