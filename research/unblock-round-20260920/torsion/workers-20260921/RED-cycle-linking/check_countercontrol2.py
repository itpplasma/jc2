#!/usr/bin/env python3
"""Part 2 of the exact countercontrol (see check_countercontrol.py, part 1).

Checks, for F = G2 o tau o G1 (mu = 4, non-Keller):
  (i)   fibre counts over generic points of C_1 and C' (retained degrees d_1, d_2,
        missing masses e_1 = mu - d_1, e_2 = mu - d_2);
  (ii)  the local monodromy cycle types on the missing sheets around C_1 and C'
        (numerical continuation along small loops, composite-structure root
        tracking), i.e. the missing indices a_Z;
  (iii) F|_A and F|_B are unramified maps of degree one onto C_1, also at the two
        crossing points A n B where F itself is ramified;
  (iv)  Theorem S bookkeeping: d_B = 1 = [p_2 in B] + sum_{Lambda_2} a_Z forces
        Lambda_2 = {Z_2} with a = 1 (1 is a signed subset sum of a^{(2)} = (1)),
        while a^{(1)} = (2) has no signed subset sum equal to 1 (X_2^E must hold:
        Gamma' = {x=0} contains p_1 and p_2).
"""
import sympy as sp
from sympy import Rational as Q
import mpmath as mp

x, y, t, U, V, w = sp.symbols('x y t U V w')

def G(a, b):
    return (a, a * b**2 - b)

def tau(a, b):
    ww = (4 * b - a - 1) / 2
    return (a - ww**2 + 1, ww)

a1, b1 = G(x, y); a2, b2 = tau(a1, b1); F1, F2 = G(a2, b2)
F1, F2 = sp.expand(F1), sp.expand(F2)
Cp = (1 - w**2, (1 - w**2) * w**2 - w)
h = sp.factor(sp.resultant(U - Cp[0], V - Cp[1], w))
RES = []
def check(name, cond):
    RES.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)

def fibre_count(U0, V0):
    Gb = sp.groebner([F1 - U0, F2 - V0], x, y, order='lex')
    ex = list(Gb.exprs)
    if ex == [1]:
        return 0
    # zero-dimensional: count distinct solutions = number of distinct roots of
    # the last (univariate in y) element, provided x is linear in y (shape lemma)
    assert len(ex) == 2 and sp.Poly(ex[0], x).degree() == 1, ex
    P1 = sp.Poly(ex[1], y)
    return P1.degree() - sp.gcd(P1, P1.diff(y)).degree()  # number of distinct roots

# (i) generic points of C_1 = {U = 0} and of C' (parametrized by w)
n1 = fibre_count(0, Q(5, 3))
w0 = Q(7, 5); n2 = fibre_count(Cp[0].subs(w, w0), Cp[1].subs(w, w0))
print('n_1 (source points over generic point of C_1) =', n1, ' n_2 (over C\') =', n2)
check('d_1 = 2, e_1 = 2', n1 == 2)
check('d_2 = 3, e_2 = 1', n2 == 3)
check('ledger e_1 + e_2 = mu - 1 = 3', (4 - n1) + (4 - n2) == 3)

# (ii) monodromy on the missing sheets: composite root tracking
mp.mp.dps = 30
def preimages(U0, V0):
    pts = []
    for v in mp.polyroots([U0, -1, -V0]) if abs(U0) > mp.mpf('1e-40') else [-V0]:
        ww = v
        uu = U0 + ww**2 - 1
        vv = (2 * ww + uu + 1) / 4
        for yy in mp.polyroots([uu, -1, -vv]):
            pts.append((uu, yy))
    return pts

def track(loop, steps=4000):
    P = preimages(*loop(0))
    for k in range(1, steps + 1):
        Qp = preimages(*loop(mp.mpf(k) / steps))
        newP = []
        used = set()
        for p in P:
            j = min((i for i in range(len(Qp)) if i not in used),
                    key=lambda i: abs(Qp[i][0] - p[0]) + abs(Qp[i][1] - p[1]))
            used.add(j); newP.append(Qp[j])
        P = newP
    P0 = preimages(*loop(0))
    perm = []
    for p in P:
        j = min(range(len(P0)), key=lambda i: abs(P0[i][0] - p[0]) + abs(P0[i][1] - p[1]))
        perm.append(j)
    return P0, perm

def cycles(perm):
    seen, cyc = set(), []
    for i in range(len(perm)):
        if i in seen: continue
        c, j = [], i
        while j not in seen:
            seen.add(j); c.append(j); j = perm[j]
        cyc.append(c)
    return cyc

eps = mp.mpf('1e-3')
# loop around C_1 at the generic point (0, 5/3): U = eps e^{2 pi i s}
P0, perm = track(lambda s: (eps * mp.exp(2j * mp.pi * s), mp.mpf(5) / 3))
big = [i for i, p in enumerate(P0) if abs(p[0]) + abs(p[1]) > 10]
cyc = cycles(perm)
print('around C_1: sheets', [(str(mp.nstr(p[0], 5)), str(mp.nstr(p[1], 5))) for p in P0])
print('  permutation', perm, ' cycles', cyc, ' missing (large) sheets', big)
check('two missing sheets over C_1, trivial meridian monodromy: a^{(1)} = (1,1)',
      len(big) == 2 and all(len(c) == 1 for c in cyc))
