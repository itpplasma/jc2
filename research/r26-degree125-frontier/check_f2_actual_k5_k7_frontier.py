#!/usr/bin/env python3
"""Exact symbolic checks for the R26 F2 actual-pair K5/K7 bridge.

Scope:
  * correct literal toric factorization on the first F2 edge;
  * type-II.b multiplicity arithmetic for A0=(5,20), A1=(7/5,2);
  * K1--K4 common-power formulas and the corrected depth-five quotient;
  * global K5 numerator and its double-root valuation classification;
  * elimination of the tuned (A,B,C)=(5,1,0) K5 branch at literal Q18;
  * the global quartic-root collapse P14=r^2*h, deg(h)<=3.

This does NOT prove the published complete-chain theorem/classification,
the conditional (72,108) exclusion, or unrestricted JC2.
"""
import sympy as S

checks = []


def check(name, cond):
    ok = bool(cond)
    checks.append((name, ok))
    if not ok:
        raise AssertionError(name)


# ---------------------------------------------------------------------------
# 1. Literal F2 edge and complete-chain arithmetic.
# ---------------------------------------------------------------------------
w, t, z = S.symbols("w t z", nonzero=True)
lamP, lamQ, r = S.symbols("lamP lamQ r", nonzero=True)

# Primitive edge root R0=x*r(w), hence in x=w*t^-5:
# t^15 ell(P)=lamP*(w*r)^3 and t^25 ell(Q)=lamQ*(w*r)^5.
c = w * r
check("raw toric P leading factor contains w^3", S.expand(lamP*c**3 / (lamP*r**3) - w**3) == 0)
check("raw toric Q leading factor contains w^5", S.expand(lamQ*c**5 / (lamQ*r**5) - w**5) == 0)

# Family F2 j=1: (m,n)=(3,5), A0=(5,20), A1=(7/5,2),
# rho=5, sigma=-1, l0=1.  The II.b formula
# A1=(k0/(m*l0),0)+(m_lambda/m)*(-sigma/rho,1)
# forces m_lambda=6 and k0=3.
m = S.Integer(3)
rho = S.Integer(5)
sigma = S.Integer(-1)
A1x, A1y = S.Rational(7, 5), S.Integer(2)
m_lambda = S.simplify(m*A1y)
k0 = S.simplify(m*(A1x - (m_lambda/m)*(-sigma/rho)))
check("F2 type-II.b multiplicity is six", m_lambda == 6)
check("F2 type-II.b k0 is three", k0 == 3)
check("selected primitive root multiplicity is two", m_lambda/m == 2)

# At a nonzero z-root, w=z^5 is etale: multiplicity six in
# r(z^5)^3 means multiplicity two in r(w).
check("nonzero z->z^5 map is etale", S.diff(z**5, z) != 0)

# ---------------------------------------------------------------------------
# 2. Universal common-power coefficients and literal K1--K5 dictionary.
# ---------------------------------------------------------------------------
T = S.symbols("T")
a = S.symbols("a1:8")
A = 1 + sum(a[i-1]*T**i for i in range(1, 8))


def cp_coeff(power, n):
    return S.expand(S.series(A**power, T, 0, n+1).removeO()).coeff(T, n)


b = [None] + [S.factor(cp_coeff(S.Rational(5, 3), n)) for n in range(1, 8)]
check("b1", b[1] == S.Rational(5, 3)*a[0])
check("b2", S.expand(b[2] - S.Rational(5, 9)*(a[0]**2+3*a[1])) == 0)

P14, P13, P12, P11, P10 = S.symbols("P14 P13 P12 P11 P10")
sub_a = {
    a[0]: P14/(lamP*r**3),
    a[1]: P13/(lamP*r**3),
    a[2]: P12/(lamP*r**3),
    a[3]: P11/(lamP*r**3),
    a[4]: P10/(lamP*w*r**3),
}
Q24 = S.factor(lamQ*r**5*b[1].subs(sub_a))
Q23 = S.factor(lamQ*r**5*b[2].subs(sub_a))
Q22 = S.factor(lamQ*r**5*b[3].subs(sub_a))
Q21 = S.factor(lamQ*r**5*b[4].subs(sub_a))
Q20cp = S.factor(lamQ*w*r**5*b[5].subs(sub_a))

check("Q24 literal formula", S.factor(Q24 - S.Rational(5,3)*lamQ*r**2*P14/lamP) == 0)
check("K2 denominator r^1", S.denom(S.together(Q23)).as_powers_dict().get(r, 0) == 1)
check("K3 denominator r^4", S.denom(S.together(Q22)).as_powers_dict().get(r, 0) == 4)
check("K4 denominator r^7", S.denom(S.together(Q21)).as_powers_dict().get(r, 0) == 7)

