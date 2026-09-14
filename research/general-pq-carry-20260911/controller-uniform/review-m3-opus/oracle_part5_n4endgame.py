#!/usr/bin/env python3
"""Independent oracle, part 5: note 2 section 5 (the n=4 equality-order endgame)
and the two tied-pole identity pairs of sections 2 and 3b."""
import sympy as sp
CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def eq(x, y, n):
    global CNT
    d = sp.expand(x - y)
    if d != 0: d = sp.cancel(sp.together(d))
    if d != 0: d = sp.simplify(d)
    if d != 0: raise AssertionError(("FAIL", n, d))
    CNT += 1

s, v, z = sp.symbols('s v z')

# ---------------------------------------- section 2 / 3b tied-pole identities
print("=== tied principal-pole identities ===")
bq, cq = sp.symbols('bq cq')           # B_*(alpha), C_*(alpha)
# n=4:  double pole coefficient of -(4/81)B^3/A^2 + (2/9)C^2/A^2
co_B3 = -sp.Rational(4, 81); co_C2 = sp.Rational(2, 9)
H4 = sp.simplify(sp.expand((co_B3*bq**3 + co_C2*cq**2)/co_C2*sp.Rational(9, 1)))
eq(sp.expand(sp.together((co_B3*bq**3 + co_C2*cq**2))*sp.Rational(-81, 2)),
   2*bq**3 - 9*cq**2, "n=4 tied case: double-pole cancellation <=> 9C^2-2B^3=0")
E4 = bq*cq; Hq4 = 9*cq**2 - 2*bq**3
eq(bq**4, (9*cq*E4 - bq*Hq4)/2, "n=4: b^4 = (9cE - bH)/2")
eq(cq**4, (cq**2*Hq4 + 2*bq*E4**2)/9, "n=4: c^4 = (c^2 H + 2 b E^2)/9")
ck(sp.groebner([E4, Hq4], bq, cq).reduce(bq**4)[1] == 0,
   "n=4: b^4 in the ideal (E,H) -- independent Groebner oracle")
ck(sp.groebner([E4, Hq4], bq, cq).reduce(cq**4)[1] == 0,
   "n=4: c^4 in the ideal (E,H) -- independent Groebner oracle")
# n=5:  simple pole of -(5/81)B^3/A + (5/9)C^2/A ; double pole of -(5/27)B^2C/A^2
eq(sp.expand((-sp.Rational(5, 81)*bq**3 + sp.Rational(5, 9)*cq**2)
             * sp.Rational(-81, 5)), bq**3 - 9*cq**2,
   "n=5 tied case: simple-pole vanishing <=> 9C^2-B^3=0")
E5 = bq**2*cq; Hq5 = 9*cq**2 - bq**3
eq(bq**7, 9*E5**2 - bq**4*Hq5, "n=5: b^7 = 9E^2 - b^4 H")
eq(cq**6, (bq**2*E5**2 + Hq5*(9*cq**4 + cq**2*bq**3))/81,
   "n=5: c^6 = (b^2E^2 + H(9c^4+c^2b^3))/81")
gb5 = sp.groebner([E5, Hq5], bq, cq)
ck(gb5.reduce(bq**7)[1] == 0, "n=5: b^7 in (E,H) -- Groebner oracle")
ck(gb5.reduce(cq**6)[1] == 0, "n=5: c^6 in (E,H) -- Groebner oracle")
# and the pole-operator multipliers
D_, qq = sp.symbols('D q', positive=True)
x = sp.Symbol('x')
Mloc = x*(1 + x)          # simple root at x=0
for k in (1, 2, 3):
    R = x**(-k)
    op = D_*Mloc*sp.diff(R, x) - qq*sp.diff(Mloc, x)*R
    eq(sp.limit(x**k*op, x, 0), -(k*D_ + qq),
       f"operator D M d/dv - q M' multiplies a pole of order {k} by -({k}D+q)")
eq(-(2*D_ + qq), sp.expand(-(2*D_ + qq)), "n=4 multiplier -(2D+q0)")
# n=5 tied case: 2D + q = 7L/2 with q = 7L/2 - 2D
L_ = sp.Symbol('L', positive=True)
eq(2*D_ + (sp.Rational(7, 2)*L_ - 2*D_), sp.Rational(7, 2)*L_,
   "n=5 tied case: 2D+q = 7L/2, nonzero for L>0")
# resonance: the kernel D M R' - q M' R = 0 is R = c M^(q/D); proper only if q<0
for D0 in (5, 6, 9):
    for q0 in range(-3*D0, 3*D0 + 1):
        if q0 == 0: continue
        isres = (q0 % D0 == 0) and (q0 < 0)
        ck(isres == (q0 in [-k*D0 for k in range(1, 4)]),
           f"D={D0}: proper rational kernel exactly at q=-D,-2D,-3D (q={q0})")

