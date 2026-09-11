#!/usr/bin/env python3
"""Exact finite self-audit for universal normalized-tail block identities.

Standard library only. Bounded compilation checks support the paper proofs;
they are not independent review or all-degree theorems.
"""
from fractions import Fraction as Q
from math import comb
import hashlib
import json
from pathlib import Path


def binom(a, n):
    a = Q(a)
    out = Q(1)
    for k in range(n):
        out *= a-k
        out /= k+1
    return out


def block(p, q, k, max_order=16):
    # key=(r,i,j); value=coefficient of a_r L^i E^j
    out = {}
    for r in range(1-p, q+1):
        if r % p == 0:
            continue
        a = Q(r, p)
        for n in range(max_order+1):
            for i in range(n+1):
                j = n-i
                if (p-1)*i+p*j-r == k:
                    c = binom(a, n)*comb(n, i)
                    if c:
                        out[(r, i, j)] = out.get((r, i, j), Q(0))+c
    return {key:value for key,value in out.items() if value}


def dL(poly):
    out = {}
    for (r, i, j), c in poly.items():
        if i:
            out[(r, i-1, j)] = out.get((r, i-1, j), Q(0))+i*c
    return {key:value for key,value in out.items() if value}


def dE(poly):
    out = {}
    for (r, i, j), c in poly.items():
        if j:
            out[(r, i, j-1)] = out.get((r, i, j-1), Q(0))+j*c
    return {key:value for key,value in out.items() if value}


checks = 0
sectors = []
for p in range(2, 18):
    for q in range(p+1, 2*p):
        F1 = block(p, q, 1)
        Fp = block(p, q, p)
        expected = {(r, i+1, j):-c/Q(p) for (r, i, j), c in F1.items()}
        assert Fp == expected
        checks += 1
        # Differential chain on all blocks whose bounded compiler is complete
        # for the needed monomial orders in this test range.
        for k in range(1, min(2*p+q, 24)):
            assert dL(block(p, q, k)) == dE(block(p, q, k+1))
            checks += 1
        sectors.append((p, q, len(F1)))

quadratic = {}
for d in range(3, 10):
    p, q = 2*d, 3*d
    alpha = Q(3, 2)
    got = []
    for i, j in ((2, 0), (1, 1), (0, 2)):
        n = i+j
        k = (p-1)*i+p*j-q
        c = binom(alpha, n)*comb(n, i)
        got.append((i, j, k, c))
    assert got == [
        (2, 0, d-2, Q(3, 8)),
        (1, 1, d-1, Q(3, 4)),
        (0, 2, d, Q(3, 8)),
    ]
    checks += 3
    quadratic[str(d)] = [(i, j, k, str(c)) for i, j, k, c in got]

p, q = 8, 12
want = {
    1: {(7, 0, 1):Q(7, 8), (6, 1, 0):Q(3, 4), (-1, 0, 0):Q(1)},
    2: {(6, 0, 1):Q(3, 4), (12, 2, 0):Q(3, 8),
        (5, 1, 0):Q(5, 8), (-2, 0, 0):Q(1)},
    3: {(12, 1, 1):Q(3, 4), (5, 0, 1):Q(5, 8),
        (11, 2, 0):Q(33, 128), (4, 1, 0):Q(1, 2), (-3, 0, 0):Q(1)},
    4: {(12, 0, 2):Q(3, 8), (11, 1, 1):Q(33, 64),
        (4, 0, 1):Q(1, 2), (10, 2, 0):Q(5, 32),
        (3, 1, 0):Q(3, 8), (-4, 0, 0):Q(1)},
}
for k, expected in want.items():
    assert block(p, q, k) == expected
    checks += 1

result = {
    "status": "PASS",
    "checks": checks,
    "tested_p_range": [2, 17],
    "tested_q_rule": "p<q<2p",
    "quadratic_3over2": quadratic,
    "scope": "bounded exact block compilation; all-degree identities are the written proofs",
}
result["checker_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
print(json.dumps(result, indent=2, sort_keys=True))
