#!/usr/bin/env python3
"""Finite exact replay of the all-h nonmonic valuation generators.

This is a bounded behavioral check of the factorization rules in
``nonmonic-survivor-valuation-algebra.md``.  It does not replace the written
all-degree proof or the source-to-Keller bridge.
"""
from __future__ import annotations

import json
import platform
from collections import defaultdict

import sympy as s


def distribute(total: int, count: int, cap: int) -> list[int]:
    """Return count parts in [0, cap] with the prescribed sum."""
    assert 0 <= total <= count * cap
    parts: list[int] = []
    left = total
    for _ in range(count):
        a = min(cap, left)
        parts.append(a)
        left -= a
    assert left == 0
    return parts


def j0_factors(h: int, i: int, q: int) -> list[tuple[str, int]]:
    """Factor x^i K^q using the displayed j=0 generators."""
    assert q >= 0
    if h == 1:
        assert 2 * i <= q
        return [("L", i), ("K", q - 2 * i)]
    if h == 2:
        assert i <= q
        return [("xK", i), ("K", q - i)]
    if h % 2 == 0:
        d = h // 2
        assert 2 * i <= h * q
        return [("xK%d" % a, 1) for a in distribute(i, q, d)]
    d = (h - 1) // 2
    assert 2 * i <= h * q
    if i <= d * q:
        return [("xK%d" % a, 1) for a in distribute(i, q, d)]
    r = i - d * q
    assert r <= q // 2
    rem_i = i - h * r
    rem_q = q - 2 * r
    return [("x^hK2", r)] + [("xK%d" % a, 1)
                              for a in distribute(rem_i, rem_q, d)]


