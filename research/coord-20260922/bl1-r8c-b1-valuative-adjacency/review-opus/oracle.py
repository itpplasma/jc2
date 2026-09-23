#!/usr/bin/env python3
"""Fresh-reviewer oracle for Theorem TD (independent code path: dict-of-exponents Laurent
polynomials, no sympy valuation helpers from check_td.py).
O1 a-values from the chart 2-form (not adjunction).  O2 edge infeasibility in closed form
(symbolic minimisation, all z).  O3 zero-count consequence 3z=2z'.  O4 formal toric chart
model: walk E1->E2->E3->N, first exit from T_lambda is N with F_*v_N=3v_c.  O5 graded control
exit via exact rational bisection.  Exit 0 iff all hold."""
import sys, random
from fractions import Fraction as Fr
import sympy as sp
bad = 0
def ok(c, m):
    global bad
    print(("PASS " if c else "FAIL ") + m)
    bad += (not c)
# ---------- O1: 2-form in the corner chart ----------
u, w = sp.symbols('u w')
A0 = sp.Function('A0')(u)
P = u**-2 * (A0 + u**7 * w**3); Q = u**-3
form = sp.simplify(sp.diff(P, u) * sp.diff(Q, w) - sp.diff(P, w) * sp.diff(Q, u))  # coeff of du^dw
print("dP^dQ = (%s) du^dw" % sp.factor(form))
ok(sp.simplify(form - 9 * u * w**2) == 0, "dP^dQ = 9 u w^2 du^dw, so a(al,be)=2al+3be")
a = lambda al, be: 2 * al + 3 * be
chain = {'Mbar': (0, 1), 'E1': (1, 0), 'E2': (1, -1), 'E3': (1, -2), 'N': (3, -7)}
av = {k: a(*v) for k, v in chain.items()}
print("a-values", av)
ok([av[k] for k in ['Mbar', 'E1', 'E2', 'E3', 'N']] == [3, 2, -1, -4, -15], "a=(3,2,-1,-4,-15)")
# self-intersections of the toric chain: v_{i-1}+v_{i+1} = k_i v_i
ks = []
names = ['Mbar', 'E1', 'E2', 'E3', 'N']
for i in (1, 2, 3):
    x0, x1, x2 = chain[names[i-1]], chain[names[i]], chain[names[i+1]]
    s = (x0[0] + x2[0], x0[1] + x2[1])
    k = s[0] // x1[0] if x1[0] else s[1] // x1[1]
    ks.append(k if (k * x1[0], k * x1[1]) == s else None)
ok(ks == [1, 2, 4], "toric chain self-intersections -1,-2,-4 for E1,E2,E3")
# ---------- O2: edge infeasibility, symbolic ----------
s, t, o = sp.symbols('s t o', nonnegative=True)
p1, z1, z2, z3 = 2, *sp.symbols('z1 z2 z3', nonnegative=True)
p2 = p1 + z1; p3 = 2*p2 - p1 + z2; pN = 4*p3 - p2 + z3
A = [2, -1, -4, -15]; p = [p1, p2, p3, pN]; zz = [z1, z2, z3]
# feasibility needs  L := (2/5)a(w) + s p_i + t (p_{i+1}-z_i) <= 0   (from w(P)=-2o<=UB, a=-5o)
for i in range(3):
    L = sp.expand(sp.Rational(2, 5) * (s*A[i] + t*A[i+1]) + s*p[i] + t*(p[i+1] - zz[i]))
    coeffs = sp.Poly(L, s, t).as_expr()
    cs = sp.Poly(L, s, t).coeffs()
    print("edge", i, "L =", sp.factor(L))
    allpos = all(sp.simplify(c).is_nonnegative for c in cs)
    ok(allpos, "edge %d: L is a nonneg-coefficient form in (s,t), all z>=0" % i)
