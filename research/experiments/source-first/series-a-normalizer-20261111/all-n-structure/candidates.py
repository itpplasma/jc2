# Negative tests of simple "explicit structures" on the solutions of (III) of exact degree d (points of solutions.py).
# (A) Wronski/Bethe test. If a polynomial y belongs to a 2-plane of polynomials with a Wronskian T that is the same for
#     all solutions of one sign, then T'(t) y'(t) - T(t) y''(t) = 0 at every zero t of y: one linear condition on the
#     coefficients of T per zero. With deg T <= 2 deg y the conditions of all solutions of one sign are stacked; a common T
#     would show as a singular value of relative size about 10^-200 (working precision 800 bits; rows and columns
#     are equilibrated first). Printed: number of
#     conditions / number of unknowns : log10(s_min/s_max).
#     Candidates in r: U, K, S = 2K-1, U+K (degree d); V = (r - g - g^2)/(rU), g/r, W/r = ((rU)'-1)/r (degree d-1).
#     Candidates in tau (r = tau^2 - tau): u, z of Theorem 3 (degree d), u*tau, z*(tau-1).
# (B) Dessin test: number of distinct critical values of U, K, H = rU, UW, S^2-1-4r (generic: deg - 1).
# usage: python3 candidates.py sol_dir
import sys
from sage.all import load, ComplexField, PolynomialRing, prod
import mpmath
sd = sys.argv[1]
prec = 800
C = ComplexField(prec); mpmath.mp.prec = prec
R = PolynomialRing(C, 'r'); r = R.gen()
Tt = PolynomialRing(C, 't'); t = Tt.gen()

def bethe(ys, deg):
    rows = []
    for y in ys:
        yp = y.derivative(); ypp = yp.derivative()
        for x0, m in y.roots():
            rows.append([(k * x0 ** (k - 1) if k > 0 else 0) * yp(x0) - x0 ** k * ypp(x0) for k in range(deg + 1)])
    A = mpmath.matrix(int(len(rows)), int(deg + 1))
    for i, row in enumerate(rows):
        nrm = max(abs(c) for c in row)
        for j, c in enumerate(row):
            A[i, j] = mpmath.mpc(str((c / nrm).real()), str((c / nrm).imag()))
    for j in range(A.cols):                       # column equilibration (a common null vector survives it)
        cn = mpmath.sqrt(sum(abs(A[i, j]) ** 2 for i in range(A.rows)))
        for i in range(A.rows): A[i, j] /= cn
    s = sorted(abs(v) for v in mpmath.svd_c(A, compute_uv=False))
    return len(rows), deg + 1, float(mpmath.log10(s[0] / s[-1]))

def half_u(U, K):
    taus = [1 - K(ri) for ri, m in U.roots()]
    u = prod([t - ti for ti in taus])
    c = U(t ** 2 - t).leading_coefficient() / (u * u(1 - t)).leading_coefficient()
    u = u * c.sqrt()
    z, rem = (K(t ** 2 - t) - t).quo_rem(u(1 - t))
    assert rem.norm(2) < C(10) ** (-100) * z.norm(2)
    return u, z

