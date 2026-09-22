# t4_reduced.sage -- (4,6) pairs with top face (Z^2+u^4)^2 (t = 4, w = 2), reduced by the parity lemma:
#   m = largest odd index with c_m != 0 (m in {5,3,1}); then deg_u a_1 = m, deg_u r = m+2 exactly,
#   q = u^4 + q2 u^2 + q1 u + q0 (u-shift kills q3), c_5..c_{m+1} odd ones above m are zero.
# Conditions K1 = const, K2 = const (from k_formulas.sage / expansion criterion); report components and K3.
# Usage: sage t4_reduced.sage m
import sys
from sage.all import *
m = Integer(sys.argv[1])
odd = [k for k in [5, 3, 1] if k <= m]
names = ['q2', 'q1', 'q0'] + ['a1_%d' % j for j in range(m + 1)] + ['r_%d' % j for j in range(m + 3)] + \
        ['c%d' % k for k in odd] + ['c2']
P = PolynomialRing(QQ, names); g = dict(zip(names, P.gens()))
Pu = PolynomialRing(P, 'u'); u = Pu.gen()
q = u**4 + g['q2'] * u**2 + g['q1'] * u + g['q0']
a1 = sum(g['a1_%d' % j] * u**j for j in range(m + 1))
r = sum(g['r_%d' % j] * u**j for j in range(m + 3))
c = {k: (g['c%d' % k] if k in odd else P(0)) for k in [5, 3, 1]}
c[2] = g['c2']
K1 = QQ(5)/16*q**3*c[5] + QQ(5)/32*a1**2*c[5] + QQ(5)/8*q*r*c[5] + QQ(3)/8*q**2*c[3] + QQ(3)/4*a1*r \
     + QQ(3)/4*r*c[3] + QQ(1)/2*a1*c[2] + QQ(1)/2*q*c[1]
K2 = -QQ(5)/32*q**2*a1*c[5] - QQ(3)/8*q*a1**2 + QQ(5)/16*a1*r*c[5] - QQ(3)/8*q*a1*c[3] + QQ(3)/8*r**2 \
     + QQ(1)/2*r*c[2] + QQ(1)/4*a1*c[1]
K3 = -QQ(5)/128*q**4*c[5] - QQ(15)/64*q*a1**2*c[5] - QQ(5)/32*q**2*r*c[5] - QQ(1)/16*q**3*c[3] - QQ(1)/16*a1**3 \
     - QQ(3)/4*q*a1*r + QQ(5)/32*r**2*c[5] - QQ(3)/32*a1**2*c[3] - QQ(3)/8*q*r*c[3] - QQ(1)/2*q*a1*c[2] \
     - QQ(1)/8*q**2*c[1] + QQ(1)/4*r*c[1]
eqs = [K1[n] for n in range(1, K1.degree() + 1)] + [K2[n] for n in range(1, K2.degree() + 1)]
eqs = [e for e in eqs if e != 0]
# nondegeneracy: leading coefficients of a1 and r nonzero, c_m nonzero  (saturate)
nz = g['a1_%d' % m] * g['r_%d' % (m + 2)] * g['c%d' % m]
print("m=%d vars=%d eqs=%d" % (m, len(names), len(eqs)))
I = P.ideal(eqs)
t0 = cputime()
Isat = I.saturation(P.ideal([nz]))[0]
print("saturated ideal (cpu %.1fs): 1 in it: %s" % (cputime() - t0, P(1) in Isat))
if P(1) not in Isat:
    comps = Isat.minimal_associated_primes()
    print("components:", len(comps))
    for ci, Q in enumerate(comps):
        K3r = [Q.reduce(cf) for cf in K3.list()[1:]]
        print("  comp %d dim %d: K3' == 0 on it: %s" % (ci, Q.dimension(), all(v == 0 for v in K3r)))
        if not all(v == 0 for v in K3r):
            for gg in Q.groebner_basis():
                print("    ", gg)
