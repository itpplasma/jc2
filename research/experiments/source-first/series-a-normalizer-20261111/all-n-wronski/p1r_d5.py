# P1+r at d = 5: the relations on one class that are neither identities (T = 0) nor relations of the union of both
# classes; prints the T part of each and its degree.  usage: python3 p1r_d5.py sign
import sys, itertools, mpmath
from wtools import *
from wtools import _gram_spectrum
sg = sys.argv[1]
sys.argv = sys.argv[:1] + ['P1']
src = open('plucker.py').read(); exec(src.split('name = sys.argv[1]')[0])
d = 5; top = 6; degT = 10; fn = set_P1r
U_ = classes(d)['+'] + classes(d)['-']
gen0 = fn(U_[0], top); allg = [[x[1] for x in fn(o, top)] for o in U_]
keep = independent(allg)
labels = [gen0[i][0] for i in keep]; fixed = [gen0[i][2] for i in keep]; parity = [gen0[i][3] for i in keep]
pairs = [(k, l) for k, l in itertools.combinations(range(len(keep)), 2) if not (fixed[k] and fixed[l])]
def rows(sols, withT=True):
    out = []
    for o in sols:
        g = [x[1] for x in fn(o, top)]; Ns = [g[i] for i in keep]
        Ws = [wr(Ns[k], Ns[l]) for k, l in pairs]
        for j in range(max([w.degree() for w in Ws] + [degT]) + 1):
            out.append([w[j] for w in Ws] + ([C(-1) if jj == j else C(0) for jj in range(degT + 1)] if withT else [C(0)] * (degT + 1)))
    return out
n = len(pairs) + degT + 1
_, _, _, _, Ncl = _gram_spectrum(rows(classes(d)[sg]), n, vectors=True)
_, _, _, _, Nun = _gram_spectrum(rows(U_), n, vectors=True)
_, _, _, _, Nid = _gram_spectrum([r_[:len(pairs)] for r_ in rows(classes(d)[sg])], len(pairs), vectors=True)
Nid = [v + [mpmath.mpc(0)] * (degT + 1) for v in Nid]
B = Nun + Nid
print('class %s: %d relations, union %d, identities %d, rank(union + identities) %d' % (sg, len(Ncl), len(Nun), len(Nid), mp_rank(B)))
Bm = mpmath.matrix(B).T
for v in Ncl:
    w = mpmath.matrix(v)
    coef = mpmath.lu_solve(Bm.H * Bm, Bm.H * w); w = w - Bm * coef
    if mpmath.norm(w) < mpmath.mpf(10) ** (-40) * mpmath.norm(mpmath.matrix(v)): continue
    t = [w[len(pairs) + j] for j in range(degT + 1)]
    nt = max(abs(x) for x in t)
    tt = [x / nt for x in t]
    deg = max([j for j in range(degT + 1) if abs(tt[j]) > mpmath.mpf(10) ** (-30)] + [-1])
    print('  residual relation: |T| %s, deg T %d, T = %s' % (mpmath.nstr(nt / mpmath.norm(w), 4), deg, ', '.join(mpmath.nstr(x, 6) for x in tt[:deg + 1])))
