#!/usr/bin/env python3
"""Exact diagnostics for the R6 prime-companion / small-gcd proof.

The all-index assertion is proved symbolically in proof.md. This program
reconstructs its numerical consequences from rational orbifold Euler
characteristics and literal torus translations, not from the claimed
strict-ratio or small-gcd conclusions. No computation certifies source
admission or turns an abstract cover into a Keller source.
"""
from __future__ import annotations

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json


def prime(n: int) -> bool:
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def orbifold_characteristics(p: int) -> set[F]:
    return {F(1) - F(a2, 2) - ap * (F(1) - F(1, p))
            for a2, ap in product((0, 1), repeat=2)}


def valid_companion(p: int, q: int, r: int) -> bool:
    # A degree-(q+r) cover of D^2(2,p), followed by r regular fills.
    chi_base = F(1) - F(1, 2) - (F(1) - F(1, p))
    return (q + r) * chi_base + r in orbifold_characteristics(p)


def reduced_point(x: int, y: int, ell: int, beta: int, n: int) -> tuple[int, int]:
    # Z^2 / <(ell,beta),(0,n)> in basis (d,h_C).
    quotient, rem = divmod(x, ell)
    return rem, (y - quotient * beta) % n


def translation_order(dx: int, dy: int, ell: int, beta: int, n: int) -> int:
    """Literal finite-torus translation; no closed gcd formula is used."""
    x = y = 0
    for steps in range(1, ell * n + 1):
        x, y = reduced_point(x + dx, y + dy, ell, beta, n)
        if (x, y) == (0, 0):
            return steps
    raise AssertionError('translation did not close in its finite quotient')


def companion_records(j: int, n_cable: int, degree: int) -> list[tuple[int, int, int, int]]:
    """Necessary (L,D,n,r) records, with exact slope and ordinary-cover test."""
    result: set[tuple[int, int, int, int]] = set()
    for ell in range(1, degree // n_cable + 1):
        L = n_cable * ell
        for beta in range(n_cable):
            n = translation_order(j, -(j - 1) // 2, ell, beta, n_cable)
            assert L % n == 0
            q = L // n
            for r in range((degree - L) // n + 1):
                D = L + n * r
                if not valid_companion(5, q, r):
                    continue
                if r == 0 and gcd(D, 10) != 1:
                    continue
                result.add((L, D, n, r))
    return sorted(result)


def star_solutions(j: int, e: int) -> dict:
    B = 13 - j
    assert B != 0, 'B=0 is a fibre filling and is not handled by this checker'
    G = gcd(e, abs(B))
    N, A = e // G, B // G
    records = companion_records(j, N, 2 * e)
    cap_cases = []
    for k in range(G + 1):
        for v in (0, 1):
            if abs(A) > 1 and A % 2 == 0 and v != 0:
                continue
            if (G - k - v) < 0 or (G - k - v) % 2:
                continue
            t = 1 + (G - k - v) // 2
            L_total, D_total = N * (G + k), 2 * e
            # Each edge contributes positive integers; dynamic programming
            # enumerates exactly t companion records, allowing repeated types.
            states = {(0, 0)}
            for _ in range(t):
                states = {(L0 + L, D0 + D)
                          for L0, D0 in states for L, D, _, _ in records
                          if L0 + L <= L_total and D0 + D <= D_total}
            survives = (L_total, D_total) in states
            cap_cases.append({'k': k, 'v': v, 't': t,
                              'L_total': L_total, 'D_total': D_total,
                              'survives': survives})
    return {'j': j, 'e': e, 'B': B, 'G': G, 'N': N, 'A': A,
            'records': records, 'cap_cases': cap_cases,
            'survivors': sum(c['survives'] for c in cap_cases)}


def main() -> None:
    # Generic arithmetic test: reconstruct from Euler characteristics.
    tested, valid = 0, 0
    primes = [p for p in range(5, 102) if prime(p)]
    for p in primes:
        for q in range(1, 101):
            for r in range(0, 151):
                tested += 1
                if valid_companion(p, q, r):
                    valid += 1
                    assert r < q, (p, q, r)
                    assert q != 3 * r, (p, q, r)

    # Positive arithmetic records. These are not global Keller covers.
    assert valid_companion(5, 3, 2)
    assert valid_companion(5, 4, 2)
    assert valid_companion(7, 1, 0)
    # A deliberately out-of-scope trefoil control: the k=1 G=2 ratio
    # is compatible with Euler when p=3. Thus p>=5 cannot be dropped.
    assert valid_companion(3, 3, 1)
    # A deliberately omitted-integrality control at p=5.
    assert (F(9, 2) + F(3, 2)) * F(-3, 10) + F(3, 2) == F(-3, 10)

    # Ten exact remaining (j,e) checkpoints: both signs of B and A=+-1.
    cases = [star_solutions(j, e) for j in (9, 11, 15, 17, 19) for e in (5, 6)]
    assert all(c['survivors'] == 0 for c in cases), cases

    # Literal j=19, N=1 torus translation at every possible edge degree.
    orders19 = []
    for L in range(1, 13):
        n = translation_order(19, -9, L, 0, 1)
        assert n == L and L // n == 1
        orders19.append([L, n])

    # Sign and framing check in the actual (m0,ell0) lattice.
    slopes = []
    for j in (9, 11, 15, 17, 19):
        a = 20 - j
        d = ((a + 1) // 2, 1)
        hC = (a, 2)
        assert 2 * d[0] - a * d[1] == 1
        h0 = (j * d[0] - ((j - 1) // 2) * hC[0],
              j * d[1] - ((j - 1) // 2) * hC[1])
        assert h0 == (10, 1)
        slopes.append({'j': j, 'a': a, 'B': a - 7, 'h0': h0})

    result = {'status': 'PASS: exact diagnostics, not independent mathematical review',
              'coefficient_field': 'Q; integer torus lattices',
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'generic_primes': primes, 'orbifold_checks': tested,
              'valid_integral_companion_records': valid,
              'ten_residual_cases': cases, 'j19_translation_orders': orders19,
              'signed_splice_slopes': slopes,
              'controls': {'positive_p5_q3_r2': True, 'positive_p5_q4_r2': True,
                           'excluded_scope_p3_q3_r1_survives': True,
                           'nonintegral_p5_q4.5_r1.5_survives': True},
              'not_claimed': ['source or cap admission by computation',
                              'independent review', 'unrestricted JC2']}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
