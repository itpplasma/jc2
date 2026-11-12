# Candidates of type "one polynomial y(s) built from the solution s lies in a 2-plane whose Wronskian is the same
# for all s of one sign class". Test A (Wronski/Bethe roots condition, deg T <= 2 deg y: detects every plane of
# degree <= deg y + 1 through y, in any Moebius image of the variable) and test HS (Heine-Stieltjes: A y'' + B y' = 0
# at the roots, deg A <= 2 deg y, deg B <= 2 deg y - 1, A and B common to the class).
# Entries "A k/x, HS k/x": k = number of exact null vectors (Gram eigenvalue < 10^-150 relative), x = log10 of the
# next relative Gram eigenvalue (a squared singular value). A candidate passes only with k >= 1 at d = 5 and 6.
# usage: python3 single.py [dmin dmax]
import sys, time
from wtools import *

dmin, dmax = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (4, 6)
half = C(1) / 2
def cands(o):
    U, K, d = o['U'], o['K'], o['d']
    u, a = o['u'], o['a']
    yield 'U\'', U.derivative()
    yield 'K\'', K.derivative()
    yield '(rU)\'', (r * U).derivative()
    yield '(rK)\'', (r * K).derivative()
    yield 'U-rU\'', U - r * U.derivative()
    yield 'K-rK\'', K - r * K.derivative()
    yield '(U-1)/r', (U - 1) // r
    yield '(K-1)/r', (K - 1) // r
    yield 'H=a(s)a(-s)', o['H']
    yield 'H/r', o['H'] // r
    yield 'U\'\'', U.derivative(2)
    yield 'V\'', o['V'].derivative()
    yield 'g\'', o['g'].derivative()
    yield 'u\'(s)', u.derivative()
    yield 'a\'(s)', a.derivative()
    yield '(a-u)/tau', (a - u) // (s + half)
    yield 'a/(tau-1)', a // (s - half)
    yield 'u-ub (s)', u - o['ub']
    yield 'u+ub (s)', u + o['ub']
    yield 'a-ab (s)', a - o['ab']
    yield 'a+ab (s)', a + o['ab']
    yield 'ue(r)', o['ue']
    yield 'uo(r)', o['uo']
    yield 'ae(r)', o['ae']
    yield 'ao(r)', o['ao']

t0 = time.time()
for d in range(dmin, dmax + 1):
    for sg in '+-':
        sols = classes(d)[sg]
        names = [nm for nm, _ in cands(sols[0])]
        ys = {nm: [] for nm in names}
        for o in sols:
            for nm, y in cands(o):
                ys[nm].append(y)
        out = []
        for nm in names:
            n = ys[nm][0].degree()
            if any(y.degree() != n for y in ys[nm]) or n < 1:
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