Lst = sp.expand(sp.Rational(2, 5)*(t*A[3]) + t*(pN - z3))
ok(sp.expand(Lst.subs(t, 1) - (7*z1 + 4*z2)) == 0, "N-end: L(0,1)=7z1+4z2, zero only if z1=z2=0")
print("L at N (s=0,t=1):", sp.expand(Lst.subs(t, 1)), "; vertex exact: pN=2o=6 forces z=0")
# ---------- O3: zero counts ----------
w1, w2, w3 = sp.symbols('w1 w2 w3')   # z' variables
q2 = 3 + w1; q3 = 2*q2 - 3 + w2; qN = 4*q3 - q2 + w3
sol = sp.solve([3*p2 - 2*q2, 3*p3 - 2*q3, 3*pN - 2*qN], [w1, w2, w3], dict=True)[0]
print("z' solved:", sol)
ok(all(sp.simplify(3*zz[i] - 2*sol[v]) == 0 for i, v in enumerate([w1, w2, w3])), "3z_i=2z'_i")
# ---------- O4: formal toric model, T_lambda walk ----------
def val(poly, al, be):  # poly: {(i,j): coeff} in u^i w^j
    return min(al*i + be*j for (i, j), c in poly.items() if c != 0)
def mul(a_, b_):
    r = {}
    for (i, j), c in a_.items():
        for (k, l), d in b_.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + c*d
    return {k: v for k, v in r.items() if v != 0}
def add(a_, b_, sb=1):
    r = dict(a_)
    for k, v in b_.items():
        r[k] = r.get(k, 0) + sb*v
    return {k: v for k, v in r.items() if v != 0}
random.seed(7)
for trial in range(3):
    a0 = [Fr(random.randint(1, 9), random.randint(1, 9))] + [Fr(random.randint(-9, 9), 7) for _ in range(5)]
    Pp = {(k - 2, 0): c for k, c in enumerate(a0) if c}; Pp[(5, 3)] = Fr(1)
    Qp = {(-3, 0): Fr(1)}
    lam = a0[0]**3
    X = add(mul(mul(Pp, Pp), Pp), {k: lam*v for k, v in mul(Qp, Qp).items()}, -1)  # P^3-lam Q^2
    path = []
    for (A_, B_) in [((1, 0), (1, -1)), ((1, -1), (1, -2)), ((1, -2), (3, -7))]:
        for k in range(0, 97):
            tau = Fr(k, 96)
            path.append(((1-tau)*A_[0] + tau*B_[0], (1-tau)*A_[1] + tau*B_[1]))
    exitpt = None
    for (al, be) in path:
        ve = val(Pp, al, be) - val(Qp, al, be); vx = val(X, al, be) - 2*val(Qp, al, be)
        if not (ve > 0 and vx > 0):
            exitpt = (al, be); break
    vP, vQ = val(Pp, *exitpt), val(Qp, *exitpt)
    print("trial", trial, "first exit", exitpt, "w(P),w(Q)=", vP, vQ, "a=", a(*exitpt))
    ok(exitpt == (3, -7) and (vP, vQ) == (-6, -9) and a(*exitpt) == -15,
       "toric model exits T_lam exactly at N, over 3 v_c with a=-5*3 (the NQ(ii)-excluded case)")
# ---------- O5: graded control, rational bisection on (al,-1) ----------
f_ = {(0, 2): 1}; Q0 = {(0, 3): 1, (1, -1): Fr(3, 7)}   # (f-exp, u-exp)
H0 = add(mul(mul(f_, f_), f_), mul(Q0, Q0), -1)
inT = lambda al: (3*val(f_, al, -1) == 2*val(Q0, al, -1)) and val(H0, al, -1) > 3*val(f_, al, -1)
lo, hi = Fr(-8), Fr(0)
ok(inT(hi) and not inT(lo), "graded control: E2-analogue in T_1, (-8,-1) outside")
for _ in range(40):
    mid = (lo + hi) / 2
    if inT(mid): hi = mid
    else: lo = mid
