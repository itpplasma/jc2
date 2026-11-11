# Decide the series-A reduced system for one n.
# usage: python3 run_n.py n p form [alg]
#   p = 0 for QQ, else a prime (> 8n+3, so that the recursion is defined mod p)
#   form = hom : weighted-homogeneous ideal J = (u_k(b,lam)) in F[b1..bn,lam]; reports dim and vdim
#          aff : lam = 1, ideal in F[b1..bn]; reports whether it is the unit ideal
#          top : lam = 0 (leading forms), ideal in F[b1..bn]; reports dim and vdim
import sys, time
from sage.all import QQ, GF, PolynomialRing
from common import conditions_beta
n = int(sys.argv[1]); p = int(sys.argv[2]); form = sys.argv[3]
alg = sys.argv[4] if len(sys.argv) > 4 else 'libsingular:std'
F = QQ if p == 0 else GF(p)
if p: assert p > 8 * n + 3
t0 = time.time()
if form == 'hom':
    R, w, u, gens = conditions_beta(n, F, homog=True)
elif form == 'aff':
    R, w, u, gens = conditions_beta(n, F, homog=False)
else:
    R, w, u, gens = conditions_beta(n, F, homog=False, lamval=0)
tg = time.time() - t0; t0 = time.time()
I = R.ideal(gens)
G = I.groebner_basis(alg)
tgb = time.time() - t0
fld = 'QQ' if p == 0 else 'GF(%d)' % p
head = 'n=%d field=%s form=%s alg=%s: %d generators in %d variables, weights %s, generator weights %s; gen %.1fs, GB %.1fs, GB size %d' % (
    n, fld, form, alg, len(gens), R.ngens(), w, [f.degree() for f in gens], tg, tgb, len(G))
if form == 'aff':
    print(head + '; unit ideal: %s' % (list(G) == [R(1)]))
else:
    J = R.ideal(G); dm = J.dimension()
    vd = J.vector_space_dimension() if dm == 0 else None
    print(head + '; dim=%s vdim=%s max GB weight %d' % (dm, vd, max(f.degree() for f in G)))
