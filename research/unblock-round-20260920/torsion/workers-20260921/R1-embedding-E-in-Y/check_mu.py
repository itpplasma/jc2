#!/usr/bin/env python3
"""mu of the controls = dim_Q Q[x,y]/(P-U0,Q-V0) at a random rational point
(standard-monomial count from a grevlex Groebner basis; exact), and the
retained sheet count over a smooth point of C, and over the node."""
import sympy as sp
from sympy import symbols, groebner, Rational, Poly
x, y = symbols('x y')
def quot_dim(F, G):
    Gb = groebner([sp.expand(F), sp.expand(G)], x, y, order='grevlex')
    lead = [Poly(g, x, y).monoms(order='grevlex')[0] for g in Gb.exprs]
    # count standard monomials (bounded box)
    B = 80
    cnt = 0
    for i in range(B):
        for j in range(B):
            if not any(i >= a and j >= b for (a, b) in lead):
                cnt += 1
    return cnt
def radical_ok(F, G):
    Gb = groebner([sp.expand(F), sp.expand(G)], x, y, order='lex')
    g = [gg for gg in Gb.exprs if gg.free_symbols <= {y}][0]
    return sp.gcd(Poly(g, y), Poly(g, y).diff(y)).degree() == 0
U0, V0 = Rational(7, 3), Rational(-5, 11)
for e_ in (2, 3):
    g1 = x**(e_+1)*y + x
    P = sp.expand(g1**2 + y); Q = sp.expand(g1**(2*e_-1))
    mu = quot_dim(P - U0, Q - V0)
    c0 = Rational(3, 2)
    d = quot_dim(P - c0**2, Q - c0**(2*e_-1))
    print(f"F_{e_}: mu = {mu}; retained over smooth C-point = {d}; missing = {mu-d} (expected e={e_}: index e, residue degree 1)")
g1 = x**3*y + x
P = sp.expand(g1**2 + y); Q = sp.expand(g1**3 + g1**5)
mu = quot_dim(P - U0, Q - V0)
c0 = Rational(3, 2)
d = quot_dim(P - c0**2, Q - (c0**3 + c0**5))
dn = quot_dim(P + 1, Q)
print(f"F_2': mu = {mu}; retained over smooth C-point = {d}; missing = {mu-d}; source points over the node (with multiplicity) = {dn}")
