#!/usr/bin/env python3
"""Enumerate 2 more multi-root GI solutions for r=6 (P side), beyond the
section-5 (D,n)=(6,4) example, using the exact R-ansatz of Theorem GI sec.3
and an independent rational-cover residue check."""
import sympy as sp

B, z = sp.symbols('B z')
r = 6

def ode_ok(a_expr, R_expr):
    lhs = sp.diff(R_expr,B) + sp.diff(a_expr,B)*R_expr/(r*a_expr) - 1/B
    return sp.cancel(lhs) == 0

# Case A: D=6, n=6 (both roots r-divisible; u=B(B-1) rational, no cover needed)
aA = B**6*(B-1)**6
RA = sp.symbols('R0 c0 c1')
r0, c0, c1 = sp.symbols('r0 c0 c1')
Rform = r0 + c0/B + c1/(B-1)
eq = sp.together(sp.diff(Rform,B) + sp.diff(aA,B)*Rform/(r*aA) - 1/B)
num = sp.numer(sp.cancel(eq))
sol = sp.solve(sp.Poly(sp.expand(num), B).all_coeffs(), [r0,c0,c1])
print("Case A (D=6,n=6): solution", sol)
if sol:
    RA_final = Rform.subs(sol)
    print(" check:", ode_ok(aA, RA_final))

# Case B: D=12, n=1 (r|D only, D=2r; n=1 not divisible by r -> pole only allowed at B=0)
aB = B**12*(B-1)
Rform2 = r0 + c0/B**2 + c1/B  # pole order n_0/r = 12/6=2 at 0, none at c=1 since n_c=1 not r-div
eq2 = sp.together(sp.diff(Rform2,B) + sp.diff(aB,B)*Rform2/(r*aB) - 1/B)
num2 = sp.numer(sp.cancel(eq2))
sol2 = sp.solve(sp.Poly(sp.expand(num2), B).all_coeffs(), [r0,c0,c1])
print("Case B (D=12,n=1): solution", sol2)
if sol2:
    RB_final = Rform2.subs(sol2)
    print(" check:", ode_ok(aB, RB_final))
