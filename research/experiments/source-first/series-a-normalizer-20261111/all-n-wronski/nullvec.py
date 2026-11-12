# Null vectors of a Pluecker test (plucker.py) with T != 0: rank of the T parts, the T of the null vector with the
# largest T part, and its p-vector made orthogonal to the identities (null vectors with T = 0).
# usage: python3 nullvec.py SETNAME d sign
import sys, itertools
from wtools import *
from wtools import _gram_spectrum
import mpmath
args = sys.argv[1:]
sys.argv = sys.argv[:1] + ['P1']
exec(open('plucker.py').read().split('name = sys.argv[1]')[0])
name, d, sg = args[0], int(args[1]), args[2]
fn, shift = SETS[name]
top = d + shift if shift is not None else (d + 1) // 2 + 1
sols = classes(d)[sg]
gen0 = fn(sols[0], top)
allg = [[x[1] for x in fn(o, top)] for o in sols]
keep = independent(allg)
labels = [gen0[i][0] for i in keep]; fixed = [gen0[i][2] for i in keep]; parity = [gen0[i][3] for i in keep]
gens = [[g[i] for i in keep] for g in allg]
n = len(keep); degT = 2 * top - 2
pairs = [(k, l) for k, l in itertools.combinations(range(n), 2) if parity[k] == parity[l] and not (fixed[k] and fixed[l])]
def build(cols):
    rows = []
    for Ns in gens:
        Ws = [wr(Ns[pairs[c][0]], Ns[pairs[c][1]]) for c in cols]
        D = max([w.degree() for w in Ws] + [degT])
        for j in range(D + 1):
            rows.append([w[j] for w in Ws] + [C(-1) if jj == j else C(0) for jj in range(degT + 1)])
    return rows
cols = list(range(len(pairs)))
spec, nr, nc, dr, nul = _gram_spectrum(build(cols), len(cols) + degT + 1, vectors=True)
Tp = [[v[len(cols) + j] for j in range(degT + 1)] for v in nul]
rk = mp_rank(Tp)
print('%s d=%d %s: %d null vectors, rank of T parts %d' % (name, d, sg, len(nul), rk))
# T part of the genuine null vector and its p-part orthogonalised against the identities
sp0, _, _, _, nul0 = _gram_spectrum([row[:len(cols)] for row in build(cols)], len(cols), vectors=True)
best = None
for v in nul:
    t = [v[len(cols) + j] for j in range(degT + 1)]
    nt = max(abs(x) for x in t)
    if best is None or nt > best[0]: best = (nt, v)
v = best[1]
t = [v[len(cols) + j] for j in range(degT + 1)]
piv = max(range(degT + 1), key=lambda j: abs(t[j])); sc = t[piv]
print('T = ' + ' + '.join('(%s) x^%d' % (mpmath.nstr(t[j] / sc, 15), j) for j in range(degT + 1) if abs(t[j] / sc) > mpmath.mpf(10) ** (-40)))
p = mpmath.matrix([v[k] / sc for k in range(len(cols))])
if nul0:
    Km = mpmath.matrix([[w[k] for k in range(len(cols))] for w in nul0]).T
    coef = mpmath.lu_solve(Km.H * Km, Km.H * p); p = p - Km * coef
terms = sorted(range(len(cols)), key=lambda k: -abs(p[k]))
print('p (orthogonal to the %d identities), largest entries: ' % len(nul0) + '; '.join('%s Wr(%s,%s)' % (mpmath.nstr(p[k], 8), labels[pairs[k][0]], labels[pairs[k][1]]) for k in terms[:30]))
