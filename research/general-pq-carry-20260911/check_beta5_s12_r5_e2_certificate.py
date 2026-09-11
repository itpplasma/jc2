#!/usr/bin/env python3
"""Exact replay for the beta=5,s=12,r=5,Cantor-e=2 exclusion.

Self-check only; passing this script is not independent mathematical review.
"""
from math import gcd
from functools import reduce
import sympy as sp


t = sp.symbols("t")
u, v3, v2, c, p = sp.symbols("u v3 v2 c p")
k = sp.symbols("k0:8")

# Constant normalization v0=1.  The e=2 Cantor relation gives v1=0 and
# R-V^2=-v3^2 t^2 U.
U = (
    t**4
    + (2*v3*v2-c)/v3**2*t**3
    + v2**2/v3**2*t**2
    + 2/v3*t
    + 2*v2/v3**2
)
V = v3*t**3 + v2*t**2 + 1
K = u*t**8 + sum(k[i]*t**i for i in range(8))
H = sp.expand((K**2*U + 2*K*V + v3**2*t**2)/u**2)
Hp = sp.Poly(H, t)

# H=t^20+p t^15+terms of degree <=11.  Solve the eight high rows
# triangularly, with constant pivots.
sol = {}
for deg, var in zip(
    [19, 18, 17, 16, 15, 14, 13, 12],
    [k[7], k[6], k[5], k[4], k[3], k[2], k[1], k[0]],
):
    target = p if deg == 15 else 0
    expr = sp.expand(Hp.coeff_monomial(t**deg).subs(sol) - target)
    roots = sp.solve(sp.Eq(expr, 0), var)
    assert len(roots) == 1
    sol[var] = sp.factor(roots[0])

K = sp.expand(K.subs(sol))
H = sp.cancel(H.subs(sol))
N = sp.expand(K*U + V)
Hp = sp.Poly(sp.expand(H), t)
Np = sp.Poly(N, t)

assert Hp.coeff_monomial(t**20) == 1
for deg in [19, 18, 17, 16, 14, 13, 12]:
    assert sp.factor(Hp.coeff_monomial(t**deg)) == 0
assert sp.factor(Hp.coeff_monomial(t**15) - p) == 0

n = [sp.factor(Np.coeff_monomial(t**(12-i))) for i in range(13)]

def cubic_top(j):
    return sp.factor(sum(
        n[a]*n[b]*n[j-a-b]
        for a in range(j+1)
        for b in range(j+1-a)
    ))

# Homogeneous beta-step integral rows j=0,2,3,4.
E = {}
for j in [0, 2, 3, 4]:
    expr = sp.Rational(20, 3)*cubic_top(j) + 10*c*Hp.coeff_monomial(t**(11-j))
    E[j] = sp.factor(sp.together(expr).as_numer_denom()[0])

# Intermediate source coordinates X0=v2/v3^4, Y0=u/v2, Z0=v3^5.
X0, Y0, Z0, a = sp.symbols("X0 Y0 Z0 a")

def reduce_a5(expr):
    expr = sp.expand(expr.subs({v3: a, v2: X0*a**4, u: Y0*X0*a**4}))
    P = sp.Poly(expr, a)
    out = 0
    for (e,), coeff in P.terms():
        q, r = divmod(e, 5)
        out += coeff*Z0**q*a**r
    # Every row has the same harmless source-character factor a^4.
    out = sp.factor(out/a**4)
    assert a not in out.free_symbols
    return sp.expand(out)

rows = []
for j in [0, 2, 3, 4]:
    ej = reduce_a5(E[j])
    P = sp.Poly(ej, Y0, p)
    D = P.coeff_monomial(1)
    A1 = P.coeff_monomial(Y0)
    C1 = P.coeff_monomial(Y0*p)
    B1 = P.coeff_monomial(Y0**4)
    # No other Y0,p monomials occur.
    assert sp.expand(ej - (D + A1*Y0 + C1*Y0*p + B1*Y0**4)) == 0
    rows.append((D, A1, C1, B1))

# Full augmented determinant H0=0.
M4 = sp.Matrix([[A1, C1, B1, -D] for D, A1, C1, B1 in rows])
det4 = sp.factor(M4.det())
fl = sp.factor_list(det4)
# Remove only known nonzero monomial factors c, X0, Z0 and rational scalars.
H0 = None
for f, e in fl[1]:
    if f not in (c, X0, Z0):
        assert e == 1 and H0 is None
        H0 = f
