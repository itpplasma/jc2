#!/usr/bin/env sage
# Exceptional parameter set S of the s = 5 family  q_lam = t^10 + 10t^7 + 30t^4 + 20t + lam(t^6 + 6t^3) + (6lam - 20)t^2,
# p = t^4 + 4t: outside S the projective curve C_lam u L_inf has constant singularity profile
# (7 ordinary nodes at distinct points, one A_2 at t = -1, no other bad point, infinity multiplicity
# sequence [6,4,2^7,1,1]).  Exact over Q[lam].  Over-approximation of S is harmless (C \ S connected).
# Worker SI-crossed-corridor, 21 Sep 2026.  Evidence only (computation).
from sage.all import *
Rl = PolynomialRing(QQ, 'lam'); lam = Rl.gen()
Rt = PolynomialRing(Rl, 't'); t = Rt.gen()
p = t**4 + 4*t
q = t**10 + 10*t**7 + 30*t**4 + 20*t + lam*(t**6 + 6*t**3) + (6*lam - 20)*t**2
T2 = PolynomialRing(Rl, ['t1', 't2']); t1, t2 = T2.gens()
P1 = T2((p(t1) - p(t2)) // (t1 - t2)); P2 = T2((q(t1) - q(t2)) // (t1 - t2))
conds = {}
# (a) infinity type: coefficient of x^{-1/4} in the sheet expansion is 40 - 12 lam (worker derivation);
#     independent check: the Laurent tail of q - (p^{5/2} + lam p^{3/2} + (6lam-20) p^{1/2}) at t = infinity
Ls = LaurentSeriesRing(Rl, 'u', default_prec=30); u = Ls.gen()
pu = u**-4 + 4*u**-1
def frac_pow(k2):   # p^{k2/2} = u^{-2 k2} (1 + 4u^3)^{k2/2}
    return u**(-2*k2) * (1 + 4*u**3)**(QQ(k2)/2)
qu = sum(Rl(c) * u**(-k) for k, c in enumerate(q.list()))
tail = qu - (frac_pow(5) + lam*frac_pow(3) + (6*lam - 20)*frac_pow(1))
print("tail of q - (p^5/2 + lam p^3/2 + (6lam-20) p^1/2) at infinity:", tail.truncate(3))
conds['infinity x^-1/4 coefficient'] = Rl(tail[1])
# (b) A_2 at t = -1: q'(-1) = 0 identically? and q'''(-1) + 2 q''(-1) != 0
dq = q.derivative(); print("q'(-1) =", dq(-1))
conds["A2 nondegeneracy q3(-1)+2q2(-1)"] = Rl(dq.derivative().derivative()(-1) + 2*dq.derivative()(-1))
# (c) no other bad point: resultant of q' with t^2 - t + 1 (roots -zeta, -zeta^2)
conds["other bad points Res(dq, t^2-t+1)"] = Rl(dq.resultant(t**2 - t + 1))
# (d) finite double points: Res_{t2}(P1, P2) in Q[lam][t1]; strip the diagonal factor (t1+1)^k; then
#     squarefree in t1 (no node collision, no triple point, no parameter shared), nonvanishing at t1=-1
#     (no node through the cusp), constant degree (no node escaping to infinity)
Rt1 = PolynomialRing(Rl, 't1'); T1 = Rt1.gen()
res = P1.resultant(P2, t2)
res = Rt1(res.univariate_polynomial() if res.parent() is not Rt1 else res)
print("Res_t2(P1,P2): degree in t1 =", res.degree(), " leading coeff =", res.leading_coefficient().factor())
k = 0
while res(-1) == 0:
    res = res // (T1 + 1); k += 1
print("diagonal factor (t1+1)^%d removed; off-diagonal part degree %d" % (k, res.degree()))
conds['off-diagonal leading coefficient'] = res.leading_coefficient()
conds['node through cusp: G_off(-1)'] = res(-1)
disc = res.discriminant()
print("discriminant in t1: degree in lam =", disc.degree())
conds['disc_t1 of off-diagonal part'] = disc
S = set()
for name, c in conds.items():
    c = Rl(c)
    fac = c.factor() if c != 0 else None
    print("condition %-40s: %s" % (name, "IDENTICALLY ZERO (bad)" if c == 0 else "degree %d, factors %s" % (c.degree(), [(f, e) for f, e in fac])))
    if c != 0:
        for f, e in fac:
            S.add(f)
print("exceptional set S = union of roots of:", sorted(str(f) for f in S))
tot = prod(S) if S else Rl(1)
print("total degree of the exceptional polynomial:", tot.degree(), " rational roots:", tot.roots(QQ), " roots near lam=3? ", [r for r, m in tot.roots(CC) if abs(r - 3) < 0.5])
print("lam = 3 exceptional:", tot(3) == 0, "; lam = 1:", tot(1) == 0, "; lam = 10/3:", tot(QQ(10)/3) == 0, "; lam = 2:", tot(2) == 0)
print("real roots of the exceptional polynomial:", sorted(r for r, m in tot.roots(RR)))

# ---- (e) infinity resolution over Q(lam) with tracing of every nonvanishing decision
K = Rl.fraction_field(); LK = LaurentSeriesRing(K, 'u', default_prec=90); uK = LK.gen()
pu = sum(K(c) * uK**(-k) for k, c in enumerate(p.list())); quK = sum(K(c) * uK**(-k) for k, c in enumerate(q.list()))
X = pu / quK; Z = 1 / quK
tested = []
def lead(s):
    return K(s[s.valuation()]).numerator()
A, Bs, bdA, bdB = X, Z, False, True; mults = []; flags = []
for step in range(60):
    oa, ob = A.valuation(), Bs.valuation()
    tested.append(lead(A)); tested.append(lead(Bs))
    m = min(oa, ob); nbd = int(bdA) + int(bdB)
    if m == 1 and nbd == 1 and ((bdA and oa == 1) or (bdB and ob == 1)):
        break
    mults.append(m); flags.append((bdA, bdB))
    if oa <= ob:
        A, Bs = A, Bs / A; bdA = True
        c = K(Bs[0]); tested.append(c.numerator())
        if c != 0:
            Bs = Bs - c; bdB = False
    else:
        A, Bs = A / Bs, Bs; bdB = True
        c = K(A[0]); tested.append(c.numerator())
        if c != 0:
            A = A - c; bdA = False
print("generic-lam infinity multiplicity sequence:", mults, " boundary flags:", flags)
S_inf = set()
for c in tested:
    c = Rl(c)
    if c.degree() >= 1:
        for f, e in c.factor():
            S_inf.add(f)
print("lam-polynomials whose nonvanishing the infinity resolution used:", sorted(str(f) for f in S_inf))
