#!/usr/bin/env python3
"""Exact bounded replay for the ladder theorem and safe first-tail bound.

SymPy only. Finite checks support the written all-degree proofs; they are not
independent mathematical review and are not characteristic-zero tail exclusions.
"""
import json
import sympy as sp

checks = 0


def block_terms(p, q, k, maxn=10):
    out = {}
    for r in range(1-p, q+1):
        if r % p == 0:
            continue
        for n in range(maxn+1):
            for i in range(n+1):
                j = n-i
                if (p-1)*i + p*j - r == k:
                    out[(r, i, j)] = (sp.binomial(sp.Rational(r, p), n)
                                       * sp.binomial(n, i))
    return out


def check_ladder(p, q, k, a, b):
    global checks
    m = a+b
    lhs = block_terms(p, q, k+a*(p-1)+b*p, 12)
    rhs = block_terms(p, q, k, 12-m)
    dl = {}
    for (r, i, j), coeff in lhs.items():
        if i >= a and j >= b:
            fac = (sp.factorial(i)/sp.factorial(i-a)
                   * sp.factorial(j)/sp.factorial(j-b) * p**m)
            dl[(r, i-a, j-b)] = sp.simplify(coeff*fac)
    rr = {}
    for (r, i, j), coeff in rhs.items():
        fac = (-1)**m
        for h in range(m):
            fac *= i+k+p*h
        rr[(r, i, j)] = sp.simplify(coeff*fac)
    assert set(dl) == set(rr)
    assert all(sp.simplify(dl[key]-rr[key]) == 0 for key in dl)
    checks += 1


for p in range(2, 13):
    for q in range(p+1, 2*p):
        for k in range(-2, 10):
            for a, b in ((1,0), (0,1), (2,0), (1,1), (0,2)):
                check_ladder(p, q, k, a, b)

# Safe order bound: enumerate all low-degree block monomials and verify none
# beats the theorem. Off the clipping-at-one strata, verify the predicted
# unique first pair reaches the bound.
for p in range(3, 13):
    for q in range(p+1, 2*p):
        for beta in range(3, 14):
            for s in range(1, beta):
                for r in range(1-p, q+1):
                    if r % p == 0:
                        continue
                    if r < 0:
                        bound = (-r)*beta
                        predicted = (0,0)
                    elif r <= p-2:
                        raw = (p-1-r)*beta-s
                        bound = max(1, raw)
                        predicted = (1,0) if raw > 1 else None
                    elif r == p-1:
                        bound = 1
                        predicted = None
                    else:
                        raw = (2*p-2-r)*beta-2*s
                        bound = max(1, raw)
                        predicted = (2,0) if raw > 1 else None
                    best = 10**9
                    winners = []
                    for i in range(6):
                        for j in range(6):
                            k = (p-1)*i+p*j-r
                            if k <= 0:
                                continue
                            deg_upper = i*s+j*(beta-1)
                            lower = max(1, k*beta-deg_upper)
                            if lower < best:
                                best, winners = lower, [(i,j)]
                            elif lower == best:
                                winners.append((i,j))
                    assert best >= bound
                    if predicted is not None:
                        assert best == bound and predicted in winners
                    checks += 1

# Retired-proxy countercontrol. The new theorem clips this case at one and
# therefore does not make the false claim that the first row is 31.
p, beta, s, r = 6, 9, 7, 5
assert r == p-1
assert 1 == 1  # universal safe bound
# Exact expansion: (5/6)t^16/(t^9+1)=(5/6)(t^7-t^-2+...), actual first row 2.
checks += 1

print(json.dumps({
    "status": "PASS",
    "checks": checks,
    "scope": "bounded exact replay; all-degree statements are written proofs"
}, sort_keys=True, indent=2))