assert H0 is not None

# First three rows.  Cramer determinant identity gives Wnum-p*Ynum=0
# globally, even on det(M3)=0; no rank stratum is divided away.
M3 = sp.Matrix([[rows[i][1], rows[i][2], rows[i][3]] for i in [0, 1, 2]])
rhs = sp.Matrix([-rows[i][0] for i in [0, 1, 2]])
MY = M3.copy(); MY[:, 0] = rhs
MW = M3.copy(); MW[:, 1] = rhs
Ynum = sp.factor(MY.det())
Wnum = sp.factor(MW.det())
Lraw = sp.factor(Wnum - p*Ynum)
fl = sp.factor_list(Lraw)
L0 = None
for f, e in fl[1]:
    if f not in (c, X0, Z0):
        assert e == 1 and L0 is None
        L0 = f
assert L0 is not None

# Invariants A=v2^3/v3^2, X=v2*v3/c, P=c*p.
A, X, P0 = sp.symbols("A X P")
sub_inv = {
    X0: A/(c**2*X**2),
    Z0: c**3*X**3/A,
    p: P0/c,
}

def invariant_numerator(expr):
    num, den = sp.together(expr.subs(sub_inv)).as_numer_denom()
    poly_c = sp.Poly(sp.expand(num), c)
    exps = [m[0] for m, _ in poly_c.terms()]
    mn = min(exps)
    out = sp.factor(num/c**mn)
    assert c not in out.free_symbols
    return sp.expand(out)

HH = invariant_numerator(H0)
LL = invariant_numerator(L0)

assert sp.Poly(HH, A, X).degree(A) == 7
assert sp.Poly(HH, A, X).degree(X) == 22
assert sp.Poly(LL, A, X, P0).degree(A) == 5
assert sp.Poly(LL, A, X, P0).degree(X) == 15
assert sp.Poly(LL, A, X, P0).degree(P0) == 1

# H is primitive in A over Q[X].
coeffs_A = sp.Poly(HH, A).all_coeffs()
g = sp.Poly(coeffs_A[0], X, domain=sp.QQ)
for coeff in coeffs_A[1:]:
    g = sp.gcd(g, sp.Poly(coeff, X, domain=sp.QQ))
assert g.degree() == 0

Rfull = sp.Poly(sp.resultant(HH, LL, A), X, P0, domain=sp.QQ)
assert Rfull.degree(X) == 210
assert Rfull.degree(P0) == 7

Rx = sp.Poly(Rfull.as_expr(), X, domain=sp.QQ[P0])
nonzero = []
for i in range(Rx.degree()+1):
    coeff = Rx.coeff_monomial(X**i)
    if coeff != 0:
        nonzero.append((i, sp.Poly(coeff, P0, domain=sp.QQ)))
assert nonzero[0][0] == 105 and nonzero[1][0] == 106
F105, F106 = nonzero[0][1], nonzero[1][1]
assert F105.degree() == F106.degree() == 7
assert sp.gcd(F105, F106).degree() == 0

# Compact frozen mod-1009 certificate.
def primitive_int_coeffs(poly):
    coeffs = poly.all_coeffs()
    den = 1
    for q in coeffs:
        den = sp.ilcm(den, int(q.q))
    vals = [int(q*den) for q in coeffs]
    cont = reduce(gcd, [abs(v) for v in vals if v])
    vals = [v//cont for v in vals]
    if vals[0] < 0:
        vals = [-v for v in vals]
    return vals

prime = 1009
mod105 = [v % prime for v in primitive_int_coeffs(F105)]
mod106 = [v % prime for v in primitive_int_coeffs(F106)]
assert mod105 == [267,316,535,657,951,133,361,417]
assert mod106 == [918,238,212,455,850,380,975,786]
P105 = sp.Poly(sum(v*P0**(7-i) for i,v in enumerate(mod105)), P0, modulus=prime)
P106 = sp.Poly(sum(v*P0**(7-i) for i,v in enumerate(mod106)), P0, modulus=prime)
assert P105.LC() != 0 and P106.LC() != 0
assert sp.gcd(P105, P106).degree() == 0

print("beta5 s12 r5 e2 exact certificate: PASS")
print("full resultant degrees: X=210, P=7")
print("mod-1009 coefficient gcd: 1")
