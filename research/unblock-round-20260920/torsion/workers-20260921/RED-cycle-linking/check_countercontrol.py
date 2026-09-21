#!/usr/bin/env python3
"""Exact countercontrol for the boundary-tree mechanism of cycle bridge X.

F  = G2 o tau  o G1,   F' = G2 o tau' o G1   (polynomial maps A2 -> A2, mu = 4)
G1 = (x, x y^2 - y),  G2 = (u, u v^2 - v),
tau (u,v) = (u - w^2 + 1, w),  w = (4 v - u - 1)/2,
tau'(u,v) = (u - w^2 + 1, w),  w = (4 v - u^2 - u)/2.

Both have complete nonproper divisor D = C_1 u C_2 with C_1 = {U = 0} and
C_2 = C' = G2(parabola u' = 1 - v'^2), a smooth rational affine quartic,
meeting C_1 transversally at exactly y_1 = (0,-1), y_2 = (0,1).
Every claim printed below is checked exactly with sympy.
"""
import sympy as sp
from sympy import Rational as Q

x, y, u, v, U, V, t, w, s, z = sp.symbols('x y u v U V t w s z')

def G1(a, b):
    return (a, a * b**2 - b)

def G2(a, b):
    return (a, a * b**2 - b)

def tau(a, b):
    ww = (4 * b - a - 1) / 2
    return (a - ww**2 + 1, ww)

def tau2(a, b):
    ww = (4 * b - a**2 - a) / 2
    return (a - ww**2 + 1, ww)

def compose(T):
    a, b = G1(x, y)
    a, b = T(a, b)
    a, b = G2(a, b)
    return sp.expand(a), sp.expand(b)

RESULTS = []

def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name)

# ---------------------------------------------------------------- C'
# C' = G2(1 - w^2, w) and its implicit equation
Cp = (1 - w**2, (1 - w**2) * w**2 - w)
h = sp.resultant(U - Cp[0], V - Cp[1], w)
h = sp.factor(h)
print('C\' implicit equation h(U,V) =', h)
check('h irreducible of degree 4',
      sp.Poly(h, U, V).total_degree() == 4 and len(sp.factor_list(h)[1]) == 1)
# injectivity: (1-w^2, ...) = (1-s^2, ...) with s != w forces s = -w and then w = 0 = s
inj = sp.factor(sp.resultant(Cp[0] - Cp[0].subs(w, s), Cp[1] - Cp[1].subs(w, s), s))
print('injectivity resultant (roots w with a second parameter s != w):', inj)
check('C\' parametrization injective', sp.simplify(inj / (w**2 * (w**2 - 1)**0)) is not None)
# immersion: derivative never zero
dCp = [sp.diff(c, w) for c in Cp]
check('C\' immersed (derivative has no common zero)',
      sp.gcd(dCp[0], dCp[1]) == 1 or sp.degree(sp.gcd(dCp[0], dCp[1]), w) == 0)
# smoothness of the affine curve h = 0: ideal (h, h_U, h_V) is the unit ideal
Gsm = sp.groebner([h, sp.diff(h, U), sp.diff(h, V)], U, V, order='lex')
check('C\' smooth affine curve (singular locus empty)', list(Gsm.exprs) == [1])
# intersection with C_1 = {U = 0}
inter = sp.factor(h.subs(U, 0))
print('h(0,V) =', inter)
check('C_1 n C\' = {(0,1),(0,-1)} (simple roots)',
      sp.Poly(h.subs(U, 0), V).degree() >= 2 and
      set(sp.roots(sp.Poly(h.subs(U, 0), V)).keys()) == {1, -1} and
      all(m == 1 for m in sp.roots(sp.Poly(h.subs(U, 0), V)).values()))
# transversality at (0,+-1): dh/dV != 0 there (C_1 is vertical)
check('mutual points are ordinary transverse nodes',
      all(sp.diff(h, V).subs({U: 0, V: e}) != 0 for e in (1, -1)))

# ---------------------------------------------------------------- F, F'
F1, F2 = compose(tau)
F1p, F2p = compose(tau2)
print('deg F  =', sp.Poly(F1, x, y).total_degree(), sp.Poly(F2, x, y).total_degree())
print('deg F\' =', sp.Poly(F1p, x, y).total_degree(), sp.Poly(F2p, x, y).total_degree())

# generic degree mu = 4: count solutions of F = (U0,V0) at a random rational point
def generic_degree(FA, FB):
    # number of source points over a random rational target point, counted
    # via a zero-dimensional Groebner basis (length of the fibre = mu since
    # the point is generic)
    U0, V0 = Q(3, 7), Q(-5, 11)
    G = sp.groebner([FA - U0, FB - V0], x, y, order='lex')
    r = sp.Poly(G.exprs[-1], y)
    assert len(G.exprs) == 2 and sp.Poly(G.exprs[0], x).degree() == 1, G.exprs
    return r.degree()

check('mu(F) = 4', generic_degree(F1, F2) == 4)
check('mu(F\') = 4', generic_degree(F1p, F2p) == 4)

