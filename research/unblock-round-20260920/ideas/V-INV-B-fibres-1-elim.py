#!/usr/bin/env python3
"""Second independent characterisation of d_C = deg(Q|_C): count the points of
{P=c, Q=d} by ELIMINATION (resultant / Groebner), never parametrising C.
For a fibre that is a single A^1 component this number is deg(Q|_C)."""
import sympy as sp
x, y, d = sp.symbols('x y d')

def count(P, Q, cval, dval):
    S = sp.solve([sp.expand(P - cval), sp.expand(Q - dval)], [x, y], dict=True)
    return len(S), S

def resdeg(P, Q, cval):
    R = sp.resultant(sp.expand(P - cval), sp.expand(Q - d), y)
    R = sp.factor(sp.expand(R))
    Rp = sp.Poly(sp.expand(sp.resultant(sp.expand(P-cval), sp.expand(Q-d), y)), x, d)
    return R, Rp.degree(d)

print("sympy", sp.__version__)
print()
print("KELLER, curved A^1 fibre:  P = x+(y+x^2)^3,  Q = y+x^2")
P, Q = x + (y + x**2)**3, y + x**2
for cval in [0, 2]:
    R, dg = resdeg(P, Q, cval)
    print("  c =", cval, " Res_y(P-c,Q-d) =", R, "  deg_d =", dg)
    for dval in [0, 1, sp.Rational(7, 2)]:
        n, S = count(P, Q, cval, dval)
        print("     #{P=c,Q=d} for d =", dval, ":", n, S)
print()
print("NON-KELLER control:  P = x,  Q = x*y^2+y   (fibre {x=1})")
P, Q = x, x*y**2 + y
R, dg = resdeg(P, Q, 1)
print("  c = 1  Res_y(P-c,Q-d) =", R, "  deg_d =", dg)
for dval in [0, 1, sp.Rational(7, 2)]:
    n, S = count(P, Q, 1, dval)
    print("     #{P=1,Q=d} for d =", dval, ":", n)
print()
print("NON-KELLER control: P = x+x^2*y, Q = y^2, A^1 component {x=0} of {P=0}")
P, Q = x + x**2*y, y**2
for dval in [1, 4, sp.Rational(9, 4)]:
    S = sp.solve([x, sp.expand(Q - dval)], [x, y], dict=True)
    print("     #({x=0} cap {Q=d}) for d =", dval, ":", len(S), S)
