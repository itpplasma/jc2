# expansion_radical.sage -- same expansion criterion as expansion46.sage, but instead of a primary
# decomposition it tests whether every u-coefficient of J = d*ct_{-(d-1)}' lies in the RADICAL of the
# condition ideal (Rabinowitsch).  "all in radical" <=> no pair (A,B) with J != 0 in the bounded box.
# Usage: sage expansion_radical.sage d N D_{d-2} ... D_0 [top=t]   (top=t forces a_{d-2} = (d/g)... no:
#   top=t forces the adapted top face A_0 = (Z^g + u^t)^{d/g} with g = gcd(d,N); lower terms free
#   within the strict-weight box, which is the general normal form after u-scaling.)
import sys
from sage.all import *

argv = sys.argv[1:]
top = None
if 'top=' in ' '.join(argv):
    i = [k for k, s in enumerate(argv) if s.startswith('top=')][0]; top = Integer(argv[i][4:]); argv = argv[:i] + argv[i + 1:]
d, N = Integer(argv[0]), Integer(argv[1])
g = gcd(d, N)
Dbounds = [Integer(x) for x in argv[2:]]
assert top is not None or len(Dbounds) == d - 1
cks = [k for k in range(1, N) if k % d != 0]
if top is not None:
    # weights: wt u = 2, wt Z = t (w = t/2); strict box deg a_i < (d-i) t/2 for the non-face part
    w = QQ(top) / 2
    Dbounds = [ceil((d - i) * w) - 1 for i in range(d - 2, -1, -1)]
avars = [(i, j) for idx, i in enumerate(range(d - 2, -1, -1)) for j in range(Dbounds[idx] + 1)]
names = ['a%d_%d' % v for v in avars] + ['c%d' % k for k in cks]
P = PolynomialRing(QQ, names)
gens = dict(zip(names, P.gens()))
Pu = PolynomialRing(P, 'u'); u = Pu.gen()
a = {i: sum(gens['a%d_%d' % (i, j)] * u**j for (ii, j) in avars if ii == i) for i in range(d - 1)}
if top is not None:
    Zt = PolynomialRing(Pu, 'Zt').gen()
    face = (Zt**g + u**top)**(d // g)
    for i in range(d - 1):
        a[i] = a[i] + face[i]
c = {k: gens['c%d' % k] for k in cks}; c[N] = P(1)
prec = N + d + 2
PT = PowerSeriesRing(Pu, 'T', default_prec=prec); T = PT.gen()
inner = 1 + sum(a[i] * T**(d - i) for i in range(d - 1))
def frac_pow(e):
    x = inner - 1
    res = PT(1); term = PT(1)
    for n in range(1, prec):
        term = term * x * (e - n + 1) / n
        res += term
    return res + O(T**prec)
_cache = {}
def coeff_Zpow(k, j):
    if k - j < 0:
        return Pu(0)
    if k not in _cache:
        _cache[k] = frac_pow(QQ(k) / d)
    return _cache[k][k - j]
S = {j: sum(c[k] * coeff_Zpow(k, j) for k in c) for j in range(-1, -d, -1)}
ct = {}
for j in range(-1, -d, -1):
    ct[j] = -S[j] - sum(ct[i] * coeff_Zpow(i, j) for i in ct)
eqs = []
for j in range(-1, -(d - 1), -1):
    eqs += [ct[j][n] for n in range(1, ct[j].degree() + 1)]
eqs = [e for e in eqs if e != 0]
Jexp = d * ct[-(d - 1)].derivative()
print("(d,N)=(%d,%d) g=%d top=%s bounds=%s vars=%d eqs=%d maxdeg=%d" %
      (d, N, g, top, Dbounds, len(names), len(eqs), max(e.degree() for e in eqs)))
I = P.ideal(eqs)
t0 = cputime()
GB = I.groebner_basis()
print("groebner basis: %d elements (cpu %.1fs); 1 in I: %s" % (len(GB), cputime() - t0, P(1) in I))
Jcoeffs = [cf for cf in Jexp.list() if cf != 0]
mode = 'minass'
allin = True
if mode == 'minass':
    t0 = cputime()
    comps = I.minimal_associated_primes()
    print("minimal associated primes: %d (cpu %.1fs)" % (len(comps), cputime() - t0))
    for ci, Q in enumerate(comps):
        Jr = [Q.reduce(cf) for cf in Jcoeffs]
        nz = [v for v in Jr if v != 0]
        print("  component %d: dim %d, J on it: %s" % (ci, Q.dimension(), "NONZERO" if nz else "0"))
        if nz:
            allin = False
            for g_ in Q.groebner_basis():
                print("     ", g_)
print("RESULT: J vanishes identically on every component =>", allin,
      "(True: no pair with J != 0 in this box; False: a pair with J != 0 exists in the box)")
