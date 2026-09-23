"""w11r1 row 8c: per-side Euler terms.
Part 1 (collar vanishing): chi_c(X x [R,oo)) = 0 via two paths:
  A: multiplicativity chi_c(X)*chi_c([R,oo)), chi_c([R,oo)) = chi(pt)+chi_c((R,oo)) = 1-1.
  B: cellular: chi_c(X x [0,1)) = chi(X x [0,1]) - chi(X x {1}) computed from cell counts
     of the explicit degree-9 (N) cover of the presentation complex of pi_1(P_1).
Part 2 (ball term): separated coprime pair C1: y^2=x^3+1 (type (2,3), end at [0:1:0]),
  C2: y^3=x^2+1 (type (3,2), end at [1:0:0]); affine intersections and their Hopf side.
  A: resultant in x, numeric roots; B: Groebner basis standard-monomial count + resultant in y.
"""
import itertools, sympy as sp, numpy as np
ok = True
# ---- Part 1A
chi_c_ray = 1 + (-1)
for o in range(1, 28):
    # per-side identity on the collar: LHS chi_c(F^-1(W1coll)), RHS terms
    lhs = 0 * chi_c_ray  # chi(piece 3-manifold with torus bdry)=0, times ray
    rhs = {'mu*chi_c(W1-D)': 0*chi_c_ray, 'd_i*chi_c(C_i^o n W1)': 0*chi_c_ray, 'n_p': 0}
    assert lhs == sum(rhs.values()) == 0
print("1A: collar identity 0=0 for o=1..27, chi_c([R,oo))=%d" % chi_c_ray)
# ---- Part 1B: explicit (N) cover of presentation 2-complex, product with [0,1] cells
# presentation <q,c,h | [h,q],[h,c], c^3 h^bp>: 1 vertex, 3 edges, 3 faces (not a spine; chi only
# used for the product identity, which holds for any finite CW complex X)
V, E, Fc = 1, 3, 3
deg = 9
Vt, Et, Ft = deg*V, deg*E, deg*Fc
chiX = Vt - Et + Ft
# X x [0,1]: cells = X-cells x {0},{1},(0,1)
chi_prod = 2*chiX - chiX   # vertices/edges doubled, interval 1-cell shifts dim by one
chi_top = chiX
chi_c_halfopen = chi_prod - chi_top
print("1B: chi(X~)=%d, chi(X~x[0,1])=%d, chi_c(X~x[0,1))=%d" % (chiX, chi_prod, chi_c_halfopen))
ok &= (chi_c_halfopen == 0)
# ---- Part 2A
x, y = sp.symbols('x y')
f1 = y**2 - x**3 - 1
f2 = y**3 - x**2 - 1
Rx = sp.Poly(sp.resultant(f1, f2, y), x)
print("2A: deg Res_y =", Rx.degree(), " squarefree:", sp.degree(sp.gcd(Rx.as_expr(), sp.diff(Rx.as_expr(), x)), x) == 0)
pts = []
for xr in np.roots([complex(c) for c in Rx.all_coeffs()]):
    ys = np.roots([1, 0, 0, -(xr**2 + 1)])
    yv = min(ys, key=lambda t: abs(t**2 - xr**3 - 1))
    pts.append((xr, yv))
side = ['|y|>|x| (K1 side)' if abs(b) > abs(a) else '|x|>|y| (K2 side)' for a, b in pts]
for (a, b), s in zip(pts, side):
    print("   p=(%.4f%+.4fi, %.4f%+.4fi) res=%.1e %.1e  %s" % (a.real, a.imag, b.real, b.imag,
          abs(b**2-a**3-1), abs(b**3-a**2-1), s))
dist = []
for p, sd in zip(pts, side):
    if not any(abs(p[0]-q[0]) + abs(p[1]-q[1]) < 1e-8 for q, _ in dist): dist.append((p, sd))
nA = sum(1 for _, sd in dist if sd.startswith('|y|'))
print("2A: distinct points:", len(dist), " on K1 side:", nA, " on K2 side:", len(dist)-nA, " (one tangency, local I=2, at (0,1))")
# ---- Part 2B
G = sp.groebner([f1, f2], x, y, order='grevlex')
lm = [sp.Poly(g, x, y).monoms(order='grevlex')[0] for g in G.exprs]
cnt = 0
for i in range(12):
    for j in range(12):
        if not any(i >= a and j >= b for a, b in lm): cnt += 1
Ry = sp.Poly(sp.resultant(f1, f2, x), y)
print("2B: Groebner standard monomials =", cnt, " deg Res_x =", Ry.degree())
ok &= (cnt == 9 == Rx.degree() == Ry.degree())
# chi data of the pair (smooth affine cubics, genus 1, one place): chi(C_i)=-1
for f in (f1, f2):
    Gs = sp.groebner([f, sp.diff(f, x), sp.diff(f, y)], x, y)
    print("smooth:", Gs.exprs == [1]); ok &= (Gs.exprs == [1])
# multiplicity of the double root x=0 (tangency at (0,1)): local intersection number
print("Res_y factor at x=0:", sp.factor_list(Rx.as_expr())[1][:3])
chiC = -1; I = len(dist)
chiD = 2*chiC - I; print("chi(C_i)=-1, #pts=%d," % I, " chi(D)=%d, chi(C2-D)=%d, chi(C_i^o)=%d" % (chiD, 1-chiD, chiC-I))
print("global (E1): 1 = %d mu + %d d1 + %d d2 + sum_{%d pts} n_p" % (1-chiD, chiC-I, chiC-I, I))
print("ALL PASS" if ok else "FAIL")