print('(A) Bethe test, entries "conditions/unknowns:log10(s_min/s_max)"; a common Wronskian would give about -200')
for d in [4, 5]:
    sols = load(sd + '/solutions_d%d.sobj' % d)
    for sgn in ['+', '-']:
        cand = {}
        for U, K in sols:
            U = R([C(a) for a in U]); K = R([C(a) for a in K])
            if ((K.leading_coefficient() / U.leading_coefficient()).real() > 0) != (sgn == '+'): continue
            g = U - K; V = (r - g - g ** 2) // (r * U)
            u, z = half_u(U, K)
            for nm, y in [('U', U), ('K', K), ('S', 2 * K - 1), ('U+K', U + K), ('V', V), ('g/r', g // r),
                          ('W/r', ((r * U).derivative() - 1) // r), ('u(tau)', u), ('z(tau)', z), ('tau*u', t * u), ('(tau-1)z', (t - 1) * z)]:
                cand.setdefault(nm, []).append(y)
        out = []
        for nm, ys in cand.items():
            n, k, lg = bethe(ys, 2 * ys[0].degree())
            out.append('%s %d/%d:%.0f' % (nm, n, k, lg))
        print('d=%d sign %s: ' % (d, sgn) + ', '.join(out)); sys.stdout.flush()

print('(B) number of distinct critical values (generic value: degree - 1)')
for d in [3, 4, 5]:
    sols = load(sd + '/solutions_d%d.sobj' % d)
    worst = {}
    for U, K in sols:
        U = R([C(a) for a in U]); K = R([C(a) for a in K]); S = 2 * K - 1; W = (r * U).derivative() - 1
        for nm, P in [('U', U), ('K', K), ('H=rU', r * U), ('UW', U * W), ('S^2-1-4r', S ** 2 - 1 - 4 * r)]:
            cv = [P(x0) for x0, m in P.derivative().roots()]
            distinct = []
            for v in cv:
                if all(abs(v - w) > C(10) ** (-30) * (1 + abs(v)) for w in distinct): distinct.append(v)
            worst[nm] = min(worst.get(nm, 10 ** 6), len(distinct))
    print('d=%d: smallest number of distinct critical values over all solutions: %s (degrees: U,K %d; H %d; UW, S^2-1-4r %d)' % (
        d, worst, d, d + 1, 2 * d))

# positive control for (A): the 5 planes of a Wronski fibre of Gr(2,5) over a random T (as in wronski_real.py)
import random
from sage.all import QQ
random.seed(1)
d = 4; n = d - 1
names = ['a%d' % i for i in range(n)] + ['b%d' % i for i in range(d + 1) if i != d - 1]
Sg = PolynomialRing(QQ, names); G = Sg.gens(); A = G[:n]; B = list(G[n:])
Rx = PolynomialRing(Sg, 'x'); x = Rx.gen()
T = Rx(1)
for k in range(d - 1):
    a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
    T *= (x - a) ** 2 + b ** 2
y = x ** n + sum(A[i] * x ** i for i in range(n))
bl = B[:d - 1] + [0] + B[d - 1:]
yt = sum(bl[i] * x ** i for i in range(d + 1))
I = Sg.ideal((y * yt.derivative() - y.derivative() * yt - T).list())
pts = I.variety(ComplexField(prec))
ys = [R([p[A[i]] for i in range(n)] + [1]) for p in pts] + [R([p[bl[i]] if bl[i] != 0 else 0 for i in range(d + 1)]) for p in pts]
nr, k, lg = bethe(ys, 2 * d)
print('positive control: %d planes of a Wronski fibre (Gr(2,5)), both basis polynomials: %d/%d:%.0f' % (len(pts), nr, k, lg))

# (C) universal combination of Wronskians: unknown constants c_ij (i < j) and an unknown polynomial T of degree
#     <= 2d+1 with sum c_ij Wr(N_i, N_j) = T for every solution of one sign, N = (1, r, U, K, rV). Wr(1, r) = 1 gives one
#     trivial null vector; any further null vector would be a universal Wronskian of a plane spanned by fixed
#     combinations of N (W = (rU)' - 1 is omitted: by (E) it is a combination of 1, U, K, rV).
import itertools
def wr(a, b): return a * b.derivative() - a.derivative() * b
for d in [4, 5]:
    sols = load(sd + '/solutions_d%d.sobj' % d)
    for sgn in ['+', '-']:
        rows = []
        for U, K in sols:
            U = R([C(a) for a in U]); K = R([C(a) for a in K])
            if ((K.leading_coefficient() / U.leading_coefficient()).real() > 0) != (sgn == '+'): continue
            g = U - K; V = (r - g - g ** 2) // (r * U)
            N = [R(1), r, U, K, r * V]
            Ws = [wr(N[i], N[j]) for i, j in itertools.combinations(range(len(N)), 2)]
            D = 2 * d + 1
            for k in range(D + 1):
                rows.append([C(w[k]) for w in Ws] + [C(-1 if kk == k else 0) for kk in range(D + 1)])
        A = mpmath.matrix(int(len(rows)), int(len(rows[0])))
        for i, row in enumerate(rows):
            nrm = max(abs(c) for c in row)
            for j, c in enumerate(row): A[i, j] = mpmath.mpc(str((c / nrm).real()), str((c / nrm).imag()))
        for j in range(A.cols):
            cn = mpmath.sqrt(sum(abs(A[i, j]) ** 2 for i in range(A.rows)))
            for i in range(A.rows): A[i, j] /= cn
        s = sorted(abs(v) for v in mpmath.svd_c(A, compute_uv=False))
        print('(C) d=%d sign %s: %d equations, %d unknowns; log10 of the 4 smallest singular values / largest: %s' % (
            d, sgn, A.rows, A.cols, [round(float(mpmath.log10(v / s[-1])), 1) for v in s[:4]]))
