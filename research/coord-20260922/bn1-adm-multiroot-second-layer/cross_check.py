#!/usr/bin/env python3
"""Independent cross-checks (different method/oracle) of layer1.py and
locate_control_failure2.py results."""
import sympy as sp
from sympy import Rational as Q

B, t = sp.symbols('B t')

# --- Cross-check 1: layer-1 nullity via Matrix.nullspace (different sympy path
# than linsolve) for the smallest degree cap. ---
p1 = sp.symbols('p1_0:4')
p2 = sp.symbols('p2_0:5')
poly1 = sum(p1[i]*B**i for i in range(4))
poly2 = sum(p2[i]*B**i for i in range(5))
a6 = B**6*(B-1)**4
b9 = B**9*(B-1)**6
a5 = B**3*(B-1)**3*poly1
b8 = B**4*(B-1)**5*poly2
eq = sp.expand((-6)*a6*sp.diff(b8,B) - (-8)*sp.diff(a6,B)*b8
               + (-5)*a5*sp.diff(b9,B) - (-9)*sp.diff(a5,B)*b9)
coeffs = sp.Poly(eq, B).all_coeffs()
unknowns = list(p1)+list(p2)
M, rhs = sp.linear_eq_to_matrix(coeffs, unknowns)
ns = M.nullspace()
print("cross-check1: unknowns=", len(unknowns), "rank(via nullspace)=", len(unknowns)-len(ns),
      "nullity=", len(ns), "(layer1.py reported rank=6 nullity=3 for this cap)")

# --- Cross-check 2: numeric substitution of the section-5 control's Jacobian
# at random rational B, t, confirming the exact t^-7 pole and nonconstant t^0
# term found symbolically. ---
x, y = sp.symbols('x y')
Bxy = x**3*y**2
Wxy = x**2*y
G = x*(1-Bxy); H = Wxy**3*(Bxy-1)**2; S = G+H
P = S**2 - y
Qp = S**3 + S - Q(3,2)*x*y
J = sp.diff(P,x)*sp.diff(Qp,y) - sp.diff(P,y)*sp.diff(Qp,x)

Bval = Q(7,5)
for tval in [Q(1,1000), Q(1,7919)]:
    xv = Bval/tval**2
    yv = tval**3/Bval
    Jnum = J.subs({x: xv, y: yv})
    pred_pole = Q(18)*Bval**8*(Bval-1)**5*(2*Bval-1)  # coeff of t^-7 (from 36B^9(B-1)^5(2B-1)/(2B))
    approx = Jnum * tval**7  # should approach pred_pole as tval->0
    print(f"cross-check2 t={float(tval):.2e}: t^7*J = {sp.N(approx,15)}  predicted leading coeff = {sp.N(pred_pole,15)}")