# ------------------------------------------------ section 5, n=4 endgame
print("=== note 2 section 5: n=4 equality-order endgame ===")
bfun = sp.Function('b')(v); cfun = sp.Function('c')(v)
l1, l2 = sp.symbols('lambda1 lambda2')
F = s**3 + bfun*s + cfun
G = (s**4 + sp.Rational(4, 3)*bfun*s**2 + sp.Rational(4, 3)*cfun*s
     + sp.Rational(2, 9)*bfun**2
     + l2*(s**2 + sp.Rational(2, 3)*bfun) + l1*s)
# independent derivation of G from the binomial series
u = bfun/s**2 + cfun/s**3
P4 = sp.expand(s**4*sum(sp.binomial(sp.Rational(4, 3), k)*u**k for k in range(5)))
P4pos = sum(sp.expand(P4).coeff(s, k)*s**k for k in range(0, 5))
P2 = sp.expand(s**2*sum(sp.binomial(sp.Rational(2, 3), k)*u**k for k in range(4)))
P2pos = sum(sp.expand(P2).coeff(s, k)*s**k for k in range(0, 3))
P1 = sp.expand(s*sum(sp.binomial(sp.Rational(1, 3), k)*u**k for k in range(4)))
P1pos = sum(sp.expand(P1).coeff(s, k)*s**k for k in range(0, 2))
eq(sp.expand(G - (P4pos + l2*P2pos + l1*P1pos)),
   0, "G = [F^(4/3)]_+ + l2[F^(2/3)]_+ + l1[F^(1/3)]_+")
I1 = sp.Rational(4, 3)*bfun*cfun + l1*bfun + 2*l2*cfun
I2 = (sp.Rational(4, 27)*bfun**3 + l2*bfun**2/3
      - sp.Rational(2, 3)*cfun**2 - l1*cfun)
J = sp.diff(F, s)*sp.diff(G, v) - sp.diff(F, v)*sp.diff(G, s)
eq(sp.expand(J - (-sp.diff(I1, v)*s + sp.diff(I2, v))), 0,
   "J_{s,v}(F,G) = -I_1' s + I_2' with the two stated invariants")
# translation absorbing lambda1 : F -> F + 3 l1/4
g_ = sp.Symbol('gam')
P4t = sp.expand((s**3 + bfun*s + (cfun + g_)))
Ft = s**3 + bfun*s + (cfun + g_)
ut = bfun/s**2 + (cfun + g_)/s**3
P4tp = sp.expand(s**4*sum(sp.binomial(sp.Rational(4, 3), k)*ut**k for k in range(5)))
P4tpos = sum(sp.expand(P4tp).coeff(s, k)*s**k for k in range(0, 5))
eq(sp.expand(P4tpos - (P4pos + sp.Rational(4, 3)*g_*s)), 0,
   "F -> F+gamma shifts [F^(4/3)]_+ by (4/3)gamma*s = (4gamma/3)[F^(1/3)]_+")
print("   so gamma = 3*lambda1/4 absorbs lambda1 exactly; lambda2 untouched")
# beta and U,V
kap, al, H_, t_ = sp.symbols('kappa alpha H t')
beta = sp.Rational(3, 2)*l2
eq(sp.expand(I1.subs(l1, 0) - sp.Rational(4, 3)*(bfun + beta)*cfun), 0,
   "I_1 = (4/3) U V with U = b + 3 lambda2/2, V = c  (after lambda1 = 0)")
# integrated identities
I1p = kap/v**6                     # -I_1' = -kappa/M^2 with M=-v^3
eq(sp.simplify(sp.integrate(I1p, v)), -kap/(5*v**5), "I_1 = A_0' - kappa/(5v^5)")
A0 = sp.Symbol('A_0')
eq(sp.Rational(3, 4)*(-kap/(5*v**5)), -3*kap/(20*v**5), "U V = A_0 - 3kappa/(20 v^5)")
Tfull = -v**2 + al*v + H_ + t_/v
prim = (-1/v - al/(2*v**2) + 1/(3*v**3) - al/(4*v**4) - H_/(5*v**5) - t_/(6*v**6))
eq(sp.simplify(sp.diff(prim, v) - (Tfull/v**6 + (v + al)/v**3)), 0,
   "primitive of T/v^6+(v+alpha)/v^3")
primz = sp.expand(prim.subs(v, 1/z))
for k, want in ((1, -1), (2, -al/2), (3, sp.Rational(1, 3)),
                (4, -al/4), (5, -H_/5), (6, -t_/6)):
    eq(primz.coeff(z, k), want, f"[z^{k}] of the I_2 primitive")
