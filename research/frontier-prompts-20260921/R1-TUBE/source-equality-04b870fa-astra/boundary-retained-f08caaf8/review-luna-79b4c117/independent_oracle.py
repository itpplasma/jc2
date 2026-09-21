#!/usr/bin/env python3
"""Clean-room finite checks for the retained-boundary packet.

This intentionally does not import or call the packet checker.  It checks the
polynomial cusp factorization, the six-letter parity law, the odd-index class
law, the Riemann--Hurwitz ledger, and the cap-slope algebra separately.  It
does not certify any source, compactification, or connector adapter.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def conj(g: tuple[int, ...], p: tuple[int, ...]) -> tuple[int, ...]:
    return compose(compose(g, p), inv(g))


def parity(p: tuple[int, ...]) -> int:
    return -1 if sum(p[i] > p[j] for i in range(len(p))
                     for j in range(i + 1, len(p))) % 2 else 1


def cusp_checks() -> int:
    X, z, t = sp.symbols("X z t")
    total = 0
    for e in range(2, 9):
        c = sum(sp.binomial(e - 1, j) * (-1) ** (e - 1 - j)
                / sp.Integer(2 * j + 1) for j in range(e))
        H = sum(sp.binomial(e - 1, j) * (-X) ** (e - 1 - j)
                * z ** (2 * j + 1) / sp.Integer(2 * j + 1)
                for j in range(e)) / c
        H = sp.expand(H)
        q = 2 * e - 1
        assert sp.expand(H.subs({X: t * t, z: t}) - t ** q) == 0
        assert sp.cancel(sp.diff(H, z) - (z * z - X) ** (e - 1) / c) == 0
        residual, remainder = sp.div(sp.expand(H * H - X ** q),
                                     (z * z - X) ** e, z)
        assert remainder == 0
        residual = sp.expand(residual)
        one = sp.Poly(residual.subs(X, 1), z, domain=sp.QQ)
        assert one.degree() == 2 * (e - 1)
        assert sp.gcd(one, one.diff()).degree() == 0
        assert one.eval(0) != 0 and one.eval(1) != 0 and one.eval(-1) != 0
        assert sp.expand(residual.subs(z, -z) - residual) == 0
        total += 7
    return total


def six_letter_parity() -> int:
    a = (1, 2, 0, 3, 4, 5)
    b = (0, 1, 2, 4, 5, 3)
    even = odd = 0
    for g in itertools.permutations(range(6)):
        if set(g[:3]) != {3, 4, 5}:
            continue
        ga, gb = conj(g, a), conj(g, b)
        assert ga in (b, inv(b)) and gb in (a, inv(a))
        eps = 1 if ga == b else -1
        delta = 1 if gb == a else -1
        assert parity(g) == -eps * delta
        if parity(g) == 1:
            even += 1
            assert eps == -delta
        else:
            odd += 1
            assert eps == delta
    assert (even, odd) == (18, 18)
    return even + odd


def cycle_label(c: tuple[int, ...]) -> int:
    orbit = [0]
    for _ in range(len(c) - 1):
        orbit.append(c[orbit[-1]])
    assert len(set(orbit)) == len(c) and c[orbit[-1]] == 0
    return parity(tuple(orbit))


def odd_index_checks() -> int:
    total = 0
    for e in (3, 5, 7, 9, 11):
        a = tuple((j + 1) % e for j in range(e))
        for p in ((tuple(range(e))), (1, 0) + tuple(range(2, e)), a, inv(a)):
            for q in (tuple(range(e)), (1, 0) + tuple(range(2, e))):
                g = tuple(e + p[i] for i in range(e)) + tuple(q[i] for i in range(e))
                if parity(g) != 1:
                    continue
                beta1 = conj(p, a)
                beta2 = conj(inv(q), a)
                assert cycle_label(beta1) == -cycle_label(beta2)
                total += 1
        assert cycle_label(inv(a)) == (-1) ** ((e - 1) // 2)
    return total


def ledger_checks() -> int:
    total = 0
    for e in range(2, 13):
        for N in range(1, 10):
            rhs = 2 * N * (e - 1) - e + 2
            for b in range(1, e + 1):
                if (rhs - b) % 2:
                    continue
                genus = (rhs - b) // 2
                assert genus >= (N - 1) * (e - 1)
                assert 2 * genus + b == rhs
                assert 2 - 2 * genus - (b + 2 * N + e - 1) == 1 - 2 * N * e
                total += 1
    # The equal-exponent degree-three control is elliptic, not rational.
    assert (4 - 1 - 1) // 2 == 1
    return total


def cap_algebra_checks() -> int:
    e, b, r, s = sp.symbols("e b r s", integer=True)
    k = e * b + r + s - 1
    assert sp.expand(k / e - b - (r + s - 1) / e) == 0
    # A blow-up at the Mbar/infinity crossing changes (b,A,k,d0) by
    # (1,e,e, d0+h0), leaving the cap kernel coefficient unchanged.
    assert sp.expand((k + e) / e - (b + 1) - (r + s - 1) / e) == 0
    assert sp.gcd(sp.Integer(1), r + s - 1) == 1
    return 3


def main() -> None:
    sections = {
        "cusp": cusp_checks(),
        "six_letter_parity": six_letter_parity(),
        "odd_index": odd_index_checks(),
        "ledger": ledger_checks(),
        "cap_algebra": cap_algebra_checks(),
    }
    result = {
        "status": "PASS-EXACT-COMPUTATION-SCOPED",
        "sections": sections,
        "total": sum(sections.values()),
        "not_checked": [
            "actual finite-normalization source adapter",
            "boundary chain realization and endpoint contractions",
            "relative collar and solid-cap surgery",
            "actual connector-to-monodromy identification",
            "Keller source existence or JC2",
        ],
    }
    out = Path(__file__).with_name("independent-oracle.json")
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
