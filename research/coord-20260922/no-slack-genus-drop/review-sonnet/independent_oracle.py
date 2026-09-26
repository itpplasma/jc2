#!/usr/bin/env python3
"""Independent re-derivation (sympy only, no reuse of author's code) of the
Section 5 control u = x^2 y^2 + 2 x y + x^3, plus two checks NOT in the
author's script: the c=0 reducibility (by factoring) and the collapse of
the line x=0 under the (x,y)->(x,w=xy+1) map used in C4."""
import sympy as sp

x, y, w, s, t = sp.symbols("x y w s tau")
u = x**2*y**2 + 2*x*y + x**3

# 1. Re-derive C1 from scratch (no dependence on author's identity string).
lhs = sp.expand(u + 1)
rhs = sp.expand((x*y+1)**2 + x**3)
print("C1 recompute:", lhs == rhs)

# 2. Independent smoothness check at c=-1 via resultant elimination instead
#    of a Groebner basis: eliminate y from {u+1, u_y}, then check the
#    resultant in x shares no root with the further condition u_x=0 AT
#    matching y -- do it by solving directly (small system, exact).
ux, uy = sp.diff(u, x), sp.diff(u, y)
sols = sp.solve([sp.Eq(u, -1), sp.Eq(ux, 0), sp.Eq(uy, 0)], [x, y])
print("C2 recompute: singular points on fibre c=-1 ->", sols, "(expect [])")

# 3. NEW: factor u to exhibit the c=0 reducibility claimed in Section 5
#    prose but not exercised by any C1-C6 check in the author's script.
fac = sp.factor(u)
print("u factors as:", fac)
second = sp.expand(u/x)
print("u/x =", second, " (claim: u = x*(x y^2+2y+x^2))")

# 4. NEW: does the line x=0 (part of the c=0 fibre) collapse to a single
#    point under (x,y) -> (x, w=x y+1), the map used in C4?
#    On x=0, w = 0*y+1 = 1 identically, independent of y.
w_on_line = sp.simplify((x*y+1).subs(x, 0))
print("w on the line x=0:", w_on_line, "(collapses to a point iff constant)")
on_target = sp.simplify(w_on_line**2 - (1 - sp.Integer(0)**3))
print("is (0,1) on w^2=1-x^3 ?", on_target == 0)

# 5. Independent oracle for genus, NOT Singular: Sage's arithmetic-geometry
#    stack (EllipticCurve), a different code path from normal.lib genus().
sage_src = r'''
vals = {"17/3": QQ(17)/3, "-5/7": QQ(-5)/7, "2": QQ(2), "0": QQ(0)}
for label, sv in vals.items():
    disc = -16*(4*0^3 + 27*(-sv)^2)  # short Weierstrass w^2=x^3-(-sv): y^2=x^3+... form
    # use w^2 = s - x^3  <=>  w^2 = -(x^3 - s), set Y=w, X=x: Y^2 = -X^3+s
    # multiply to Weierstrass y^2=x^3+A x+B via (X,Y)->(-X,Y): Y^2 = X^3 + s
    try:
        E = EllipticCurve([0, sv])
        print(label, "smooth elliptic, disc=", E.discriminant(), "j=", E.j_invariant())
    except Exception as e:
        print(label, "SINGULAR (not an elliptic curve):", str(e)[:60])
'''
with open("/tmp/claude-1000/-home-ert-proj-jc2/7b93ecd1-ebe1-4b21-bff3-3e8ae54780d7/scratchpad/oracle.sage", "w") as f:
    f.write(sage_src)
print("sage script written")
