#!/usr/bin/env python3
"""Independent exact replay of the marked-shear algebra (finite calibration)."""

import sympy as sp

x, y, t, B, c, ell, w = sp.symbols("x y t B c ell w")


def t_order(expr):
    numerator, denominator = sp.fraction(sp.cancel(expr))
    pnum = sp.Poly(numerator, t)
    pden = sp.Poly(denominator, t)
    return min(k[0] for k, _ in pnum.terms()) - min(k[0] for k, _ in pden.terms())


# Chart calculation for a genuine multi-term h in y^N0 C[y].
m, n0 = 3, 2
h = y**n0 + 2*y**(n0 + 2) + 3*y**(n0 + 5)
L0 = (m + 1)*n0 + m
X = B/t**m
Y = t**(m + 1)/B
eps = sp.cancel(h.subs(y, Y)/X)
assert t_order(eps) == L0
assert sp.simplify(
    sp.cancel((Y**(n0 + 1)/t) * (1 + 2*Y**2 + 3*Y**5))
    - t**L0/B**(n0 + 1) * (1 + 2*Y**2 + 3*Y**5)
) == 0

s = (B - c)/t
tp = t*(1 + eps)
Bp = B*(1 + eps)**(m + 1)
sp_expr = (Bp - c)/tp
sp_delta = (
    B*((1 + eps)**(m + 1) - 1) - t*s*eps
)/(t*(1 + eps))
assert sp.simplify(sp_expr - s - sp_delta) == 0

w_symbol = (s - ell)/t
wp_symbol = (sp_expr - ell)/(t*(1 + eps))
wd_formula = ((sp_expr - s)/t - w_symbol*eps)/(1 + eps)
assert sp.simplify(wp_symbol - w_symbol - wd_formula) == 0

# Exact t-adic check after writing the arbitrary regular unit as u(t).
u = sp.symbols("u")
eps_ordered = t**L0*u
sM = ell + t*w
BM = c + t*sM
delta_ordered = sp.cancel((
    BM*((1 + eps_ordered)**(m + 1) - 1)
    - t*sM*eps_ordered
)/(t*(1 + eps_ordered)))
w_delta_ordered = sp.cancel(
    (delta_ordered/t - w*eps_ordered)/(1 + eps_ordered)
)
assert t_order(delta_ordered) == L0 - 1
assert t_order(w_delta_ordered) == L0 - 2

# Exact support replay on a polynomial with both x- and y-axis terms.
P = 2*x**4*y + 3*x**2*y**3 + 5*x*y**2 + 7*y**5 + 11*x**3 + 13
N = 8
PN = sp.Poly(sp.expand(P.subs(x, x + y**N, simultaneous=True)), x, y).as_expr()


def ends(poly):
    exponents = [0] + [i - j for (i, j), _ in sp.Poly(poly, x, y).terms()]
    return min(exponents), max(exponents)


lo, hi = ends(P)
loN, hiN = ends(PN)
d = sp.degree(P, x)
leading = sp.Poly(P, x).nth(d)
r = sp.degree(leading, y)
dwidth = d
assert hiN == hi
assert loN == -(N*d + r)
assert sp.degree(PN.subs(x, 0), y) == N*d + r
assert sp.degree(PN.subs(y, 0), x) == sp.degree(P.subs(y, 0), x)

# Subgroup normal form and invariance under a second allowed shear.
d, N0 = 3, 3
ad = y**2 + 2
q = 1 + 2*y + y**4 + 2*y**6
rem = 4*y + 5
asub = d*ad*q + rem
P0 = ad*x**d + asub*x**(d - 1) + (y + 1)*x + 1


def normalizer(poly, cutoff):
    xp = sp.Poly(poly, x)
    degree = xp.degree()
    quotient, remainder = sp.Poly(xp.nth(degree - 1), y).div(
        sp.Poly(degree*xp.nth(degree), y)
    )
    high = sum(
        coefficient*y**monomial[0]
        for monomial, coefficient in quotient.terms()
        if monomial[0] >= cutoff
    )
    normalized = sp.expand(poly.subs(x, x - high, simultaneous=True))
    return normalized, quotient, remainder, high


normal, q0, r0, high0 = normalizer(P0, N0)
allowed = y**N0 + 2*y**(N0 + 3)
P1 = sp.expand(P0.subs(x, x + allowed, simultaneous=True))
normal1, q1, r1, high1 = normalizer(P1, N0)
assert sp.expand(normal1 - normal) == 0
assert sp.expand(r0.as_expr() - rem) == 0
assert sp.expand(r1.as_expr() - r0.as_expr()) == 0
assert sp.expand(high1 - high0 - allowed) == 0

print(f"chart: exact identities; h order {t_order(eps)}; s,w errors {L0-1},{L0-2}")
print(f"width: n+ {hi}->{hiN}; n- {lo}->{loN}; d={dwidth}, r={r}, N={N}")
print("normal form: exact remainder and normalized pair invariant under allowed shear")
print("LIMIT: finite symbolic calibration only; all-degree claims follow from the hand derivation")
