#!/usr/bin/env python3
"""Independent oracle, part 5b: the (3,4) collapsed endgame built FROM SCRATCH
and decided by Groebner bases, without using any expression from the notes'
checkers.

Setting (note 2 sections 4-5, all of it re-derived here):
   M = -v^3,  w = v + alpha,  F = s^3 + b s + c  over C(v),
   G = [F^(4/3)]_+ + lambda2 [F^(2/3)]_+          (lambda1 translated away),
   J_{s,v}(F,G) = -kappa s/v^6 + kappa(T/v^6 + (v+alpha)/v^3),
   T = -v^2 + alpha v + H + t/v,
   b = U - 3 lambda2/2,  c = V,  U,V polynomial in z=1/v of degrees 2,3,
   F_0 = V + T(U - 3 lambda2/2) + T^3 polynomial in v.
Unknowns: u0,u1,u2,v0,v1,v2,v3,H,alpha,t,kappa,lambda2.
"""
import sys, sympy as sp
CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def eq(x, y, n):
    global CNT
    d = sp.expand(x - y)
    if d != 0: d = sp.cancel(sp.together(d))
    if d != 0: raise AssertionError(("FAIL", n, d))
    CNT += 1
def pr(*a):
    print(*a); sys.stdout.flush()

s, v, z = sp.symbols('s v z')
u0, u1, u2, v0, v1, v2, v3 = sp.symbols('u0 u1 u2 v0 v1 v2 v3')
H, al, t, kap, lam, A0p, A1p = sp.symbols('H alpha t kappa lam A0p A1p')
eta = sp.Symbol('eta')            # saturation variable for kappa != 0
xi = sp.Symbol('xi')              # saturation variable for t != 0

beta = sp.Rational(3, 2)*lam
U = u2*z**2 + u1*z + u0
V = v3*z**3 + v2*z**2 + v1*z + v0
bb = U - beta
cc = V
T = -z**(-2) + al*z**(-1) + H + t*z

# --- 1. the two exact invariants, re-derived from G by binomial expansion ----
uu = bb/s**2 + cc/s**3
P4 = sp.expand(s**4*sum(sp.binomial(sp.Rational(4, 3), k)*uu**k for k in range(5)))
P2 = sp.expand(s**2*sum(sp.binomial(sp.Rational(2, 3), k)*uu**k for k in range(4)))
P4p = sum(sp.expand(P4).coeff(s, k)*s**k for k in range(0, 5))
P2p = sum(sp.expand(P2).coeff(s, k)*s**k for k in range(0, 3))
G = sp.expand(P4p + lam*P2p)
F = s**3 + bb*s + cc
# J_{s,v}: v-derivatives, so convert z-derivatives:  d/dv = -z^2 d/dz
def dv(expr):
    return sp.expand(-z**2*sp.diff(expr, z))
J = sp.expand(sp.diff(F, s)*dv(G) - dv(F)*sp.diff(G, s))
I1 = sp.Rational(4, 3)*bb*cc + 2*lam*cc
I2 = sp.Rational(4, 27)*bb**3 + lam*bb**2/3 - sp.Rational(2, 3)*cc**2
eq(sp.expand(J - (-dv(I1)*s + dv(I2))), 0,
   "J_{s,v}(F,G) = -I_1' s + I_2' re-derived from the binomial projections")
eq(sp.expand(I1 - sp.Rational(4, 3)*U*V), 0, "I_1 = (4/3) U V")

# --- 2. the prescribed source, integrated -----------------------------------
# -I_1' = -kappa/v^6  =>  I_1 = A0p - kappa/(5 v^5) = A0p - kappa z^5/5
eqs = []
I1_target = A0p - kap*z**5/5
UVpoly = sp.Poly(sp.expand(U*V), z)
for k in range(1, 6):
    eqs.append(sp.expand(sp.Rational(3, 4)*(UVpoly.nth(k)*sp.Integer(4)/3)
                         - sp.expand(I1_target).coeff(z, k)))
eqs = [sp.expand(UVpoly.nth(k)*sp.Rational(4, 3) - sp.expand(I1_target).coeff(z, k))
       for k in range(1, 6)]
eq(sp.expand(eqs[4]), sp.expand(sp.Rational(4, 3)*u2*v3 + kap/5),
   "the z^5 equation is (4/3) u2 v3 = -kappa/5, i.e. u2 v3 = -3 kappa/20")
# I_2' = kappa(T/v^6 + (v+alpha)/v^3); primitive verified independently
prim = (-z - al*z**2/2 + z**3/3 - al*z**4/4 - H*z**5/5 - t*z**6/6)
chk = sp.expand(dv(prim) - (sp.expand(T*z**6) + (1/z + al)*z**3))
eq(sp.cancel(sp.together(chk)), 0, "primitive of T/v^6 + (v+alpha)/v^3")
I2poly = sp.Poly(sp.expand(I2), z)
for k in range(1, 7):
    eqs.append(sp.expand(I2poly.nth(k) - kap*sp.expand(prim).coeff(z, k)))