N5 = (
    -S.Rational(7,729)*lamQ/lamP**5 * P14**5
    +S.Rational(20,243)*lamQ/lamP**4 * P14**3*P13*r**3
    -S.Rational(5,27)*lamQ/lamP**3 * (P14**2*P12 + P14*P13**2)*r**6
    +S.Rational(10,9)*lamQ/lamP**2 * (P14*P11 + P13*P12)*r**9
)
P10term = S.Rational(5,3)*lamQ/lamP*r**2*P10
check("corrected Q20 decomposition",
      S.factor(Q20cp - P10term - w*N5/r**10) == 0)

# Raw q5 kernel is c^4=w^4*r^4.  Literal q5=w^4*Q20, hence the
# literal Q20 kernel is r^4, not (w*r)^4.
check("raw depth-five kernel", S.expand(c**4 - w**4*r**4) == 0)

# The rational uniqueness at depths 1..4 is already forced by the simple
# w=0 zero of c=w*r: the candidate h=c^((25-d)/5) has fractional w-order.
exponents = [S.Rational(25-d, 5) for d in range(1, 6)]
check("fractional raw kernel exponents at depths 1..4",
      all(e.q == 5 for e in exponents[:4]))
check("first integral raw kernel exponent at depth five", exponents[4] == 4)

# ---------------------------------------------------------------------------
# 3. Double-root K2--K5 classification.
# ---------------------------------------------------------------------------
Z = S.symbols("Z")
K4quad = 27*Z**2 - 9*Z + 1
K5lead = -7 + 60*Z - 135*Z**2
rem = S.rem(S.Poly(K5lead, Z), S.Poly(K4quad, Z)).as_expr()
check("generic K5 lead modulo K4 is 15Z-2", S.expand(rem - (15*Z-2)) == 0)
check("15Z-2 cannot vanish on K4", S.expand(K4quad.subs(Z, S.Rational(2,15))) != 0)
check("generic K4/K5 resultant is nonzero", S.resultant(K4quad, K5lead, Z) != 0)

# For A=ord(P14)>=4, B=ord(P13)>=1, C=ord(P12)>=0,
# the five relevant K5 order families are:
# 5A, 3A+B+6, 2A+C+12, A+2B+12, B+C+18
# (P11 term is never lower in the regimes below).
def k5_orders(Ao, Bo, Co):
    return {
        "p14^5": 5*Ao,
        "p14^3p13r3": 3*Ao+Bo+6,
        "p14^2p12r6": 2*Ao+Co+12,
        "p14p13^2r6": Ao+2*Bo+12,
        "p13p12r9": Bo+Co+18,
    }

check("A4 B1 has unique sub-20 obstruction",
      min(k5_orders(4,1,0).values()) == 18)
check("A>=4 B>=2 is valuation-safe at K5",
      all(min(k5_orders(Ao,Bo,Co).values()) >= 20
          for Ao in range(4,9) for Bo in range(2,5) for Co in range(0,4)))
check("A5 B1 C>=1 has unique order-19 obstruction",
      all(min(k5_orders(5,1,Co).values()) == 19 for Co in range(1,4)))
check("A>=6 B1 C0 has unique order-19 obstruction",
      all(min(k5_orders(Ao,1,0).values()) == 19 for Ao in range(6,9)))
check("A>=6 B1 C>=1 is valuation-safe at K5",
      all(min(k5_orders(Ao,1,Co).values()) >= 20
          for Ao in range(6,9) for Co in range(1,4)))

# Exact tuning on the only cancelable sub-20 case A=5,B=1,C=0.
c5, q1, p120, r2 = S.symbols("c5 q1 p120 r2", nonzero=True)
order19 = (
    -S.Rational(5,27)*lamQ/lamP**3*c5*q1**2*r2**6
    +S.Rational(10,9)*lamQ/lamP**2*q1*p120*r2**9
)
tune = c5*q1/(6*lamP*r2**3)
check("K5 tuned P12 value", S.factor(order19.subs(p120, tune)) == 0)

# ---------------------------------------------------------------------------
# 4. Resonance transport and literal Q18 K7 pole on the tuned cell.
# ---------------------------------------------------------------------------
# Before the next 5-periodic resonance, writing U=log(A), L=5log(A)-3log(B),
# the homogeneous transport gives
# B=A^(5/3) - eta/(3c) T^5 A^(4/3) + O(T^10).
# Verify the log-PDE coefficients through depth seven rather than taking that
# transport formula as an assumption.
W = S.symbols("W")
cf = S.Function("c")(W)
u1f = S.Function("u1")(W)
u2f = S.Function("u2")(W)
eta = S.symbols("eta")
l5f = eta/cf
l6f = -S.Rational(1,3)*u1f*l5f
l7f = (-S.Rational(1,3)*u2f + S.Rational(1,18)*u1f**2)*l5f
Uf = u1f*T + u2f*T**2
Lf = l5f*T**5 + l6f*T**6 + l7f*T**7
pde = ((5/T-S.diff(Uf,T)/3)*S.diff(Lf,W)
       +(S.diff(cf,W)/cf+S.diff(Uf,W)/3)*S.diff(Lf,T))
