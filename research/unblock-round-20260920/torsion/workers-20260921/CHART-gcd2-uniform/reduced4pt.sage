# reduced4pt.sage -- reduced4.sage plus rational-point extraction and member dump (members_found.py).
# Usage: sage reduced4pt.sage N w m
import sys
from sage.all import *
load("kengine.sage"); load("kengine2.sage"); load("pointpick.sage")
N = Integer(sys.argv[1]); w = QQ(sys.argv[2]); m = Integer(sys.argv[3])
k = (N - 2) // 4; a = Integer((m + 1 - k) * w / (k + 1)); b = a + Integer(w); tw = Integer(2 * w)
odd = [j for j in range(1, m + 1, 2)]; ev = [4 * l + 2 for l in range(k)]
names = ['q_%d' % n for n in range(tw - 1)] + ['a1_%d' % n for n in range(a + 1)] + ['r_%d' % n for n in range(b + 1)] + ['c%d' % j for j in odd + ev]
P = PolynomialRing(QQ, names); g = dict(zip(names, P.gens()))
Pu = PolynomialRing(P, 'u'); u = Pu.gen()
q = u**tw + sum(g['q_%d' % n] * u**n for n in range(tw - 1))
a1 = sum(g['a1_%d' % n] * u**n for n in range(a + 1)); r = sum(g['r_%d' % n] * u**n for n in range(b + 1))
acoef = {3: Pu(0), 2: 2 * q, 1: a1, 0: q**2 + r}
c = {j: g['c%d' % j] for j in odd + ev}; c[N] = P(1)
R, gsym, csym, Kgen, pw = K_formulas(4, N)
K = substitute(R, gsym, 4, N, Kgen, acoef, c)
eqs = [e for e in nonconst_coeffs(K[1]) + nonconst_coeffs(K[2]) if e != 0]
nz = g['a1_%d' % a] * g['r_%d' % b] * g['c%d' % m]
Isat = P.ideal(eqs).saturation(P.ideal([nz]))[0]
print("N=%d w=%s m=%d: a=%d b=%d vars=%d eqs=%d trivial=%s" % (N, w, m, a, b, len(names), len(eqs), P(1) in Isat))
if P(1) in Isat: sys.exit(0)
comps = Isat.minimal_associated_primes()
print("  components:", [(Qc.dimension(), len(Qc.gens())) for Qc in comps])
for ci, Qc in enumerate(comps):
    pt = rational_point(Qc, avoid=lambda p: nz.subs(p))
    print("  comp %d rational point: %s" % (ci, "found" if pt else "none (algebraic or none in 40 tries)"))
    if pt is None: continue
    sub = lambda F: sum(QQ(F[n].subs(pt)) * PolynomialRing(QQ, 'u').gen()**n for n in range(F.degree() + 1))
    spec = {i: str(sub(acoef[i])) for i in acoef}
    cs = {int(j): str(QQ(c[j].subs(pt))) for j in c if j != N}; cs[int(N)] = '1'
    cs = {j: v for j, v in cs.items() if v != '0'}
    line = "MEMBERS['m%d_w%s_m%d_c%d'] = (4, %d, {%s}, {%s})" % (N, str(w).replace('/', 'o'), m, ci, N,
            ", ".join("%d: Q('%s')" % (i, spec[i]) for i in spec), ", ".join("%d: QQ('%s')" % (j, cs[j]) for j in sorted(cs)))
    print("  ", line)
    open('members_found.py', 'a').write(line + "\n")