# --- 3. polynomiality of F_0 -------------------------------------------------
F0 = sp.expand(V + T*bb + T**3)
F0p = sp.Poly(sp.expand(sp.expand(F0*z**6)), z)      # clear z^-6
for k in range(1, 4):
    eqs.append(sp.expand(sp.expand(F0).coeff(z, k)))
eqs = [sp.expand(x) for x in eqs if sp.expand(x) != 0]
pr(f"   system: {len(eqs)} equations in 12 unknowns "
   f"(u0..u2, v0..v3, H, alpha, t, kappa, lambda2) + 2 integration constants")
for i, x in enumerate(eqs):
    pr(f"     e{i}: {x}")

VARS = [u0, u1, u2, v0, v1, v2, v3, H, al, t, kap, lam, A0p, A1p]
# --- 4. emptiness with kappa != 0 -------------------------------------------
pr("   Groebner basis with the saturation eta*kappa - 1:")
gb = sp.groebner(eqs + [eta*kap - 1], *( [eta] + VARS ), order='grevlex')
pr("     basis:", list(gb.exprs)[:6], "..." if len(gb.exprs) > 6 else "")
empty_kappa = (list(gb.exprs) == [sp.Integer(1)] or
               sp.Integer(1) in list(gb.exprs))
pr(f"     is the unit ideal (no solution with kappa != 0)?  {empty_kappa}")
# --- 5. emptiness with kappa != 0 and t != 0 --------------------------------
gb2 = sp.groebner(eqs + [eta*kap - 1, xi*t - 1], *([eta, xi] + VARS),
                  order='grevlex')
empty_both = sp.Integer(1) in list(gb2.exprs)
pr(f"     with also t != 0: unit ideal?  {empty_both}")
ck(empty_both, "the (3,4) collapsed endgame system is EMPTY for kappa!=0, t!=0")
if empty_kappa:
    pr("     NOTE: emptiness already holds without assuming t != 0")
else:
    pr("     NOTE: t != 0 (section 4's simple-pole conclusion) IS needed; "
       "solutions with t = 0 exist in this reduced system")
    sol = sp.solve(eqs + [t], VARS, dict=True)
    pr("     t=0 solutions:", sol[:3])
# --- 6. the note's own route, re-derived: X = u2/t^2, E and P ---------------
X = sp.Symbol('X')
sub = {u2: X*t**2, v3: -t**3*(1 + X), kap: -sp.Rational(20, 3)*(X*t**2)*(-t**3*(1 + X))}
e_z6 = sp.expand(I2poly.nth(6) - kap*sp.expand(prim).coeff(z, 6)).subs(sub)
Eq = (X + 3)*(2*X**2 - 3)
eq(sp.cancel(sp.together(sp.expand(e_z6))), sp.expand(2*t**6*Eq/27),
   "the z^6 equation reduces to a nonzero multiple of E(X)=(X+3)(2X^2-3)")
Pq = X**4 + 6*X**2 + 18*X + 9
Uc = (-sp.Rational(89, 1350)*X**3 + sp.Rational(107, 1350)*X**2 - X/2
      - sp.Rational(259, 450))
Vc = sp.Rational(89, 675)*X**2 + sp.Rational(32, 135)*X - sp.Rational(209, 450)
eq(sp.expand(Uc*Eq + Vc*Pq), 1, "the note's explicit Bezout identity")
# the z^5 equation combined with the [v^-2] polynomiality equation gives u1*P(X)
u1s, ts, Hs = u1, t, H
v2s = sp.cancel(u1*ts*(1 + X)/X)
e_z5 = sp.expand(I2poly.nth(5) - kap*sp.expand(prim).coeff(z, 5)).subs(
    {u2: X*t**2, v3: -t**3*(1 + X), v2: v2s,
     kap: -sp.Rational(20, 3)*(X*t**2)*(-t**3*(1 + X))})
desc2 = sp.expand(eqs[12].subs({u2: X*t**2, v2: v2s}))
comb = sp.simplify((X + 3)*sp.cancel(e_z5*9*X/(4*t**4))
                   - 3*X*(X + 1)*sp.cancel(desc2*X/t))
pr("   z^5 combination / (u1) =", sp.factor(sp.cancel(comb/u1)))
eq(sp.cancel(sp.together(comb - u1*Pq)), 0,
   "the z^5 equation with the [v^-2] descent equation gives exactly u1*P(X)")

eq(sp.gcd(Eq, Pq), 1, "independent Euclidean gcd(E,P)=1")
pr(f"PART 5b CHECKS: {CNT}")