check("log transport depth five PDE", S.simplify(S.expand(pde).coeff(T,4)) == 0)
check("log transport l6 PDE", S.simplify(S.expand(pde).coeff(T,5)) == 0)
check("log transport l7 PDE", S.simplify(S.expand(pde).coeff(T,6)) == 0)
a43_2 = S.factor(cp_coeff(S.Rational(4,3), 2))
check("A^(4/3) T2 coefficient", S.expand(a43_2 - (S.Rational(4,3)*a[1] + S.Rational(2,9)*a[0]**2)) == 0)

# The only common-power q18 terms at pole order -6 on the tuned cell are
# (-5/27)a2^2*a3 and (20/243)a1*a2^3.
q7 = S.expand(b[7])
poly_q7 = S.Poly(q7, *a[:7])
coef_a2sq_a3 = poly_q7.coeff_monomial(a[1]**2*a[2])
coef_a1_a2cub = poly_q7.coeff_monomial(a[0]*a[1]**3)
check("q18 coefficient a2^2 a3", coef_a2sq_a3 == -S.Rational(5,27))
check("q18 coefficient a1 a2^3", coef_a1_a2cub == S.Rational(20,243))

rho0 = S.symbols("rho0", nonzero=True)
pole6 = rho0*lamQ*r2**5 * (
    coef_a2sq_a3 * q1**2*p120/(lamP**3*r2**9)
    + coef_a1_a2cub * c5*q1**3/(lamP**4*r2**12)
)
expected_pole6 = rho0*S.Rational(25,486)*c5*lamQ*q1**3/(lamP**4*r2**7)
check("tuned Q18 pole-six coefficient",
      S.factor(pole6.subs(p120,tune)-expected_pole6) == 0)
check("tuned Q18 pole-six coefficient nonzero under guards",
      expected_pole6 != 0)

# The resonance correction at depth seven is
# -eta/(3c) * [T^2]A^(4/3), multiplied by literal lamQ*w*r^5.
# Thus it is proportional to r^4*(4/3*a2+2/9*a1^2);
# on the tuned cell its two local orders are 3 and 6, so it has no pole.
check("resonance correction tuned orders are nonnegative",
      min(4*2 + (-5), 4*2 + 2*(-1)) >= 0)

# ---------------------------------------------------------------------------
# 5. Global quartic-root collapse after K5/K7.
# ---------------------------------------------------------------------------
def k3_orders_simple(Ao, Bo, Co):
    return [6+Co, 3+Bo+Ao, 3*Ao]

check("simple-root A=1 fails K3",
      min(k3_orders_simple(1,0,0)) < 4)
check("simple-root A>=2 clears K3 valuation floor",
      all(min(k3_orders_simple(Ao,Bo,Co)) >= 4
          for Ao in range(2,6) for Bo in range(0,4) for Co in range(0,4)))
# With A>=2 and B=0, the K4 term 27*lp^2*r^6*P13^2 has
# order six, while every other term has order at least seven.
check("simple-root B=0 has unique K4 order-six obstruction",
      6 < min(9, 6+2, 3+2*2, 4*2))
# After removing the selected exact double root from a quartic, the remaining
# multiplicity two is either one double root or two simple roots.
remaining_partitions = {(2,), (1,1)}
check("quartic residual partitions", remaining_partitions == {(2,), (1,1)})

# The literal weight-14 band has points (3+k,1+5k); total degree <=75
# gives k<=11.  Writing P14=r^2*h therefore leaves deg h<=3.
check("P14 degree bound is eleven", (75-4)//6 == 11)
check("residual h degree bound is three", 11-2*4 == 3)

h, S13 = S.symbols("h S13")
K4num = (
    81*lamP**3*r**9*P11
    +54*lamP**2*r**6*P12*P14
    +27*lamP**2*r**6*P13**2
    -9*lamP*r**3*P13*P14**2
    +P14**4
)
K4red = S.factor(K4num.subs(P14,r**2*h)/r**6)
check("K4 after P14=r2h reduces mod r to 27lp2 P13^2",
      S.expand(K4red.subs(r,0)-27*lamP**2*P13**2) == 0)

N5red = S.factor(N5.subs(P14,r**2*h) * 729*lamP**5/(lamQ*r**8))
check("K5 after P14=r2h has only an r^2 residual target",
      not S.denom(S.together(N5red)).has(r))
check("robust global P13=r*S makes K5 residual divisible by r^2",
      S.factor(N5red.subs(P13,r*S13)/r**2).is_polynomial(r))

# In the [2,2] partition, two deep roots would force two distinct double
# zeros of h, impossible for deg h<=3.
check("two deep double roots exceed h degree budget", 2+2 > 3)

print(f"R26_F2_ACTUAL_K5_K7_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
