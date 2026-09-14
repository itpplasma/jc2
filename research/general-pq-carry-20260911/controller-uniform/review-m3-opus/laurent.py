"""Fast truncated Laurent arithmetic at x=infinity, coefficients in a sympy
polynomial/rational ring. A series is a dict {int exponent: coefficient}."""
import sympy as sp

def smul(A, B, lo):
    """product, keeping exponents >= lo"""
    out = {}
    for i, a in A.items():
        if a == 0: continue
        for j, b in B.items():
            if b == 0: continue
            k = i + j
            if k < lo: continue
            out[k] = out.get(k, 0) + a*b
    return {k: sp.expand(c) for k, c in out.items() if sp.expand(c) != 0}

def sadd(A, B):
    out = dict(A)
    for j, b in B.items():
        out[j] = sp.expand(out.get(j, 0) + b)
    return {k: c for k, c in out.items() if c != 0}

def sscale(A, c):
    return {k: sp.expand(c*a) for k, a in A.items() if sp.expand(c*a) != 0}

def spow_int(A, n, lo):
    out = {0: sp.S.One}
    for _ in range(n):
        out = smul(out, A, lo)
    return out

def frac_power(Fser, top, q, lo):
    """(Fser)^q where Fser = x^top*(1+u), u = O(x^-1), q rational, top*q an
    integer. Returns the truncated Laurent series with exponents >= lo."""
    u = {k - top: c for k, c in Fser.items() if k != top}
    assert Fser.get(top, 0) == 1, "leading coefficient must be 1"
    shift = sp.Rational(top)*sp.Rational(q)
    assert shift == int(shift), ("top*q must be an integer", top, q)
    shift = int(shift)
    if u:
        mx = max(u)
        assert mx < 0
        kmax = max(1, int((shift - lo)//(-mx)) + 3)
    else:
        kmax = 1
    acc = {0: sp.S.One}
    upow = {0: sp.S.One}
    for k in range(1, kmax + 1):
        upow = smul(upow, u, lo - shift)
        if not upow: break
        acc = sadd(acc, sscale(upow, sp.binomial(sp.nsimplify(q), k)))
    return {k + shift: c for k, c in acc.items() if k + shift >= lo}
