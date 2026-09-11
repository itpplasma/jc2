#!/usr/bin/env python3
"""Exact replay for beta=5,s=12,r=10, zero-root normalized Cantor e=0.

Self-check only; passing is not independent review.
"""
import itertools
import sympy as sp


t = sp.symbols("t")
b, c, u, p15 = sp.symbols("b c u p15", nonzero=True)
X, Y, Z = sp.symbols("X Y Z")
k = sp.symbols("k0:8")

# Constant normalizations a=1 and c5=1 from the paper note.
V0 = t**3 + b*t + c
lam = -2*b
f = t**6 + t
U = sp.factor((f - V0**2)/lam)
assert sp.Poly(U, t) == sp.Poly(
    t**4 + c/b*t**3 + b/sp.Integer(2)*t**2
    + (2*b*c-1)/(2*b)*t + c**2/(2*b), t
)

K = u*t**8 + sum(k[i]*t**i for i in range(8))
H = sp.expand((K**2*U + 2*K*t**2*V0 - lam*t**4)/u**2)
Hp = sp.Poly(H, t)

# Monically solve rows 19,...,12, with p15 as the degree-15 target.
sol = {}
for deg, var in zip(
    [19,18,17,16,15,14,13,12],
    [k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]],
):
    target = p15 if deg == 15 else 0
    expr = sp.factor(Hp.coeff_monomial(t**deg).subs(sol) - target)
    coeff = sp.factor(sp.diff(expr, var))
    rest = sp.factor(expr.subs(var, 0))
    assert coeff != 0
    sol[var] = sp.factor(-rest/coeff)

H = sp.expand(H.subs(sol))
Hp = sp.Poly(H, t)
for deg in [19,18,17,16,14,13,12]:
    assert sp.factor(Hp.coeff_monomial(t**deg)) == 0
assert sp.factor(Hp.coeff_monomial(t**15)-p15) == 0

# The four forbidden high rows.  Degree 10 is allowed and deliberately omitted.
raw = [
    sp.factor(sp.together(Hp.coeff_monomial(t**deg)).as_numer_denom()[0])
    for deg in [11,9,8,7]
]

# Source-invariant coordinates X=c/b^4, Y=u/b^4, Z=b^5.
def reduce_b5(expr):
    expr = sp.expand(expr.subs({c:X*b**4, u:Y*b**4}))
    P = sp.Poly(expr, b)
    residues = {e[0] % 5 for e, _ in P.terms()}
    assert len(residues) == 1
    residue = residues.pop()
    out = 0
    for (e,), coeff in P.terms():
        out += coeff * Z**((e-residue)//5)
    return sp.expand(out)

rows = []
for expr in raw:
    e = reduce_b5(expr)
    P = sp.Poly(e, Y, p15)
    D = P.coeff_monomial(1)
    A = P.coeff_monomial(Y)
    C = P.coeff_monomial(Y*p15)
    assert sp.expand(e-(D+A*Y+C*Y*p15)) == 0
    rows.append((D,A,C))

# Two augmented 3x3 consistency minors.  Strip only rational content and powers
# of Z; Z=b^5 is nonzero on the e=0 class because lambda=-2b !=0.
def primitive_minor(indices):
    M = sp.Matrix([[rows[i][1], rows[i][2], -rows[i][0]] for i in indices])
    det = sp.expand(M.det())
    Pz = sp.Poly(det, Z)
    zmin = min(e[0] for e, _ in Pz.terms())
    det = sp.expand(det / Z**zmin)
    poly = sp.Poly(det, X, Z, domain=sp.QQ)
    _, prim = poly.primitive()
    return prim

F0 = primitive_minor((0,1,2))
F1 = primitive_minor((0,1,3))

assert F0.degree(X) == 20 and F0.degree(Z) == 13
assert F1.degree(X) == 21 and F1.degree(Z) == 14
G = sp.gcd(F0, F1)
assert G.total_degree() == 0

print("beta5 s12 r10 normalized e0 exact certificate: PASS")
print("minor degrees: (20,13), (21,14)")
print("gcd_Q[X,Z] = 1")