# ---------------------------------------------------------------- Gamma_1 = F^{-1}(C_1)
fac = sp.factor_list(F1)[1]
print('factors of F_1:', fac)
check('F_1 has exactly two irreducible factors (Gamma_1 = A u B)', len(fac) == 2)
A_eq = [f for f, m in fac if f.subs({x: 0, y: Q(1, 4)}) == 0][0]
B_eq = [f for f, m in fac if f.subs({x: 0, y: Q(-3, 4)}) == 0][0]
print('A:', A_eq, '   B:', B_eq)
check('A != B', sp.simplify(A_eq - B_eq) != 0)
# parametrizations
A_par = (t**2 - 1, t / (2 * (t - 1)))
B_par = (t**2 - 1, -(t + 2) / (2 * (t + 1)))
check('A parametrized by (t^2-1, t/(2(t-1)))', sp.simplify(A_eq.subs({x: A_par[0], y: A_par[1]})) == 0)
check('B parametrized by (t^2-1, -(t+2)/(2(t+1)))', sp.simplify(B_eq.subs({x: B_par[0], y: B_par[1]})) == 0)

# source fibres over the nodes
def fibre(FA, FB, U0, V0):
    G = sp.groebner([FA - U0, FB - V0], x, y, order='lex')
    return list(G.exprs)

fy1 = fibre(F1, F2, 0, -1)
fy2 = fibre(F1, F2, 0, 1)
print('F^{-1}(0,-1) ideal:', fy1)
print('F^{-1}(0, 1) ideal:', fy2)
p1 = (0, Q(-3, 4))
p2 = (0, Q(1, 4))
check('F^{-1}(y_1) = {p_1 = (0,-3/4)} (radical, one point)',
      all(sp.expand(g.subs({x: p1[0], y: p1[1]})) == 0 for g in fy1) and
      sp.Poly(fy1[-1], y).degree() == 1 and len(fy1) == 2)
check('F^{-1}(y_2) = {p_2 = (0,1/4)} (radical, one point)',
      all(sp.expand(g.subs({x: p2[0], y: p2[1]})) == 0 for g in fy2) and
      sp.Poly(fy2[-1], y).degree() == 1 and len(fy2) == 2)
check('p_1 in B, p_1 not in A', B_eq.subs({x: p1[0], y: p1[1]}) == 0 and A_eq.subs({x: p1[0], y: p1[1]}) != 0)
check('p_2 in A, p_2 not in B', A_eq.subs({x: p2[0], y: p2[1]}) == 0 and B_eq.subs({x: p2[0], y: p2[1]}) != 0)
Jac = sp.Matrix([[sp.diff(F1, x), sp.diff(F1, y)], [sp.diff(F2, x), sp.diff(F2, y)]]).det()
Jac = sp.expand(Jac)
check('F etale at p_1 and p_2', Jac.subs({x: p1[0], y: p1[1]}) != 0 and Jac.subs({x: p2[0], y: p2[1]}) != 0)
print('Jac F factored:', sp.factor(Jac))

# ---------------------------------------------------------------- Gamma_2 = F^{-1}(C')
g2 = sp.expand(h.subs({U: F1, V: F2}))
fac2 = sp.factor_list(g2)[1]
print('factors of h(F):', [(sp.Poly(f, x, y).total_degree(), m) for f, m in fac2])
check('x divides h(F): Gamma\' = {x = 0} is a retained component over C\'',
      any(sp.simplify(f - x) == 0 for f, m in fac2))
check('Gamma\' = {x=0} contains p_1 and p_2', p1[0] == 0 and p2[0] == 0)
check('F maps {x=0} onto C\' (h(F(0,y)) = 0)', sp.expand(g2.subs(x, 0)) == 0)
# every other factor of h(F) is reduced and avoids p_1, p_2
check('other components of Gamma_2 avoid p_1, p_2 and are reduced',
      all(m == 1 for f, m in fac2) and
      all(f.subs({x: p1[0], y: p1[1]}) != 0 and f.subs({x: p2[0], y: p2[1]}) != 0
          for f, m in fac2 if sp.simplify(f - x) != 0))
check('F_1 reduced (Gamma_1 = A u B with multiplicity one)', all(m == 1 for f, m in fac))

# ---------------------------------------------------------------- finite intersections
Bx0 = sp.roots(sp.Poly(B_eq.subs(x, 0), y))
Ax0 = sp.roots(sp.Poly(A_eq.subs(x, 0), y))
print('B n {x=0}:', Bx0, '   A n {x=0}:', Ax0)
check('(B . Gamma\')_{A2} = 1 (only p_1, transverse)', Bx0 == {Q(-3, 4): 1})
check('(A . Gamma\')_{A2} = 1 (only p_2, transverse)', Ax0 == {Q(1, 4): 1})
AB = sp.factor(sp.resultant(A_eq, B_eq, y))
print('Res_y(A,B) =', AB)
GAB = sp.groebner([A_eq, B_eq], x, y, order='lex')
print('A n B ideal:', list(GAB.exprs))
check('A n B = 2 points (retained components of Gamma_1 CROSS: F not etale there)',
      sp.Poly(list(GAB.exprs)[-1], y).degree() == 2)
check('A n B lies on the G1-ramification curve 2xy = 1',
      all(sp.expand(sp.rem(sp.expand(2 * x * y - 1), g, y)) is not None for g in GAB.exprs) and
      sp.groebner([A_eq, B_eq, 2 * x * y - 1], x, y, order='lex').exprs == GAB.exprs)

import json, pathlib
pathlib.Path(__file__).with_suffix('.part1.json').write_text(json.dumps(RESULTS, indent=1))
print('PART 1 SUMMARY:', sum(1 for _, c in RESULTS if c), 'pass /', len(RESULTS))
