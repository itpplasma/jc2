#!/usr/bin/env python3
"""Independent oracle, part 7b: the equation that forces E = 0.

N_1 = [w^5](A^2 T) = r^2 t_1 with t_1 = [w^-1]S, S = F^(4/3)+lambda2 F^(2/3).
A closed formula for t_1 is derived here, validated against the exact Laurent
computation at random numeric parameters and several numeric r, and then
evaluated at r=0:  t_1(0) = -(2/81) E  with
E = 18UZ+18VW+2W^3+18aWZ+27 lambda2 Z.  So N_1 = 0 forces E = 0, which is
what note 2 section 1 (= chart-system-m3-reduction P11) asserts.
"""
import sys, random, sympy as sp
sys.path.insert(0, '/home/ert/data/jc2-scratch/opus-review-m3')
from laurent import smul, sadd, sscale, frac_power

CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def eq(x, y, n):
    global CNT
    d = sp.cancel(sp.together(sp.expand(x - y)))
    if d != 0: raise AssertionError(("FAIL", n, d))
    CNT += 1
def pr(*a):
    print(*a); sys.stdout.flush()

r = sp.Symbol('r')
# --- closed formula for t_1 = [w^-1] ( F^(4/3) + lambda2 F^(2/3) ) -----------
W, K, U, Z, L, V, A2, A1, A0, lam = sp.symbols('W K U Z L V A2 A1 A0 lam')
brack = (K*L + r*W*V + r*Z*U + A2*(W*L + Z*K) + r*W*Z*A1 + W*Z*A2**2)
t1_closed = (sp.Rational(4, 9)*(-brack/r)
             - sp.Rational(4, 81)*(3*W**2*K + 2*W**3*A2)
             - sp.Rational(2, 3)*lam*Z)

# --- validate the closed formula against the exact Laurent computation ------
def check_formula(seed, rv):
    rnd = random.Random(seed)
    R = lambda: sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 5))
    Wv, Kv, Uv, Zv, Lv, Vv = (R() for _ in range(6))
    A2v, A1v, A0v, lamv = (R() for _ in range(4))
    A = {3: -rv, 2: A2v, 1: A1v, 0: A0v}
    B = {2: rv*Wv, 1: Kv, 0: Uv}
    C = {2: rv*Zv, 1: Lv, 0: Vv}
    LO = -4
    A2s = smul(A, A, LO); A4s = smul(smul(A2s, A, LO), A, LO)
    norm = {k: v/(-rv) for k, v in A.items()}
    inv2 = {k: v*(-rv)**-2 for k, v in frac_power(norm, 3, -2, LO - 16).items()}
    inv3 = {k: v*(-rv)**-3 for k, v in frac_power(norm, 3, -3, LO - 16).items()}
    u = sadd(smul(B, inv2, LO - 15), smul(C, inv3, LO - 15))
    o43 = {0: sp.S.One}; o23 = {0: sp.S.One}; up = {0: sp.S.One}
    for k in range(1, 7):
        up = smul(up, u, LO - 15)
        if not up: break
        o43 = sadd(o43, sscale(up, sp.binomial(sp.Rational(4, 3), k)))
        o23 = sadd(o23, sscale(up, sp.binomial(sp.Rational(2, 3), k)))
    S = sadd(smul(A4s, o43, LO), sscale(smul(A2s, o23, LO), lamv))
    got = S.get(-1, sp.S.Zero)
    want = t1_closed.subs({W: Wv, K: Kv, U: Uv, Z: Zv, L: Lv, V: Vv,
                           A2: A2v, A1: A1v, A0: A0v, lam: lamv, r: rv})
    return sp.Rational(got - want)

for seed in range(20, 26):
    for rv in (sp.Rational(1), sp.Rational(2), sp.Rational(-3, 2),
               sp.Rational(5, 3)):
        ck(check_formula(seed, rv) == 0,
           f"closed formula for t_1 matches the exact Laurent value "
           f"(seed {seed}, r={rv})")
pr("   closed formula for t_1 = [w^-1](F^(4/3)+lambda2 F^(2/3)) validated on "
   "24 random exact instances")

# --- substitute the descended digits and take r -> 0 ------------------------
a = sp.Symbol('a')
Wf, Yf, Uf, Zf, Xf, Vf = (sp.Function(s)(r) for s in ('Wf Yf Uf Zf Xf Vf'.split()))
A2f = 3*r**2 + a*r - 1          # literal chart; A2(0) = -1 in both charts
A1f = sp.Function('A1f')(r)
sub = {W: Wf, Z: Zf, U: Uf, V: Vf, A2: A2f, A1: A1f,
       K: r*Yf - A2f*Wf, L: r*Xf - A2f*Zf}
t1_sub = sp.cancel(sp.together(t1_closed.subs(sub)))
num, den = sp.fraction(t1_sub)
ck(sp.Poly(den, r).degree() == 0,
   f"after K=rY-A2 W, L=rX-A2 Z the r-pole of t_1 cancels (den={den})")
t1_pol = sp.expand(num/sp.Poly(den, r).LC())
W0, Z0, U0, V0, a0, l0 = sp.symbols('W0 Z0 U0 V0 a lam2')
lim0 = t1_pol.subs(r, 0)
lim0 = sp.expand(lim0.subs({Wf.subs(r, 0): W0, Zf.subs(r, 0): Z0,
                            Uf.subs(r, 0): U0, Vf.subs(r, 0): V0,
                            A1f.subs(r, 0): a0, lam: l0, a: a0}))
E = 18*U0*Z0 + 18*V0*W0 + 2*W0**3 + 18*a0*W0*Z0 + 27*l0*Z0
pr("   t_1(0) =", sp.factor(lim0))
eq(lim0, -sp.Rational(2, 81)*E,
   "t_1(0) = -(2/81) E, so N_1 = r^2 t_1 = 0 forces E = 0")
pr("   => 'the first numerator equation forces E=0' is CORRECT: it is the "
   "r^2 coefficient of N_1 (equivalently t_1(0)), not N_1(0) itself, which "
   "vanishes identically.")
pr(f"PART 7b CHECKS: {CNT}")
