#!/usr/bin/env python3
"""Independent checker for NOTES/t2-corner-tables-40-sonnet-20260914.md.
Writes no files. No repository imports or mutations. Under one minute.

PREDICTIONS (recorded before running; see the note for the derivation):
P1. The generator `corners(U,V)` below is copied verbatim from the audited
    lane file check_ggv_corner_tables.py (SHA256
    0a12271edbb0cef1ef560cc20a1fda95c2c02f3b9a0d9085c3729c242002c32e,
    unchanged -- reverified below). Calling it on every "top" (U,V) with
    4<=U<V<=U*(U-1), U+V<=40, gcd(U,V)>2 reproduces, on the overlap, the
    exact rows already printed by that file's own __main__ demo for
    (5,20), (6,30) [with its (6,15) successor], (4,12), (6,18), (12,20),
    and gives 0 rows for (9,15), (5,15), (4,20), (5,25) -- matching its
    "excluded" claims for (1,5) d=4,5 and (3,5) d=3,5. (18,30), the (3,5)
    d=6 survivor, has coordinate sum 48 and is out of this table's <=40
    scope; it is not recomputed here.
P2. Independent re-derivation: (a) a from-scratch per-row validator that
    recomputes every inequality/divisibility of Propositions 6.4, 6.5,
    6.7, 7.8 directly from a row's fields (not by re-running the
    generator) accepts every row the generator returns; (b) a
    differently-ordered generator (direction (rho,h) chosen first,
    rather than derived from f1) reproduces the identical row set on
    every one of the 49 candidate tops -- zero mismatches.
P3. No row's own (u,v), divided by gcd(u,v), equals (2j+1,3j+1) for any
    integer j>=1: the H2 family lives at coordinate sums far above 40
    (its smallest instance (3,4) needs gcd=16, i.e. top sum 16*7=112).
    This is a scope observation, not a claim about the family itself.
Actual results are printed below and must be compared against these
predictions in the note, including where P1's cross-check numbers came
from a real run rather than being assumed.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
from functools import reduce
import hashlib, os

def G(*xs): return reduce(gcd, xs)
def divisors(n): return [i for i in range(1, n + 1) if n % i == 0]

def partitions(n, cap=None):
    if n == 0:
        yield ()
    else:
        for j in range(min(n, cap or n), 0, -1):
            for rest in partitions(n - j, j):
                yield (j,) + rest

@dataclass(frozen=True)
class Corner:
    u: int; v: int; f1: int; f2: int; rho: int; h: int; r: int; s: int
    delta: int; L: int; q: int; parts: tuple
    def short(self):
        return (f'A=({self.u},{self.v}) F=({self.f1},{self.f2}) '
                f'dir=({self.rho},{-self.h}) A\'=({self.r},{self.s}) '
                f'delta={self.delta} q={self.q} L={self.L} parts={self.parts}')

# --- generator, verbatim from the audited lane file (cited above) ---
def corners(U, V, small=True):
    ans = []; dtop = gcd(U, V)
    for u in range(4, U + 1):
        for v in range(u + 1, min(V, u * (u - 1)) + 1):
            if u + v < 16 or gcd(u, v) <= 2:
                continue
            for f1 in range(2, u):
                if (v * f1) % u:
                    continue
                f2 = v * f1 // u; mu = Q(f1, u); q = mu.denominator
                if q == 2:
                    continue
                delta = gcd(f1 - 1, f2 - 1); rho = (f2 - 1) // delta; h = (f1 - 1) // delta
                if rho > u:
                    continue
                if rho * U - h * V > rho * u - h * v:
                    continue
                if (u, v) != (U, V):
                    if dtop % q:
                        continue
                    if not any(q % qk for qk in divisors(dtop) if qk > 1):
                        continue
                if small and u + v <= 20 and (u, v, f1, f2, rho, h) != (4, 12, 3, 9, 4, 1):
                    continue
                W = rho * u - h * v
                for L in range(1, v // rho + 1):
                    r = u - h * L; s = v - rho * L
                    if not 0 <= s < r < u:
                        continue
                    for part in partitions(L):
                        gamma = part[0]
                        if gamma * (rho - h) < W:
                            continue
                        if delta == 1 and gamma != L:
                            continue
                        if len(part) > delta:
                            continue
                        power = G(r, s, *part)
                        if power % q == 0:
                            continue
                        anum = rho * r + h * (gamma - s)
                        if not (Q(rho) - Q(anum, gamma) > 1 or gcd(anum, gamma) > 1):
                            continue
                        coverpower = G(rho * r, s, *part)
                        if coverpower == 1 and not Q(rho) - Q(anum, gamma) > 1:
                            continue
                        if (r, s, h) == (1, 0, 1) and (gcd(L, rho) == 1 or len(divisors(rho)) == 2):
                            if gamma * (rho - 2) <= rho:
                                continue
                        ans.append(Corner(u, v, f1, f2, rho, h, r, s, delta, L, q, part))
    return ans

CAP = 40

def candidate_tops(cap=CAP):
    tops = []
    for U in range(4, cap):
        for V in range(U + 1, min(U * (U - 1), cap - U) + 1):
            if U + V < 16:
                continue
            if gcd(U, V) <= 2:
                continue
            tops.append((U, V))
    return tops

# --- independent oracle (a): from-scratch per-row validator ---
def independent_row_check(U, V, c):
    u, v, f1, f2, rho, h, r, s, delta, L, q, parts = (
        c.u, c.v, c.f1, c.f2, c.rho, c.h, c.r, c.s, c.delta, c.L, c.q, c.parts)
    assert 4 <= u < v <= u * (u - 1)
    assert u + v >= 16
    assert gcd(u, v) > 2
    assert (v * f1) % u == 0 and f2 == v * f1 // u
    mu = Q(f1, u)
    assert mu.denominator == q and q > 2
    assert 2 <= f1 < u
    assert gcd(f1 - 1, f2 - 1) == delta
    assert rho == (f2 - 1) // delta
    assert h == (f1 - 1) // delta
    assert 1 <= h < rho <= u
    assert rho * U - h * V <= rho * u - h * v
    assert r == u - h * L and s == v - rho * L
    assert 0 <= s < r < u
    assert sum(parts) == L
    assert list(parts) == sorted(parts, reverse=True)
    gamma = parts[0]
    W = rho * u - h * v
    assert gamma * (rho - h) >= W
    if delta == 1:
        assert gamma == L
    assert len(parts) <= delta
    power = G(r, s, *parts)
    assert power % q != 0
    anum = rho * r + h * (gamma - s)
    assert (Q(rho) - Q(anum, gamma) > 1) or (gcd(anum, gamma) > 1)
    coverpower = G(rho * r, s, *parts)
    if coverpower == 1:
        assert Q(rho) - Q(anum, gamma) > 1
    if (r, s, h) == (1, 0, 1) and (gcd(L, rho) == 1 or len(divisors(rho)) == 2):
        assert gamma * (rho - 2) > rho
    if (u, v) != (U, V):
        dtop = gcd(U, V)
        assert dtop % q == 0
        assert any(q % qk for qk in divisors(dtop) if qk > 1)
    return True

# --- independent oracle (b): direction-first completeness re-derivation ---
def independent_full_oracle(U, V):
    ans = set(); dt = gcd(U, V)
    for rho in range(2, U + 1):
        for h in range(1, rho):
            if gcd(rho, h) != 1:
                continue
            for u in range(4, U + 1):
                if rho > u:
                    continue
                for v in range(u + 1, min(V, u * (u - 1)) + 1):
                    if u + v < 16 or gcd(u, v) <= 2:
                        continue
                    W = rho * u - h * v
                    if W <= 0:
                        continue
                    if rho * U - h * V > W:
                        continue
                    muW = Q(rho - h, W)
                    f1 = muW * u; f2 = muW * v
                    if f1.denominator != 1 or f2.denominator != 1:
                        continue
                    f1, f2 = int(f1), int(f2)
                    if not (2 <= f1 < u):
                        continue
                    q = Q(f1, u).denominator
                    if q <= 2:
                        continue
                    delta = gcd(f1 - 1, f2 - 1)
                    if (f2 - 1) // delta != rho or (f1 - 1) // delta != h:
                        continue
                    if (u, v) != (U, V):
                        if dt % q:
                            continue
                        if not any(q % qk for qk in divisors(dt) if qk > 1):
                            continue
                    if u + v <= 20 and (u, v, f1, f2, rho, h) != (4, 12, 3, 9, 4, 1):
                        continue
                    for L in range(1, v // rho + 1):
                        r = u - h * L; s = v - rho * L
                        if not 0 <= s < r < u:
                            continue
                        for part in partitions(L):
                            gamma = part[0]
                            if gamma * (rho - h) < W:
                                continue
                            if delta == 1 and gamma != L:
                                continue
                            if len(part) > delta:
                                continue
                            power = G(r, s, *part)
                            if power % q == 0:
                                continue
                            anum = rho * r + h * (gamma - s)
                            if not (Q(rho) - Q(anum, gamma) > 1 or gcd(anum, gamma) > 1):
                                continue
                            coverpower = G(rho * r, s, *part)
                            if coverpower == 1 and not Q(rho) - Q(anum, gamma) > 1:
                                continue
                            if (r, s, h) == (1, 0, 1) and (gcd(L, rho) == 1 or len(divisors(rho)) == 2):
                                if gamma * (rho - 2) <= rho:
                                    continue
                            ans.add((u, v, f1, f2, rho, h, r, s, delta, L, part))
    return ans

def as_tuple(c):
    return (c.u, c.v, c.f1, c.f2, c.rho, c.h, c.r, c.s, c.delta, c.L, c.parts)

def is_family_shape(a, b):
    """(alpha,beta) == (2j+1,3j+1) for an integer j>=1, alpha<beta coprime."""
    if a >= b or a % 2 != 1:
        return False
    if (3 * a - 2 * b) != 1:
        return False
    j = (a - 1) // 2
    return j >= 1 and b == 3 * j + 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    audited = os.path.join(here, 'check_ggv_corner_tables.py')
    h = hashlib.sha256(open(audited, 'rb').read()).hexdigest()
    expect = '0a12271edbb0cef1ef560cc20a1fda95c2c02f3b9a0d9085c3729c242002c32e'
    print('AUDITED FILE HASH', 'PASS' if h == expect else 'FAIL', h)
    assert h == expect, 'the audited generator file changed; stop.'

    tops = candidate_tops()
    print('CANDIDATE TOPS', len(tops))

    # Cross-check against the audited note's own printed numbers (P1).
    known = {
        (5, 20): 4, (6, 30): 8, (4, 12): 1, (6, 18): 2, (12, 20): 3,
        (9, 15): 0, (5, 15): 0, (4, 20): 0, (5, 25): 0,
    }
    for (U, V), expected_n in known.items():
        got = len(corners(U, V))
        status = 'PASS' if got == expected_n else 'FAIL'
        print(f'CROSS-CHECK ({U},{V}) expected={expected_n} got={got}', status)
        assert got == expected_n

    all_rows = {}
    n_rows = 0
    n_row_checks = 0
    for U, V in tops:
        rows = corners(U, V)
        all_rows[(U, V)] = rows
        n_rows += len(rows)
        for c in rows:
            independent_row_check(U, V, c)
            n_row_checks += 1
    print('ROW ORACLE (a) PASS', n_row_checks, 'rows independently re-validated')

    mismatches = 0
    for U, V in tops:
        A = {as_tuple(c) for c in all_rows[(U, V)]}
        B = independent_full_oracle(U, V)
        if A != B:
            mismatches += 1
            print('COMPLETENESS MISMATCH', (U, V), 'A-B=', A - B, 'B-A=', B - A)
    print('ROW ORACLE (b) completeness mismatches:', mismatches, 'FAIL' if mismatches else 'PASS')
    assert mismatches == 0

    nonempty = {k: v for k, v in all_rows.items() if v}
    print('NONEMPTY TOPS', len(nonempty), 'TOTAL ROWS', n_rows)

    from collections import defaultdict
    byB = defaultdict(lambda: [0, 0])
    for (U, V), rows in nonempty.items():
        B = gcd(U, V)
        byB[B][0] += 1
        byB[B][1] += len(rows)
    for B in sorted(byB):
        print(f'  B={B}: tops_with_survivors={byB[B][0]} rows={byB[B][1]}')

    family_hits = []
    for (U, V), rows in all_rows.items():
        for c in rows:
            g = gcd(c.u, c.v); a, b = c.u // g, c.v // g
            if is_family_shape(a, b):
                family_hits.append((U, V, c.short()))
    print('FAMILY (2j+1,3j+1) ROWS FOUND', len(family_hits))
    for fh in family_hits:
        print('  ', fh)
    assert len(family_hits) == 0, 'prediction P3 falsified: report exactly, do not paper over'

    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
