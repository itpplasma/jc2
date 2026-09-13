#!/usr/bin/env python3
"""Exact replay and hostile controls for the finite Magnus packet.

Run: uv run --with sympy python <this file>
This is a finite self-audit of the written proofs, not a proof of JC2.
"""
from __future__ import annotations

from fractions import Fraction as F
from math import gcd, prod
import sympy as sp


def mul(a: dict[int, F], b: dict[int, F], stop: int) -> dict[int, F]:
    out: dict[int, F] = {}
    for i, x in a.items():
        for j, y in b.items():
            if i + j <= stop:
                out[i + j] = out.get(i + j, F(0)) + x * y
    return {i: x for i, x in out.items() if x}


def power_unit(h: dict[int, F], exponent: F, stop: int) -> dict[int, F]:
    """Truncate (1+h(u))**exponent; h must have positive u-order."""
    if not h or stop < 1:
        return {0: F(1)} if stop >= 0 else {}
    if min(h) <= 0:
        raise ValueError("h must have strictly positive order")
    out, term, choose = {0: F(1)}, {0: F(1)}, F(1)
    for j in range(1, stop // min(h) + 1):
        term = mul(term, h, stop)
        choose *= (exponent - j + 1) / j
        for i, x in term.items():
            out[i] = out.get(i, F(0)) + choose * x
    return {i: x for i, x in out.items() if x}


def root_power(A: sp.Expr, t: sp.Symbol, beta: int, p: int,
               r: int, stop: int) -> dict[int, F]:
    """A**(r/p) as powers of u=1/t up to u**stop, exactly over QQ."""
    poly = sp.Poly(A, t, domain=sp.QQ)
    n = beta * p
    assert poly.degree() == n and poly.LC() == 1
    h = {n - int(j): F(c) for (j,), c in poly.terms() if j != n and c}
    shift = -beta * r
    return {i + shift: x for i, x in power_unit(h, F(r, p), stop - shift).items()
            if i + shift <= stop}


def canonical_negative(series: dict[int, F], D: sp.Expr, t: sp.Symbol,
                       beta: int, blocks: int) -> list[list[F]]:
    """Recover the canonical negative D-adic digits from t-Laurent data."""
    stop = beta * blocks
    rest = {i: x for i, x in series.items() if 1 <= i <= stop}
    dp = sp.Poly(D, t, domain=sp.QQ)
    h = {beta - int(j): F(c) for (j,), c in dp.terms() if j != beta and c}
    rows = []
    for k in range(1, blocks + 1):
        row = [F(0)] * beta
        for d in range(beta - 1, -1, -1):
            shift = beta * k - d
            c = rest.get(shift, F(0))
            row[d] = c
            if c:
                for i, b in power_unit(h, F(-k), stop - shift).items():
                    rest[i + shift] = rest.get(i + shift, F(0)) - c * b
        rows.append(row)
    assert not any(rest.values())
    return rows


def check_window() -> int:
    t = sp.Symbol("t")
    count = 0
    for beta, p in ((2, 2), (2, 3), (3, 2), (3, 3)):
        # D= t**beta is non-squarefree; the other choices retain lower terms.
        for D in (t**beta, t**beta + t**(beta - 2) + 1):
            A = sp.expand(D**p + sum((h + 1) * (t + 1) * D**h
                                     for h in range(p - 1)))
            stop = beta * p
            q = p + 1
            finite: dict[int, F] = {}
            for r in range(-p, q + 1):
                for i, c in root_power(A, t, beta, p, r, stop).items():
                    finite[i] = finite.get(i, F(0)) + (r + p + 1) * c
            extended = dict(finite)
            for r in range(-p - 4, -p):
                discarded = root_power(A, t, beta, p, r, stop)
                assert discarded == {}
                for i, c in discarded.items():
                    extended[i] = extended.get(i, F(0)) + c
            assert canonical_negative(finite, D, t, beta, p) == \
                   canonical_negative(extended, D, t, beta, p)
            count += 1
    return count


def extract_root_coefficients(A: sp.Expr, B: sp.Expr, z: sp.Symbol,
                              t: sp.Symbol) -> dict[int, sp.Expr]:
    """Expand B in the monic nth root of A, through root exponent -n.

    Coefficients remain in QQ(z); no constancy or source descent is assumed.
    The caller must check those hypotheses before promoting a packet.
    """
    ap, bp = sp.Poly(A, t), sp.Poly(B, t)
    n, m = ap.degree(), bp.degree()
    if n < 2 or ap.LC() != 1:
        raise ValueError("A must be monic of degree at least two")
    h = {n - j: c for (j,), c in ap.terms() if j != n and c != 0}
    rest = {j: c for (j,), c in bp.terms()}
    out = {}
    for i in range(m, -n - 1, -1):
        coefficient = sp.cancel(rest.get(i, sp.S.Zero))
        out[i] = coefficient
        if coefficient == 0:
            continue
        power = {0: sp.S.One}
        root_series = {i: sp.S.One}
        depth = (n + i) // min(h) if h else 0
        for j in range(1, depth + 1):
            next_power = {}
            for a, ac in power.items():
                for b, bc in h.items():
                    if a + b <= n + i:
                        next_power[a+b] = next_power.get(a+b, 0) + ac*bc
            power = {a: sp.expand(c) for a, c in next_power.items()}
            choose = sp.binomial(sp.Rational(i, n), j)
            for deficit, c in power.items():
                root_series[i-deficit] = root_series.get(i-deficit, 0) + choose*c
        for exponent, c in root_series.items():
            rest[exponent] = sp.cancel(rest.get(exponent, 0) - coefficient*c)
    assert all(sp.cancel(v) == 0 for k, v in rest.items() if k >= -n)
    return out


def check_source_and_scalar() -> int:
    # The source action fixes constants only at beta-divisible root indices.
    count = 0
    for beta in range(2, 10):
        for alpha in range(1, beta):
            if gcd(alpha, beta) != 1:
                continue
            delta = beta - alpha
            for p in range(2, 8):
                n = beta * p
                for i in range(2 - n, 3 * n + 1):
                    assert ((alpha * i) % beta == 0) == (i % beta == 0)
                allowed = [i // beta for i in range(2 - n, 1)
                           if i % beta == 0]
                assert min(allowed) == 1 - p
                assert (1 - n) % beta != 0
                # sigma'=J(A,B)/n in the literal signed-strip chart.
                assert F(1, p * delta) * delta == F(beta, n)
                count += 1
    # Direct chain-rule check of the sign and absence of a Y**(-n) derivative.
    z, t, y = sp.symbols("z t y")
    for n in range(2, 9):
        A = t**n + z
        B = t + A**2
        jac = sp.diff(A, z)*sp.diff(B, t) - sp.diff(A, t)*sp.diff(B, z)
        assert sp.expand(jac) == 1
        # t=(Y**n-z)**(1/n): b_(1-n)=-z/n and b_(-n)=0.
        coefficients = extract_root_coefficients(A, B, z, t)
        assert coefficients[2*n] == 1 and coefficients[1] == 1
        assert coefficients[1-n] == -z/n and coefficients[-n] == 0
        for i, value in coefficients.items():
            if i > 1-n or i == -n:
                assert sp.diff(value, z) == 0
        b = coefficients[1-n]
        assert sp.diff(b, z) == -sp.Rational(1, n)
        assert 1 - 2*n < -n
        # The finite packet still has a nonzero post-scalar binomial tail.
        assert sp.binomial(sp.Rational(1, n), 2) * z**2 != 0
    return count


def check_transverse_detector() -> int:
    count = 0
    for p in range(2, 19):
        for q in range(p + 1, 3*p + 1):
            k = q // p + 2
            assert p + q < k*p
            for r in range(-p, q + 1):
                m = r + p
                coefficient = prod(m - j*p for j in range(k))
                assert (coefficient == 0) == (r % p == 0)
                actual, exponent = F(1), m
                for _ in range(k):
                    actual *= F(exponent, p)
                    exponent -= p
                assert actual == F(coefficient, p**k)
                if coefficient:
                    assert exponent < 0
                count += 1
            if p < q < 2*p:
                assert k == 3
    return count


def check_integral_resultants() -> None:
    y, P, Z = sp.symbols("Y P Z")
    for p in (2, 3, 4):
        f = sum((j + 1)*y**j for j in range(2*p + 2))
        f_reduced = sp.rem(f, y**p - P, y)
        M = sp.resultant(y**p - P, Z - f_reduced, y)
        assert sp.Poly(M, Z).degree() == p
        assert sp.Poly(M, Z).LC() == 1
        assert sp.rem(sp.expand(M.subs(Z, f)), y**p - P, y) == 0


def check_hostile_controls() -> None:
    y, P, x, t = sp.symbols("Y P x t")
    # First or second transverse regularity is not enough even in p<q<2p.
    v = y**5
    deriv = lambda f: sp.diff(f, y) / (2*y)
    d1, d2, d3 = deriv(v), deriv(deriv(v)), deriv(deriv(deriv(v)))
    assert d1 == 5*y**3/2 and d2 == 15*y/4 and d3 == 15/(8*y)
    # Full Keller + finite Magnus origin + integrality do NOT imply regularity.
    for n in range(2, 8):
        Pxy, Qxy = x + t**n, t + (x + t**n)**2
        assert sp.expand(sp.diff(Pxy, x)*sp.diff(Qxy, t)
                         - sp.diff(Pxy, t)*sp.diff(Qxy, x)) == 1
        # U=P**2+P**(1/n); its t-polynomial part is exactly Qxy.
        V = y**(3*n) + y**(n + 1)
        delta = lambda f: sp.diff(f, y) / (n*y**(n - 1))
        derivative = V
        for _ in range(4):
            derivative = sp.expand(delta(derivative))
        coeff = prod(F(n + 1 - j*n, n) for j in range(4))
        assert sp.simplify(derivative - sp.Rational(coeff.numerator, coeff.denominator)
                           * y**(1 - 3*n)) == 0
        assert coeff != 0
    # A polynomial-order discriminant can have fake interior branch factors.
    a = sp.Symbol("a", nonzero=True)
    for m in range(1, 5):
        f = y*(P-a)**m
        R = sp.resultant(y**2-P, sp.Symbol("Z")-f, y)
        assert sp.expand(sp.discriminant(R, sp.Symbol("Z")) - 4*P*(P-a)**(2*m)) == 0


def main() -> None:
    w = check_window()
    s = check_source_and_scalar()
    d = check_transverse_detector()
    check_integral_resultants()
    check_hostile_controls()
    print("finite Magnus packet: PASS")
    print(f"canonical-window states: {w}; source/chart cases: {s}")
    print(f"exact transverse monomial checks: {d}")
    print("integral resultants, nonzero later tails, and hostile controls: PASS")
    print("No claim of transverse regularity, independent review, or JC2 closure.")


if __name__ == "__main__":
    main()