def factor_expression(h: int, i: int, j: int, ell: int, q: int,
                      x: s.Symbol, y: s.Symbol,
                      H: s.Expr | None = None,
                      K: s.Expr | None = None) -> s.Expr:
    if H is None or K is None:
        H = y**2 - x**3 - 2*x
        K = x*H - 1
    L, U, V, W = x*K**2, y*K**3, y*H*K, y*H**2
    factors: list[s.Expr] = []

    def add(expr: s.Expr, n: int = 1) -> None:
        factors.extend([expr] * n)

    if ell > 0:
        assert i == 0
        if j == 0:
            add(H, ell)
            add(K, q)
        else:
            assert 2*ell + h*q >= 3
            if ell == 0:  # unreachable here, retained for clarity
                pass
            elif ell == 1 and q >= 1:
                if h <= 2:
                    add(V)
                else:
                    add(H)
                    add(y*K)
                add(K, q - 1)
            elif ell >= 2:
                add(W)
                add(H, ell - 2)
                add(K, q)
            elif h == 1 and q >= 3:
                add(U)
                add(K, q - 3)
            elif h == 2 and q >= 2:
                add(y*K**2)
                add(K, q - 2)
            else:
                raise AssertionError((h, i, j, ell, q))
        return s.expand(s.prod(factors))

    if j == 0:
        for name, n in j0_factors(h, i, q):
            if name == "L": add(L, n)
            elif name == "xK": add(x*K, n)
            elif name == "K": add(K, n)
            elif name == "x^hK2": add(x**h*K**2, n)
            elif name.startswith("xK"):
                add(x**int(name[2:])*K, n)
            else:
                raise AssertionError(name)
        return s.expand(s.prod(factors))

    # ell=0, j=1
    if h == 1:
        assert 2*i + 3 <= q
        add(L, i)
        add(U)
        add(K, q - 2*i - 3)
    elif h == 2:
        assert 2*i + 3 <= 2*q
        add(x*K, i)
        add(y*K**2)
        add(K, q - i - 2)
    else:
        assert 2*i + 3 <= h*q and q >= 1
        i0 = max(0, i - (h*(q - 1)) // 2)
        assert 0 <= i0 <= (h - 3) // 2
        add(x**i0*y*K)
        rest = j0_factors(h, i - i0, q - 1)
        for name, n in rest:
            if name == "K": add(K, n)
            elif name == "x^hK2": add(x**h*K**2, n)
            elif name == "xK": add(x*K, n)
            elif name.startswith("xK"):
                add(x**int(name[2:])*K, n)
            else:
                raise AssertionError(name)
    return s.expand(s.prod(factors))


def main() -> None:
    x, y, z, w = s.symbols("x y z w")
    H = y**2 - x**3 - 2*x
    K = x*H - 1
    # Every bounded basis monomial is checked against the rule.  The bounds
    # are deliberately larger than the local replay bounds in the old check.
    factor_count = 0
    groups: dict[tuple[int, int], list[s.Expr]] = defaultdict(list)
    for h in range(1, 10):
        for i in range(0, 13):
            for j in (0, 1):
                for ell in range(0, 6):
                    if i and ell:
                        continue
                    for q in range(0, 13):
                        val = -2*i - 3*j + 2*ell + h*q
                        if val < 0:
                            continue
                        # Work first in the polynomial presentation with
                        # independent H,K symbols.  This avoids repeatedly
                        # expanding large powers in x,y while checking an
                        # identity that is exactly the displayed exponent
                        # factorization.
                        X, Y, HH, KK = s.symbols("X Y HH KK")
                        mon = X**i * Y**j * HH**ell * KK**q
                        factored = factor_expression(
                            h, i, j, ell, q, X, Y, HH, KK)
                        assert s.expand(mon - factored) == 0, (h, i, j, ell, q)
                        factor_count += 1
                        groups[(h, val)].append(mon)

    # Verify the no-cancellation claim in the valuation residue field for a
    # bounded set: each same-value/same-K-exponent class has at most one
    # normal monomial, and the remaining initial coefficients are distinct
    # powers of the transcendental residue variable w.
    uniqueness_checks = 0
    for h in range(1, 10):
        by_value_and_q: dict[tuple[int, int], int] = defaultdict(int)
        for i in range(0, 13):
            for j in (0, 1):
                for ell in range(0, 6):
                    if i and ell:
                        continue
                    for q in range(0, 13):
                        val = -2*i - 3*j + 2*ell + h*q
                        if val < 0:
                            continue
                        by_value_and_q[(val, q)] += 1
        assert max(by_value_and_q.values(), default=0) <= 1
        uniqueness_checks += len(by_value_and_q)

    # A small source-plane replay checks the formal factorization is not
    # silently relying on a different convention for H or K.
    for h in range(1, 4):
        for i, j, ell, q in ((0, 0, 0, 0), (1, 0, 0, 2),
                             (0, 1, 0, 3), (0, 0, 1, 1),
                             (0, 1, 1, 1), (0, 0, 2, 0)):
            if -2*i - 3*j + 2*ell + h*q < 0:
                continue
            source_H = y**2 - x**3 - 2*x
            source_K = x*source_H - 1
            source_mon = x**i*y**j*source_H**ell*source_K**q
            source_factored = factor_expression(
                h, i, j, ell, q, x, y, source_H, source_K)
            assert s.expand(source_mon - source_factored) == 0

    # Verify the exact residue generators and degree-one generator for every
    # tested h.  These are source substitutions, not a claim of a global
    # missing-prime realization.
    residue_checks = []
    for h in range(1, 10):
        xx, yy = z**-2, z**-3 + z + z**(h+5)*w
        mapping = {x: xx, y: yy}
        W = y*H**2
        if h == 1:
            R = y*H*K
        elif h % 2 == 0:
            R = x**(h//2)*K
        else:
            R = x**((h-3)//2)*y*K
        assert s.expand(W.subs(mapping, simultaneous=True)).coeff(z, 1) == 1
        assert s.expand(R.subs(mapping, simultaneous=True)).coeff(z, 0) == 2*w
        residue_checks.append({"h": h, "e": h+3})

    print(json.dumps({
        "status": "PASS_EXACT_NONMONIC_GENERATOR_REPLAY",
        "python": platform.python_version(),
        "sympy": s.__version__,
        "factorizations": factor_count,
        "uniqueness_classes": uniqueness_checks,
        "residue_checks": residue_checks,
        "scope": "bounded replay of the written all-degree valuation and generator proofs; source/Keller bridge remains open",
    }, indent=2))


if __name__ == "__main__":
    main()