print("graded control boundary between", float(lo), float(hi), "; inT(-4)=", inT(Fr(-4)))
ok(not inT(Fr(-4)) and inT(Fr(-4) + Fr(1, 10**6)) and val(f_, -4, -1) == -2 and val(Q0, -4, -1) == -3,
   "graded control exit at (-4,-1) with (w(P),w(Q))=(-2,-3), a=-5")

# ---------- O6: plane pair WITHOUT mate (E1-face falsifier, beta=0): P=t^2+u^3, Q=t^3, t=f(f^3u-l) ----------
# beta=0 bb2 chart: v_E1=(f,u)-monomial (-1,3), v_E2=(0,-1); corner E1nE2 = monomial segment (determinant check)
l = Fr(2, 3)
tc = {(4, 1): Fr(1), (1, 0): -l}                       # (f-exp, u-exp)
Pc = add(mul(tc, tc), {(0, 3): Fr(1)}); Qc = mul(mul(tc, tc), tc)
Hc = add(mul(mul(Pc, Pc), Pc), mul(Qc, Qc), -1)          # P^3 - 1*Q^2 (lambda=1 on E1)
# (a,t)-chart: f=a/t, u=t^4/a^5 unimodular; E1=(1,2), E2=(1,1) in (a,t) -> (f,u) weights
tofu = lambda al, be: (al - be, 4*be - 5*al)
ok(tofu(1, 2) == (-1, 3) and tofu(1, 1) == (0, -1) and (1*1 - 2*1) in (1, -1), "E1,E2 adjacent toric rays in (a,t)")
ex = None
for k in range(0, 1201):
    tau = Fr(k, 1200); al, be = -(1 - tau), 3 - 4*tau
    vP, vQ = val(Pc, al, be), val(Qc, al, be)
    ok_T = (vP - vQ > 0) and (val(Hc, al, be) - 2*vQ > 0)
    if k == 0: ok(ok_T, "anchor: F_*v_E1 in T_1 for the no-mate plane pair")
    ok(vP < 0, "Step1 w(P)<0 at tau=%s" % tau) if k % 300 == 0 else None
    if not ok_T: ex = (tau, al, be); break
tau, al, be = ex
print("no-mate control: first exit tau*=", tau, "weight", (al, be))
# normalise to coprime integer weight
import math
den = math.lcm(al.denominator, be.denominator); A_, B_ = int(al*den), int(be*den); g_ = math.gcd(A_, B_); A_, B_ = A_//g_, B_//g_
vP, vQ = val(Pc, A_, B_), val(Qc, A_, B_)
inP = {k: v for k, v in Pc.items() if A_*k[0] + B_*k[1] == vP}
inQ = {k: v for k, v in Qc.items() if A_*k[0] + B_*k[1] == vQ}
o_ = Fr(-vP, 2)
# J(P,Q) exact as dict: J = P_f Q_u - P_u Q_f
d = lambda p_, i: {((k[0]-1, k[1]) if i == 0 else (k[0], k[1]-1)): v*(k[i]) for k, v in p_.items() if k[i] != 0}
Jc = add(mul(d(Pc, 0), d(Qc, 1)), mul(d(Pc, 1), d(Qc, 0)), -1)
aw = A_ + B_; wJ = val(Jc, A_, B_)
print("coprime weight", (A_, B_), "w(P),w(Q)=", vP, vQ, "o=", o_, "a(w)=", aw, "w(J)=", wJ, "inP", inP, "inQ", inQ)
ok(3*vP == 2*vQ and len(inP) >= 2, "exit point: ratio 2:3 and in P^3/in Q^2 nonconstant => centre generic on E_c, F_*w=o v_c")
ok(aw == -5*o_ - wJ and aw != -5*o_, "(V) fails there only through ord_w J != 0 (no mate): a=-5o-w(J)")
ok(3*val(Pc, 0, -1) != 2*val(Qc, 0, -1), "no-mate control is non-proportional at E2 (TD(iii) fails without the mate)")

print("BAD:", bad); sys.exit(1 if bad else 0)
