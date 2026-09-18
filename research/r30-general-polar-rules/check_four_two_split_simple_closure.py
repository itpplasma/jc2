#!/usr/bin/env python3
"""Exact scoped replay for R30 note 05. This is NOT a JC2 proof.

Checks the next split-simple Hensel contact and an exact characteristic-zero
projection certificate excluding the [4,2] allocation (1,1).
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "r30_ledger", HERE / "check_four_two_allocation_ledger.py")
if spec is None or spec.loader is None:
    raise RuntimeError("cannot load check_four_two_allocation_ledger.py")
ledger = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ledger)

A, T, X, Y = ledger.A, ledger.T, ledger.X, ledger.Y

# ---------------------------------------------------------------------------
# Extend the already checked smooth-double-root expansion by one contact.
g9all = ledger.gcoeffs(ledger.Psi, 9)
g9 = sp.factor(g9all[9].subs({ledger.C0: ledger.C0sol,
                              ledger.D0: ledger.D0sol}))
Q9 = ledger.normalize(g9)
Hlin = T*X + 2*T + 1
Ysol = sp.factor(-ledger.Q[5].subs(Y, 0) / sp.diff(ledger.Q[5], Y))
rr9 = sp.cancel(Q9.subs(Y, Ysol))
num9, den9 = sp.fraction(rr9)
assert sp.factor(den9 / Hlin**3) in (1, 2, 4, sp.Rational(1, 1),
                                     sp.Rational(2, 1), sp.Rational(4, 1))
_, prim9 = sp.Poly(sp.expand(num9), A, T, X, domain=sp.QQ).primitive()
R9 = sp.factor(prim9.as_expr())
p9 = sp.Poly(R9, A, T, X, domain=sp.QQ)
assert (p9.total_degree(), len(p9.terms())) == (14, 155)

R6, R7, R8 = ledger.R[6], ledger.R[7], ledger.R[8]
Cc = (8*A**3 + 2*A**2*T + 8*A**2 - 4*A*T - 8*A
      - T**2 - 6*T - 6)


def associated(f, g):
    pf = sp.Poly(sp.expand(f), A, T, domain=sp.QQ)
    pg = sp.Poly(sp.expand(g), A, T, domain=sp.QQ)
    return pf.monic() == pg.monic()


def split_resultant(f, g, tpow, cpow, fingerprint):
    rr = sp.factor(sp.resultant(f, g, X))
    _, factors = sp.factor_list(rr)
    got_t = got_c = 0
    leftovers = []
    for fac, ex in factors:
        if associated(fac, T):
            got_t += ex
        elif associated(fac, Cc):
            got_c += ex
        else:
            leftovers.extend([fac] * ex)
    assert (got_t, got_c) == (tpow, cpow)
    rem = sp.expand(sp.prod(leftovers))
    _, prim = sp.Poly(rem, A, T, domain=sp.QQ).primitive()
    rem = sp.factor(prim.as_expr())
    p = sp.Poly(rem, A, T, domain=sp.QQ)
    assert (p.total_degree(), p.degree(A), p.degree(T), len(p.terms())) == fingerprint
    return rem


# Rebuild note-03 residual plane equations from the checked R6,R7,R8.
G67 = split_resultant(R6, R7, 22, 4, (24, 22, 15, 213))
G68 = split_resultant(R6, R8, 31, 6, (31, 31, 20, 376))
G78 = split_resultant(R7, R8, 37, 6, (34, 32, 21, 420))
# New next-contact residual.
G69 = split_resultant(R6, R9, 30, 6, (33, 31, 21, 417))

# ---------------------------------------------------------------------------
# Exact Z[T] reconstruction of a projection resultant by evaluation at enough
# integer T-values. The degree bound is the standard bidegree resultant bound.
def projection_resultant_exact(fexpr, gexpr):
    f = sp.Poly(sp.expand(fexpr), A, T, domain=sp.ZZ)
    g = sp.Poly(sp.expand(gexpr), A, T, domain=sp.ZZ)
    bound = f.degree(A)*g.degree(T) + g.degree(A)*f.degree(T)
    values = [int(f.eval(T, tv).resultant(g.eval(T, tv)))
              for tv in range(bound + 1)]

    # Newton forward interpolation. For an integer-coefficient polynomial,
    # Delta^k f(0) is divisible by k!, so all Newton coefficients are integers.
    dif = values[:]
    newton = []
    fact = 1
    for k in range(len(values)):
        if k:
            fact *= k
        d = dif[0]
        assert d % fact == 0
        newton.append(d // fact)
        dif = [dif[i+1] - dif[i] for i in range(len(dif) - 1)]
    while len(newton) > 1 and newton[-1] == 0:
        newton.pop()

    coeff = [0] * len(newton)  # low to high
    basis = [1]                # falling factorial (T)_k
    for k, c in enumerate(newton):
        for i, bi in enumerate(basis):
            coeff[i] += c * bi
        if k + 1 < len(newton):
            nxt = [0] * (len(basis) + 1)
            for i, bi in enumerate(basis):
                nxt[i] -= k * bi
                nxt[i+1] += bi
            basis = nxt

    return sp.Poly.from_dict({(i,): c for i, c in enumerate(coeff) if c},
                             (T,), domain=sp.ZZ)


def t_valuation(poly):
    return min(m[0] for m, c in poly.terms())


U = projection_resultant_exact(G67, G68)
V = projection_resultant_exact(G67, G78)
W = projection_resultant_exact(G67, G69)
assert (U.degree(), t_valuation(U)) == (546, 32)
assert (V.degree(), t_valuation(V)) == (578, 37)
assert (W.degree(), t_valuation(W)) == (571, 40)

gUV = sp.gcd(U.set_domain(sp.QQ), V.set_domain(sp.QQ)).monic()
assert (gUV.degree(), t_valuation(gUV)) == (117, 32)
gUVW = sp.gcd(gUV, W.set_domain(sp.QQ)).monic()
assert sp.expand(gUVW.as_expr() - T**32) == 0

print("PASS R30 [4,2] split-simple closure")
print("R9 fingerprint: total degree 14, 155 terms")
print("Res_X(R6,R9): T^30 C^6 times G69 of fingerprint (33,31,21,417)")
print("exact projection degrees/valuations: U=(546,32), V=(578,37), W=(571,40)")
print("exact Q[T] gcd(U,V,W) = T^32; legal T!=0 locus is empty")
