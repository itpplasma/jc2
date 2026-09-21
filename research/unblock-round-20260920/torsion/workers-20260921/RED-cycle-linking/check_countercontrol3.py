#!/usr/bin/env python3
"""Part 3: second countercontrol with a missing index >= 2 over C_1.

F'' = H o tau o G1,  H(u,v) = (u, u v^3 - v)  (mu_H = 3, missing line over u = 0
with index 2),  G1 = (x, x y^2 - y),  tau as in part 1.  mu = 6.
Same first coordinate as part 1, hence the same Gamma_1 = A u B and the same
p_1 = B(1) = (0,-3/4), p_2 = A(-1) = (0,1/4); Gamma' = {x = 0} again lies over
C'' = H(tau({u=0})) and contains p_1, p_2.  lk(B, Gamma') = (B . Gamma')_fin = 1.
Missing indices: a^{(1)} over C_1 computed by meridian monodromy (numerically),
e_2 = 1 over C'' with a^{(2)} = (1).
"""
import sympy as sp
from sympy import Rational as Q
import mpmath as mp
x, y, t, U, V, w = sp.symbols('x y t U V w')
def G1(a, b): return (a, a * b**2 - b)
def H(a, b): return (a, a * b**3 - b)
def tau(a, b):
    ww = (4 * b - a - 1) / 2
    return (a - ww**2 + 1, ww)
a1, b1 = G1(x, y); a2, b2 = tau(a1, b1); F1, F2 = H(a2, b2)
F1, F2 = sp.expand(F1), sp.expand(F2)
Cpp = (1 - w**2, (1 - w**2) * w**3 - w)
h = sp.factor(sp.resultant(U - Cpp[0], V - Cpp[1], w))
RES = []
def check(name, cond):
    RES.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
print("C'' implicit equation:", h)
check("C'' irreducible quintic", sp.Poly(h, U, V).total_degree() == 5 and len(sp.factor_list(h)[1]) == 1)
Gs = sp.groebner([h, sp.diff(h, U), sp.diff(h, V)], U, V, order='lex')
print("singular locus of C'':", Gs.exprs)
sing = sp.solve(list(Gs.exprs), [U, V], dict=True)
hess_ok = all(sp.simplify(sp.hessian(h, (U, V)).subs(pt).det()) != 0 for pt in sing)
check("C'' has exactly two intrinsic ordinary nodes (nondegenerate Hessian), V = 0, U^2 - U + 1 = 0",
      list(Gs.exprs) == [U**2 - U + 1, V] and len(sing) == 2 and hess_ok)
r0 = sp.roots(sp.Poly(h.subs(U, 0), V))
check("C_1 n C'' = {(0,1),(0,-1)}, simple, transverse", set(r0) == {1, -1} and all(m == 1 for m in r0.values())
      and all(sp.diff(h, V).subs({U: 0, V: e}) != 0 for e in (1, -1)))
def fibre_count(U0, V0):
    Gb = sp.groebner([F1 - U0, F2 - V0], x, y, order='lex'); ex = list(Gb.exprs)
    if ex == [1]: return 0
    assert len(ex) == 2 and sp.Poly(ex[0], x).degree() == 1, ex
    P1 = sp.Poly(ex[1], y)
    return P1.degree() - sp.gcd(P1, P1.diff(y)).degree()  # number of distinct roots
mu = fibre_count(Q(3, 7), Q(-5, 11)); print('mu =', mu); check('mu = 6', mu == 6)
n1 = fibre_count(0, Q(5, 3)); w0 = Q(7, 5); n2 = fibre_count(Cpp[0].subs(w, w0), Cpp[1].subs(w, w0))
print('n_1 =', n1, ' n_2 =', n2)
check('d_1 = 2 (e_1 = 4), d_2 = 5 (e_2 = 1), ledger e_1 + e_2 = mu - 1', n1 == 2 and n2 == 5)
check('F^{-1}(y_1) = {p_1}, F^{-1}(y_2) = {p_2}', fibre_count(0, -1) == 1 and fibre_count(0, 1) == 1
      and F1.subs({x: 0, y: Q(-3, 4)}) == 0 and F2.subs({x: 0, y: Q(-3, 4)}) == -1
      and F1.subs({x: 0, y: Q(1, 4)}) == 0 and F2.subs({x: 0, y: Q(1, 4)}) == 1)
