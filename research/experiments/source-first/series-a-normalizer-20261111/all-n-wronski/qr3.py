# Quadratic-relation test with room for a Wronskian of full degree (QR3). Relations
#     sum_{i<=j} c_ij(x) X_i X_j = 0   on every solution of one class,
# with deg c_ij <= e for products of two non-constant generators, deg c_0i <= d + e for 1*X_i and deg c_00 <= 2d
# for 1*1. A plane <f, h> with f = alpha_0 + sum alpha_i X_i, h = beta_0 + sum beta_i X_i (alpha_0, beta_0 fixed
# polynomials of degree <= d, the other alpha_i, beta_i fixed with deg alpha_i + deg beta_j + 1 <= e) and
# Wronskian T of degree <= 2d - 2 gives such a relation (T sits in c_00). The relations implied by (III) in this
# space are listed explicitly ("known"); NEW = dim(null space) - dim(known), after checking known <= null space.
#   r1: X = 1, U, K, U', K', U'', K''      known: r^k (III), r^k (III)', k <= e-1
#   s1: X = 1, u, ub, a, ab, Du, Dub, Da, Dab (products of two odd generators and 1*1)
#       known: s^k R1, s^k R1' (k <= e), s^k R2 (k <= e-2), R1 = u ab - ub a - 2s,
#       R2 = D[(s^2-1/4)(u ub - 1)] - 3 s a ab
# usage: python3 qr3.py LINE e d sign [show]   (sign + , - or union)
import sys, itertools, time
from wtools import *
from wtools import _gram_spectrum
import mpmath

line, e, d, sg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
t0 = time.time()
sols = classes(d)['+'] + classes(d)['-'] if sg == 'union' else classes(d)[sg]
if line == 'r1':
    names = ['1', 'U', 'K', "U'", "K'", "U''", "K''"]; par = [0] * 7; X = r
    def gens(o):
        U, K = o['U'], o['K']
        return [R(1), U, K, U.derivative(), K.derivative(), U.derivative(2), K.derivative(2)]
else:
    names = ['1', 'u', 'ub', 'a', 'ab', 'Du', 'Dub', 'Da', 'Dab']; par = [0] + [1] * 8; X = s
    def gens(o):
        L = [Ts(1), o['u'], o['ub'], o['a'], o['ab']]
        return L + [f.derivative() for f in L[1:]]
prods = [(i, j) for i, j in itertools.combinations_with_replacement(range(len(names)), 2) if par[i] == par[j]]
def bound(i, j):
    if i == 0 and j == 0: return 2 * d
    if i == 0: return d + e
    return e
offs = []; nunk = 0
for p in prods:
    offs.append(nunk); nunk += bound(*p) + 1
idx = {p: k for k, p in enumerate(prods)}
rows = []
for o in sols:
    G = gens(o)
    P = [G[i] * G[j] for i, j in prods]
    top = max(P[k].degree() + bound(*prods[k]) for k in range(len(prods)))
    for kk in range(top + 1):
        row = []
        for k, p in enumerate(P):
            row += [p[kk - m] if 0 <= kk - m <= p.degree() else C(0) for m in range(bound(*prods[k]) + 1)]
        rows.append(row)
spec, nr, nc, dropped, nul = _gram_spectrum(rows, nunk, vectors=True)
def vec(terms):
    v = [mpmath.mpc(0)] * nunk
    for i, j, c, pw in terms:
        a, b = min(i, j), max(i, j)
        if pw > bound(a, b): return None
        v[offs[idx[(a, b)]] + pw] += c
    return v
known = []
if line == 'r1':
    III = [(2, 2, 3, 0), (0, 2, -3, 0), (0, 0, -3, 1), (1, 1, -2, 0), (1, 3, -2, 1), (0, 1, 2, 0)]
    IIId = [(2, 4, 6, 0), (0, 4, -3, 0), (0, 0, -3, 0), (1, 3, -6, 0), (3, 3, -2, 1), (1, 5, -2, 1), (0, 3, 2, 0)]
    bases = [III, IIId]
else:
    q = mpmath.mpf(1) / 4
    R1 = [(1, 4, 1, 0), (2, 3, -1, 0), (0, 0, -2, 1)]
    R1d = [(5, 4, 1, 0), (1, 8, 1, 0), (6, 3, -1, 0), (2, 7, -1, 0), (0, 0, -2, 0)]
    R2 = [(1, 2, 2, 1), (0, 0, -2, 1), (5, 2, 1, 2), (5, 2, -q, 0), (1, 6, 1, 2), (1, 6, -q, 0), (3, 4, -3, 1)]
    bases = [R1, R1d, R2]
for base in bases:
    for k in range(2 * d + 1):
        v = vec([(i, j, c, pw + k) for i, j, c, pw in base])
        if v is not None: known.append(v)
nk = mp_rank(known); nn = len(nul); nu = mp_rank(nul + known)
print('QR3 %s e=%d d=%d class %s: %d unknowns, %d rows; null %d, known %d, rank(null + known) %d => NEW %d; next %s; %.0fs' % (
    line, e, d, sg, nunk, nr, nn, nk, nu, nu - nk, count_null(spec)[1], time.time() - t0))
if len(sys.argv) > 5 and nu > nk:
    Km = mpmath.matrix(known).T
    for v in nul:
        w = mpmath.matrix(v); coef = mpmath.lu_solve(Km.H * Km, Km.H * w); w = w - Km * coef
        if mpmath.norm(w) < mpmath.mpf(10) ** (-40) * mpmath.norm(mpmath.matrix(v)): continue
        c00 = [w[offs[0] + m] for m in range(2 * d + 1)]
        print('  new relation, 1*1 part (after removing known): ' + ', '.join(mpmath.nstr(x, 5) for x in c00))
