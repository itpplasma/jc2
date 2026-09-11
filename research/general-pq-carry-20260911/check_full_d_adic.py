#!/usr/bin/env python3
"""Exact rational replay for the full D-adic block calculus.

This is a bounded self-check of identities proved termwise in the paper notes.
It does not replace those proofs or certify JC2.
"""
from fractions import Fraction
from math import factorial

checks = 0


def check(cond, label):
    global checks
    if not cond:
        raise AssertionError(label)
    checks += 1


def gbinom(a, n):
    out = Fraction(1)
    for i in range(n):
        out *= a - i
        out /= i + 1
    return out


def multinomial(nu):
    n = sum(nu)
    out = factorial(n)
    for x in nu:
        out //= factorial(x)
    return out


def weighted_tuples(limit, weights):
    cur = [0] * len(weights)
    out = []

    def rec(i, rem):
        if i == len(weights):
            out.append(tuple(cur))
            return
        w = weights[i]
        for a in range(rem // w + 1):
            cur[i] = a
            rec(i + 1, rem - a * w)
        cur[i] = 0

    rec(0, limit)
    return out


def compile_blocks(p, q, maxk):
    weights = [p - h for h in range(p - 1)]
    indices = [r for r in range(1 - p, q + 1) if r % p]
    out = {k: {} for k in range(1, maxk + 1)}
    for nu in weighted_tuples(maxk + q, weights):
        defect = sum(w * a for w, a in zip(weights, nu))
        n = sum(nu)
        for r in indices:
            k = defect - r
            if 1 <= k <= maxk:
                c = gbinom(Fraction(r, p), n) * multinomial(nu)
                if c:
                    out[k][(r, nu)] = c
    return out


def derivative(block, h):
    out = {}
    for (r, nu), c in block.items():
        if nu[h]:
            nv = list(nu)
            mult = nv[h]
            nv[h] -= 1
            key = (r, tuple(nv))
            out[key] = out.get(key, Fraction(0)) + mult * c
    return {key: c for key, c in out.items() if c}


def add_term(out, key, c):
    out[key] = out.get(key, Fraction(0)) + c
    if out[key] == 0:
        del out[key]


# Multi-digit differential chain and full boundary syzygy.
for p in range(3, 9):
    for q in range(p + 1, min(2 * p, p + 6)):
        if q % p == 0:
            continue
        B = compile_blocks(p, q, p + 12)
        for k in range(1, 11):
            for h in range(p - 1):
                check(
                    derivative(B[k], h) == derivative(B[k + h], 0),
                    f"differential p={p} q={q} k={k} h={h}",
                )

        combined = dict(B[p])
        for h in range(1, p - 1):
            for (r, nu), c in B[h].items():
                nv = list(nu)
                nv[h] += 1
                add_term(combined, (r, tuple(nv)), Fraction(h, p) * c)
        check(not combined, f"boundary syzygy p={p} q={q}")


# Correct degree/carry cutoffs for the genuine (alpha,beta,p,q)=(4,5,8,12)
# tuple.  A raw F_k can affect root block j only if its numerator degree can
# reach 5(k-j).
expected = [9, 10, 12, 14, 16, 18, 19, 20]
for j, want in enumerate(expected, start=1):
    admissible = [
        k for k in range(1, 80)
        if 4 * ((k + 12) // 2) >= 5 * (k - j)
    ]
    check(max(admissible) == want, f"812 cutoff root block {j}")
    check(
        all(4 * ((k + 12) // 2) < 5 * (k - j)
            for k in range(want + 1, 80)),
        f"812 strict tail after cutoff {j}",
    )

print({
    "status": "PASS",
    "checks": checks,
    "scope": "bounded exact replay of full D-adic differential identities, boundary syzygy, and corrected 8,12 root-block cutoffs",
})
