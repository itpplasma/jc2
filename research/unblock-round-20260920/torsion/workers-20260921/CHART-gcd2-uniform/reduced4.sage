# reduced4.sage -- d = 4, N = 4k+2: reduced Lemma E search with the predicted (4,4k+2) leading orders
#   m := largest odd index with c_m != 0;  a := deg a_1 = (m+1-k) w/(k+1),  b := deg r = a + w,
#   A = (Z^2+q)^2 + a_1 Z + r,  q = u^{2w} + (degree <= 2w-2, u-translation kills u^{2w-1}),
#   Theta = A^{(2k+1)/2} + sum_{l<k} c_{4l+2} A^{(2l+1)/2} + sum_{odd j <= m} c_j A^{j/4};  K_1, K_2 in C.
# Saturation by lc(a_1) lc(r) c_m != 0.  Reports components, deg rho, and a rational member's Res/Disc data.
# Usage: sage reduced4.sage N w m
import sys
from sage.all import *
load("kengine.sage")
load("kengine2.sage")
N = Integer(sys.argv[1]); w = QQ(sys.argv[2]); m = Integer(sys.argv[3])
k = (N - 2) // 4; assert N == 4 * k + 2
a = (m + 1 - k) * w / (k + 1); b = a + w
assert a in ZZ and b in ZZ and 2 * w in ZZ and a >= 0 and a < 3 * w, (a, b)
a = Integer(a); b = Integer(b); tw = Integer(2 * w)
odd = [j for j in range(1, m + 1, 2)]; ev = [4 * l + 2 for l in range(k)]
names = ['q_%d' % n for n in range(tw - 1)] + ['a1_%d' % n for n in range(a + 1)] + ['r_%d' % n for n in range(b + 1)] + \
        ['c%d' % j for j in odd + ev]
P = PolynomialRing(QQ, names); g = dict(zip(names, P.gens()))
Pu = PolynomialRing(P, 'u'); u = Pu.gen()
q = u**tw + sum(g['q_%d' % n] * u**n for n in range(tw - 1))
a1 = sum(g['a1_%d' % n] * u**n for n in range(a + 1))
r = sum(g['r_%d' % n] * u**n for n in range(b + 1))
acoef = {3: Pu(0), 2: 2 * q, 1: a1, 0: q**2 + r}
c = {j: g['c%d' % j] for j in odd + ev}; c[N] = P(1)
print("N=%d w=%s m=%d k=%d: a=%d b=%d  #vars=%d" % (N, w, m, k, a, b, len(names)))
t0 = cputime()
R, gsym, csym, Kgen, pw = K_formulas(4, N)
K = substitute(R, gsym, 4, N, Kgen, acoef, c)
eqs = [e for e in nonconst_coeffs(K[1]) + nonconst_coeffs(K[2]) if e != 0]
print("  K computed (cpu %.1fs); #eqs=%d; deg K1=%d deg K2=%d deg K3=%d" % (cputime() - t0, len(eqs), K[1].degree(), K[2].degree(), K[3].degree()))
nz = g['a1_%d' % a] * g['r_%d' % b] * g['c%d' % m]
I = P.ideal(eqs)
t0 = cputime()
Isat = I.saturation(P.ideal([nz]))[0]
print("  saturated (cpu %.1fs): trivial: %s" % (cputime() - t0, P(1) in Isat))
if P(1) in Isat:
    sys.exit(0)
comps = Isat.minimal_associated_primes()
print("  minimal primes:", len(comps))
PZ = PolynomialRing(Pu, 'Z'); Z = PZ.gen()
A = Z**4 + sum(acoef[i] * Z**i for i in acoef)
B = B_from(R, gsym, 4, N, pw, acoef, c, Z)
J = jac(A, B, Z, PZ(u))
for ci, Q in enumerate(comps):
    gb = Q.groebner_basis()
    print("  --- component %d: dim %d, %d generators" % (ci, Q.dimension(), len(gb)))
    print("      J Z-free mod comp:", all(Q.reduce(cf[n]) == 0 for cf in J.list()[1:] for n in range(cf.degree() + 1)))
    rho = J[0]; rr = [Q.reduce(rho[n]) for n in range(rho.degree() + 1)]
    degs = [n for n in range(len(rr)) if rr[n] != 0]
    print("      deg rho on comp = %s   predicted (m+3)w-1 = %s" % (max(degs) if degs else None, (m + 3) * w - 1))
    K3r = [Q.reduce(K[3][n]) for n in range(K[3].degree() + 1)]
    d3 = [n for n in range(len(K3r)) if K3r[n] != 0]
    print("      deg K3 on comp = %s   predicted (m+3)w = %s" % (max(d3) if d3 else None, (m + 3) * w))
    if len(gb) <= 30:
        for gg in gb:
            print("      ", gg)