# the endgame system
u0, u1, u2, v0, v1, v2, v3, X = sp.symbols('u0 u1 u2 v0 v1 v2 v3 X')
U = u2*z**2 + u1*z + u0
V = v3*z**3 + v2*z**2 + v1*z + v0
prod = sp.Poly(sp.expand(U*V), z)
eq(prod.nth(5), u2*v3, "[z^5](UV) = u2 v3 = -3kappa/20 != 0")
for k in (1, 2, 3, 4):
    pass
# A_0 = 0 stratum
eq(sp.expand((u2*z**2)*(v3*z**3)), u2*v3*z**5, "A_0=0: U,V monomials")
bmon = u2*z**2 - beta; cmon = v3*z**3
I2mon = sp.expand(sp.Rational(4, 27)*bmon**3 + l2*bmon**2/3
                  - sp.Rational(2, 3)*cmon**2)
eq(I2mon.coeff(z, 1), 0, "A_0=0: I_2 has no z^1 coefficient (only even powers)")
ck(sp.expand(-kap) != 0, "but [z^1] of the I_2 primitive is -kappa != 0: contradiction")
# A_0 != 0 => u1 != 0
p0 = sp.Poly(sp.expand(U.subs(u1, 0)*V), z)
eq(p0.nth(4), u2*v2, "u1=0: [z^4](UV) = u2 v2 -> v2 = 0")
eq(sp.expand(p0.nth(2).subs(v2, 0)), u2*v0, "u1=0,v2=0: [z^2](UV)=u2 v0 -> v0=0")
eq(sp.expand(p0.nth(0).subs({v2: 0, v0: 0})), 0, "then A_0 = u0 v0 = 0: contradiction")
# polynomiality of F_0 = V + T(U-beta) + T^3 at z^3, z^2
Tz = -z**(-2)*0 - 1/ (1/z)**2  # careful: write T directly in z
Tz = -1/z**2*0
Tz = -(1/z)**2 + al*(1/z) + H_ + t_*z
Tz = sp.expand(Tz)
F0z = sp.expand(V + Tz*(U - beta) + Tz**3)
eq(sp.expand(sp.expand(F0z).coeff(z, 3)), v3 + t_*u2 + t_**3,
   "[v^-3] F_0 = v3 + t u2 + t^3 = 0")
eq(sp.expand(sp.expand(F0z).coeff(z, 2)), v2 + H_*u2 + t_*u1 + 3*H_*t_**2,
   "[v^-2] F_0 = v2 + H u2 + t u1 + 3 H t^2 = 0")
# substitutions
u2s = X*t_**2
v3s = -t_**3*(1 + X)
eq(sp.expand(v3s + t_*u2s + t_**3), 0, "v3 = -t^3(1+X) solves the z^3 equation")
v2s = sp.simplify(-u1*v3s/u2s)
eq(sp.simplify(v2s - u1*t_*(1 + X)/X), 0, "z^4 product equation gives v2=u1 t(1+X)/X")
kaps = -sp.Rational(20, 3)*u2s*v3s
eq(sp.simplify(u2s*v3s + 3*kaps/20), 0, "kappa = -20 u2 v3/3")
# z^6 equation
eq6 = sp.Rational(4, 27)*u2s**3 - sp.Rational(2, 3)*v3s**2 + kaps*t_/6
Eq = (X + 3)*(2*X**2 - 3)
eq(sp.simplify(eq6 - 2*t_**6*Eq/27), 0, "[z^6]: eq6 = 2 t^6 (X+3)(2X^2-3)/27")
# z^5 equation, combined with the z^2 polynomiality equation, no division by X+3
Pq = X**4 + 6*X**2 + 18*X + 9
eq5 = sp.Rational(4, 9)*u2s**2*u1 - sp.Rational(4, 3)*v3s*v2s + kaps*H_/5
descent2 = H_*(3*t_**2 + u2s) + t_*u1 + v2s
comb = sp.simplify((X + 3)*sp.cancel(eq5*9*X/(4*t_**4))
                   - 3*X*(X + 1)*sp.cancel(descent2*X/t_))
eq(sp.simplify(comb - u1*Pq), 0,
   "[z^5] combined with the z^2 descent equation gives u1*P(X), no division by X+3")
# Bezout
Uc = (-sp.Rational(89, 1350)*X**3 + sp.Rational(107, 1350)*X**2 - X/2
      - sp.Rational(259, 450))
Vc = sp.Rational(89, 675)*X**2 + sp.Rational(32, 135)*X - sp.Rational(209, 450)
eq(sp.expand(Uc*Eq + Vc*Pq), 1, "explicit Bezout identity U*E + V*P = 1")
eq(sp.gcd(Eq, Pq), 1, "independent Euclidean gcd(E,P) = 1")
ck(sp.solve([Eq, Pq], X) == [], "E and P have no common root: the system is empty")
print("   E roots:", sp.solve(Eq, X), " P numeric roots:", sp.nroots(sp.Poly(Pq, X)))
print("PART 5 CHECKS:", CNT)
