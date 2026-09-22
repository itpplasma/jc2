# expansion46.sage -- (d,N) search through the fractional-power expansion criterion
#   B = sum_{k<=N} c_k(u) A^{k/d}  (Laurent in Z^{-1});  J(A,B) in C[u]  <=>  c_k in C for k >= -(d-2),
#   and then J = d * c_{-(d-1)}'.  So B = sum_{k=0}^N c_k [A^{k/d}]_+ with constants c_k, and the
#   d-2 conditions are: the re-expansion coefficients ct_{-1},...,ct_{-(d-2)} of the negative part are constant.
# Usage: sage expansion46.sage d N D_{d-2} ... D_0    (u-degree bounds for a_{d-2},...,a_0; A depressed monic)
import sys
from sage.all import *

argv = sys.argv[1:]
d, N = Integer(argv[0]), Integer(argv[1])
Dbounds = [Integer(x) for x in argv[2:]]          # for i = d-2, d-3, ..., 0
assert len(Dbounds) == d - 1
avars = [(i, j) for idx, i in enumerate(range(d - 2, -1, -1)) for j in range(Dbounds[idx] + 1)]
cks = [k for k in range(1, N) if k % d != 0]     # c_N = 1; c_k with d | k are polynomial shears (irrelevant)
names = ['a%d_%d' % v for v in avars] + ['c%d' % k for k in cks]
P = PolynomialRing(QQ, names)
gens = dict(zip(names, P.gens()))
Pu = PolynomialRing(P, 'u'); u = Pu.gen()
a = {i: sum(gens['a%d_%d' % (i, j)] * u**j for (ii, j) in avars if ii == i) for i in range(d - 1)}
c = {k: gens['c%d' % k] for k in cks}; c[N] = P(1)
# A = Z^d (1 + sum a_i T^{d-i}),  T = Z^{-1};  series ring in T over Pu
prec = N + d + 2
PT = PowerSeriesRing(Pu, 'T', default_prec=prec); T = PT.gen()
inner = 1 + sum(a[i] * T**(d - i) for i in range(d - 1))
def frac_pow(e):
    """(1 + x)^e with x = inner - 1, rational e, as a truncated series in T."""
    x = inner - 1
    res = PT(1); term = PT(1)
    for n in range(1, prec):
        term = term * x * (e - n + 1) / n
        res += term
    return res + O(T**prec)
def coeff_Zpow(k, j):
    """coefficient of Z^j in A^{k/d}  (= [T^{k-j}] of the series)."""
    if k - j < 0:
        return Pu(0)
    return frac_pow(QQ(k) / d)[k - j]
S = {j: sum(c[k] * coeff_Zpow(k, j) for k in c) for j in range(-1, -d, -1)}   # [Z^j] of sum c_k A^{k/d}, j=-1..-(d-1)
ct = {}
for j in range(-1, -d, -1):
    val = -S[j] - sum(ct[i] * coeff_Zpow(i, j) for i in ct)   # ct_i A^{i/d} contributes to Z^j
    ct[j] = val
eqs = []
for j in range(-1, -(d - 1), -1):
    eqs += [ct[j][n] for n in range(1, ct[j].degree() + 1)]
Jexp = d * ct[-(d - 1)].derivative()
print("(d,N)=(%d,%d) bounds=%s  vars=%d  eqs=%d" % (d, N, Dbounds, len(names), len(eqs)))
I = P.ideal([e for e in eqs if e != 0])
t0 = cputime()
comps = I.minimal_associated_primes()
print("minimal associated primes: %d (cpu %.1fs)" % (len(comps), cputime() - t0))
for ci, Q in enumerate(comps):
    Jr = [Q.reduce(cf) for cf in Jexp.list()]
    nz = [str(v) for v in Jr if v != 0]
    print("--- component %d: dim %d; J mod component: %s" % (ci, Q.dimension(), nz if nz else "0 (excluded by hypothesis)"))
    if nz:
        for g_ in Q.groebner_basis():
            print("    ", g_)
# direct check of the identity J(A,B) = d*ct_{-(d-1)}' on a random point of the parameter space
R2 = PolynomialRing(QQ, ['Z', 'u']); Zr, ur = R2.gens()
pt = {g_: QQ.random_element(3) for g_ in P.gens()}
def ev(poly_u):
    return sum(R2(QQ(cf.subs(pt))) * ur**n for n, cf in enumerate(poly_u.list()))
A_r = Zr**d + sum(ev(a[i]) * Zr**i for i in range(d - 1))
B_r = sum(QQ(c[k].subs(pt)) * sum(ev(coeff_Zpow(k, j)) * Zr**j for j in range(0, k + 1)) for k in c)
J_r = A_r.derivative(Zr) * B_r.derivative(ur) - A_r.derivative(ur) * B_r.derivative(Zr)
print("identity check at random point: J(A,B) - [B]_+-cascade Jacobian; Z-degree of J:", J_r.degree(Zr),
      "; J(Z^0 part) == d*ct'? ", R2(J_r.coefficient({Zr: 0})) == ev(Jexp))