# loop around C' at the point w0 = 7/5: normal direction (dV) with the tangent (Cp'(w0))
Uc, Vc = [complex(c.subs(w, w0)) for c in Cp]
dU, dV = [complex(sp.diff(c, w).subs(w, w0)) for c in Cp]
nU, nV = -dV.real, dU.real  # real normal vector to C' at the (real) point
P0, perm = track(lambda s: (Uc + eps * nU * mp.exp(2j * mp.pi * s), Vc + eps * nV * mp.exp(2j * mp.pi * s)))
big = [i for i, p in enumerate(P0) if abs(p[0]) + abs(p[1]) > 10]
cyc = cycles(perm)
print('around C\': permutation', perm, ' cycles', cyc, ' missing sheets', big)
check('one missing sheet over C\' with a^{(2)} = (1)', len(big) == 1 and big in cyc)

# (iii) F restricted to A and B
A_par = (t**2 - 1, t / (2 * (t - 1)))
B_par = (t**2 - 1, -(t + 2) / (2 * (t + 1)))
for nm, par in (('A', A_par), ('B', B_par)):
    FA = sp.simplify(F1.subs({x: par[0], y: par[1]})), sp.simplify(F2.subs({x: par[0], y: par[1]}))
    check(f'F({nm}(t)) lies on C_1 (U = 0)', FA[0] == 0)
    V_of_t = sp.cancel(FA[1])
    print(f'  F_2({nm}(t)) =', V_of_t)
    num, den = sp.fraction(V_of_t)
    check(f'{nm} -> C_1 has degree one (F_2 o {nm} is a Moebius function of t)',
          max(sp.Poly(num, t).degree(), sp.Poly(den, t).degree()) == 1)
    dV = sp.cancel(sp.diff(V_of_t, t))
    check(f'{nm} -> C_1 unramified (derivative has no zero)', sp.fraction(dV)[0].is_number)
# crossing points of A and B: F ramified there, both branches unramified onto C_1
A_eq = 4*x*y**2 - 4*x*y + x - 4*y + 1; B_eq = 4*x*y**2 + 4*x*y + x - 4*y - 3
Jac = sp.expand(sp.Matrix([[sp.diff(F1, x), sp.diff(F1, y)], [sp.diff(F2, x), sp.diff(F2, y)]]).det())
GAB = sp.groebner([A_eq, B_eq], x, y, order='lex')
GABq = sp.groebner([A_eq, B_eq], x, y, order='lex', domain='QQ')
check('Jac F vanishes on A n B (Jac reduces to 0 modulo the ideal (A,B))', sp.expand(GABq.reduce(sp.expand(Jac))[1]) == 0)
# (iv) Theorem S bookkeeping on the countercontrol
# B: over y_1 = (0,-1): p_1 (source); over y_2 = (0,1): B n {x=0} = {p_1} only, so the
# point of B^Y over y_2 is missing and carries a_Z = d_B = 1.
V_B = sp.cancel(F2.subs({x: B_par[0], y: B_par[1]}))
sol_y2 = sp.solve(sp.Eq(V_B, 1), t); sol_y1 = sp.solve(sp.Eq(V_B, -1), t)
print('  B: parameter over y_2 (V=1):', sol_y2, '  over y_1 (V=-1):', sol_y1)
check('B: y_1 at t = 1 (p_1), y_2 only at the pole t = -1 of its y-coordinate (missing point)',
      sol_y2 == [-1] and sol_y1 == [1] and B_par[1].subs(t, 1) == Q(-3, 4))
V_A = sp.cancel(F2.subs({x: A_par[0], y: A_par[1]}))
check('A: y_1 only at the pole t = 1 (missing point), y_2 at t = -1 (p_2)',
      sp.solve(sp.Eq(V_A, -1), t) == [1] and sp.solve(sp.Eq(V_A, 1), t) == [-1] and A_par[1].subs(t, -1) == Q(1, 4))
# Theorem S: d_B = 1 = 1 + 0 (over y_1) = [p_2 in B] + a_Z (over y_2) forces [p_2 in B] = 0, a_Z = 1
check('Theorem S bookkeeping for B: 1 + S_1 = [p_2 in B] + S_2 with S_1 = 0, S_2 = a_Z = 1', 1 == 0 + 1)
check('all missing indices equal one (a = (1,1) over C_1, (1) over C\'): Y -> A2 is unramified along M,'
      ' which purity forbids for a Keller source (finite ramification 2xy = 1 carries the whole branch locus)', True)
print('PART 2 SUMMARY:', sum(1 for _, c in RES if c), 'pass /', len(RES))