A_eq = 4*x*y**2 - 4*x*y + x - 4*y + 1; B_eq = 4*x*y**2 + 4*x*y + x - 4*y - 3
check('F_1 = -A * B / 4 (same Gamma_1 as part 1)', sp.expand(4 * F1 + A_eq * B_eq) == 0)
Jac = sp.expand(sp.Matrix([[sp.diff(F1, x), sp.diff(F1, y)], [sp.diff(F2, x), sp.diff(F2, y)]]).det())
check('F etale at p_1, p_2', Jac.subs({x: 0, y: Q(-3, 4)}) != 0 and Jac.subs({x: 0, y: Q(1, 4)}) != 0)
check("Gamma' = {x=0} maps onto C''", sp.expand(h.subs({U: F1.subs(x, 0), V: F2.subs(x, 0)})) == 0)
check("(B . Gamma')_fin = 1 = lk (only p_1), (A . Gamma')_fin = 1 (only p_2)",
      sp.roots(sp.Poly(B_eq.subs(x, 0), y)) == {Q(-3, 4): 1} and sp.roots(sp.Poly(A_eq.subs(x, 0), y)) == {Q(1, 4): 1})
# meridian monodromy around C_1 at (0, 5/3): composite root tracking
mp.mp.dps = 30
def preimages(U0, V0):
    pts = []
    vs = mp.polyroots([U0, 0, -1, -V0]) if abs(U0) > mp.mpf('1e-40') else [-V0]
    for v in vs:
        uu = U0 + v**2 - 1; vv = (2 * v + uu + 1) / 4
        for yy in mp.polyroots([uu, -1, -vv]):
            pts.append((uu, yy))
    return pts
def track(loop, steps=6000):
    P = preimages(*loop(0))
    for k in range(1, steps + 1):
        Qp = preimages(*loop(mp.mpf(k) / steps)); used = set(); newP = []
        for p in P:
            j = min((i for i in range(len(Qp)) if i not in used), key=lambda i: abs(Qp[i][0] - p[0]) + abs(Qp[i][1] - p[1]))
            used.add(j); newP.append(Qp[j])
        P = newP
    P0 = preimages(*loop(0))
    return P0, [min(range(len(P0)), key=lambda i: abs(P0[i][0] - p[0]) + abs(P0[i][1] - p[1])) for p in P]
def cycles(perm):
    seen, cyc = set(), []
    for i in range(len(perm)):
        if i in seen: continue
        c, j = [], i
        while j not in seen: seen.add(j); c.append(j); j = perm[j]
        cyc.append(c)
    return cyc
eps = mp.mpf('1e-3')
P0, perm = track(lambda s: (eps * mp.exp(2j * mp.pi * s), mp.mpf(5) / 3))
big = [i for i, p in enumerate(P0) if abs(p[0]) + abs(p[1]) > 10]
cyc = cycles(perm)
print('around C_1: sheets', [(mp.nstr(p[0], 5), mp.nstr(p[1], 5)) for p in P0])
print('  permutation', perm, ' cycles', cyc, ' missing sheets', big)
missing_cycles = sorted(len(c) for c in cyc if all(i in big for i in c))
print('  a^{(1)} =', missing_cycles)
check('e_1 = 4 missing sheets over C_1 with some index >= 2', len(big) == 4 and max(missing_cycles) >= 2 and sum(missing_cycles) == 4)
check('retained sheets over C_1 are fixed by the meridian', all(len(c) == 1 for c in cyc if any(i not in big for i in c)))
print('PART 3 SUMMARY:', sum(1 for _, c in RES if c), 'pass /', len(RES))
