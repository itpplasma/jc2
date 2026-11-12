# More single-polynomial candidates for tests A and HS (see single.py):
#  (F7) "outer" parts: U, K, u(tau), z(tau) with the zero of smallest modulus removed (that zero stays near the
#       zero of the degree-1 solution of the same sign; the other d-1 zeros would be Bethe roots: for a real
#       solution with k real zeros of U, the outer part has k-1 real zeros, as the degree-(d-1) element of a
#       real Wronski plane of covering degree k). Not defined over Q(s), tested anyway.
#  (F11) degree-2d and degree-(2d-2) polynomials: UK, K^2-K-r, Wr(U,K), Wr(u,z) (critical points of K/U, psi),
#       U(rU-r)', and on the tau-line K-tau = ub z, K-1+tau = u zb.
#  (F3) scale-normalised: U(lambda x), lambda = u_{d-1}/u_d (removes the solution-dependent scale of the large
#       zeros of the class "-").
# usage: python3 single2.py [dmin dmax]
import sys, time
from wtools import *
dmin, dmax = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (4, 6)
half = C(1) / 2
def outer(p):
    rts = sorted([x for x, m in p.roots() for _ in range(m)], key=lambda x: abs(x))
    x0 = rts[0]
    q, rem = p.quo_rem(p.parent().gen() - x0)
    return q
def cands(o):
    U, K, u, a = o['U'], o['K'], o['u'], o['a']
    yield 'outer(U)', outer(U)
    yield 'outer(K)', outer(K)
    yield 'outer(u)', outer(u)
    yield 'outer(z)', outer(a)
    yield 'outer(S)', outer(2 * K - 1)
    yield 'UK', U * K
    yield 'K^2-K-r', K ** 2 - K - r
    yield 'Wr(U,K)', wr(U, K)
    yield 'Wr(u,z)', wr(u, a)
    yield 'K-tau', K(s ** 2 - C(1) / 4) - s - half
    yield 'U(lam r)', U(r * U[o['d'] - 1] / U[o['d']])
    yield 'K(lam r)', K(r * U[o['d'] - 1] / U[o['d']])
t0 = time.time()
for d in range(dmin, dmax + 1):
    for sg in '+-':
        sols = classes(d)[sg]
        names = [nm for nm, _ in cands(sols[0])]
        ys = {nm: [] for nm in names}
        for o in sols:
            for nm, y in cands(o): ys[nm].append(y)
        out = []
        for nm in names:
            n = ys[nm][0].degree()
            if any(y.degree() != n for y in ys[nm]):
                out.append('%s: degree varies' % nm); continue
            a_ = test_A(ys[nm], 2 * n)
            h_ = test_HS(ys[nm], 2 * n, 2 * n - 1) if n * len(ys[nm]) > 4 * n + 1 else None
            ka, xa = count_null(a_[0])
            s_ = 'HS %d/%s' % count_null(h_[0]) if h_ else 'HS n/a'
            out.append('%s[deg %d]: A %d/%s, %s' % (nm, n, ka, xa, s_))
        print('d=%d class %s (%d solutions):' % (d, sg, len(sols)))
        for i in range(0, len(out), 4):
            print('   ' + '; '.join(out[i:i + 4]))
        sys.stdout.flush()
print('time %.0fs' % (time.time() - t0))
