#!/usr/bin/env python3
"""S07 mutation controls on the feasibility enumeration.

Removes one input at a time and reports how max/min feasible mu moves.
A constraint that never moves the answer is not binding.
"""
import importlib.util, sys
from math import ceil

spec = importlib.util.spec_from_file_location(
    "enum", "/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/"
            "scratchpad/unblock/P-S07-degree-arithmetic-enum.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)


def feasible(K, r, s, mu, use_jelonek=True, gmin=2, use_E2=True):
    dP, dQ = K * r, K * s
    gPmax = (dP - 1) * (dP - 2) // 2
    gQmax = (dQ - 1) * (dQ - 2) // 2

    def side(rr, W, gmax, dd):
        t = rr * W - mu + 2               # = 2g + n
        lo = max(2, t - 2 * gmax)
        hi = min(dd, t - 2 * gmin)
        if hi < lo:
            return None
        n = lo if lo % 2 == t % 2 else lo + 1
        return ((t - n) // 2, n) if n <= hi else None

    for Mp in range(1, K):
        if use_jelonek and mu > K * r * s * (K - Mp):
            continue
        if not use_jelonek and mu > K * K * r * s:
            continue
        Wlo = max(Mp, ceil((mu + 2 * gmin) / r), ceil((mu + 2 * gmin) / s))
        Whi = Mp * (mu - 1) if use_E2 else 10 ** 9
        Whi = min(Whi, (mu + 2 * gPmax + dP - 2) // r,
                  (mu + 2 * gQmax + dQ - 2) // s)
        if Whi < Wlo:
            continue
        for W in range(Wlo, min(Whi, Wlo + 8) + 1):
            a, b = side(r, W, gPmax, dP), side(s, W, gQmax, dQ)
            if a and b:
                return dict(Mp=Mp, W=W, gP=a[0], nP=a[1], gQ=b[0], nQ=b[1])
    return None


def scan(K, r, s, **kw):
    hi = K * K * r * s
    mx = None
    for mu in range(hi, 1, -1):
        if feasible(K, r, s, mu, **kw):
            mx = mu
            break
    mn = None
    for mu in range(2, hi + 1):
        if feasible(K, r, s, mu, **kw):
            mn = mu
            break
    return mn, mx


cases = [(36, 2, 3), (16, 3, 8), (25, 2, 5), (20, 5, 7)]
variants = [
    ("BASELINE (all inputs)",        dict()),
    ("MUT-1 drop Jelonek+Chau (J)",  dict(use_jelonek=False)),
    ("MUT-2 drop Friedland g>=2",    dict(gmin=0)),
    ("MUT-3 drop (E2) Sm<=mu-1",     dict(use_E2=False)),
]
print("%-30s %-12s %-10s %-10s" % ("variant", "(K,r,s)", "min mu", "max mu"))
for (K, r, s) in cases:
    for name, kw in variants:
        mn, mx = scan(K, r, s, **kw)
        print("%-30s %-12s %-10s %-10s" % (name, str((K, r, s)), mn, mx))
    print("   Bezout K^2 r s = %d,  Jelonek-Chau K r s (K-1) = %d,  ratio = (K-1)/K"
          % (K * K * r * s, K * r * s * (K - 1)))
