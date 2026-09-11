#!/usr/bin/env python3
"""Exact block-compiler replay for the next p=6,q=9 remainder packet.

Checks the displayed F1..F9 construction and the three cubic reductions.
The quotient/remainder degree argument in proof.md is a written proof, not a
consequence of this finite symbolic replay.
"""
import json
import sympy as sp

L, E = sp.symbols("L E")
checks = 0


def name(r):
    if r == 9:
        return sp.Integer(1)
    return sp.Symbol("a" + ("m"+str(-r) if r < 0 else str(r)))


def block(k, maxn=9):
    out = 0
    for r in range(-5, 10):
        if r % 6 == 0:
            continue
        for n in range(maxn+1):
            for i in range(n+1):
                j = n-i
                if 5*i+6*j-r == k:
                    out += (name(r)*sp.binomial(sp.Rational(r,6), n)
                            * sp.binomial(n, i)*L**i*E**j)
    return sp.expand(out)


F = {k: block(k) for k in range(1, 10)}
a = name

R7 = -(5*a(5)*E**2 + 8*a(4)*E*L + 3*a(3)*L**2
       + 24*a(-1)*E + 24*a(-2)*L)/216
R8 = -(2*a(4)*E**2 + 3*a(3)*E*L + a(2)*L**2
       + 12*a(-2)*E + 12*a(-3)*L)/54
R9 = -(3*a(3)*E**2 + 4*a(2)*E*L + a(1)*L**2
       + 24*a(-3)*E + 24*a(-4)*L)/72

assert sp.expand(F[6] + L*F[1]/6) == 0
checks += 1
assert sp.expand(F[7] + sp.Rational(2,9)*L*F[2]
                 + sp.Rational(1,18)*E*F[1] - R7) == 0
checks += 1
assert sp.expand(F[8] + sp.Rational(5,18)*L*F[3]
                 + sp.Rational(1,9)*E*F[2] - R8) == 0
checks += 1
assert sp.expand(F[9] + sp.Rational(1,3)*L*F[4]
                 + sp.Rational(1,6)*E*F[3] - R9) == 0
checks += 1

# Differential chain across all displayed blocks is an independent sanity
# check that the compiler has the intended indexing.
for k in range(1, 9):
    assert sp.expand(sp.diff(F[k], L)-sp.diff(F[k+1], E)) == 0
    checks += 1

print(json.dumps({
    "status": "PASS",
    "checks": checks,
    "scope": "exact symbolic block identities; remainder equations are written proofs"
}, sort_keys=True, indent=2))
