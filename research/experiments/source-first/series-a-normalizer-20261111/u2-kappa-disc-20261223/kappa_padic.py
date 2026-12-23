# 2-adic orbit data of all solutions of exact degree d of the kappa family
#     K^2 - K - r = kappa U (rU - r)',   U(0) = K(0) = 1,   deg U = deg K = d,   kappa = a/b rational,
# from a complete numerical solution list (track.py), without msolve.
#
# 1. Newton refinement of every solution to `digits` decimal digits (precision doubling).
# 2. Shape-lemma parametrization in the primitive element x = u_1 (all u_1 values must be distinct):
#        w(x) = prod_s (x - u_1(s)),   V_c(x) = sum_s c(s) prod_{t != s} (x - u_1(t)),
#    so c(s) = V_c(u_1(s)) / w'(u_1(s)) for every coordinate c. w and V_c are invariant under Gal(Qbar/Q)
#    when the solution list is Galois-stable, hence in Q[x]. They are computed by a product tree in ball
#    arithmetic and their rational coefficients are recovered with one common denominator per polynomial.
#    A failed recovery means insufficient precision or an incomplete list.
# 3. As in ../all-n-structure/padic_clusters.py: pari factorpadic of w (one factor phi = one orbit under
#    Gal(Qbar_2/Q_2)), coordinates in Q_2[x]/(phi), v(h) = v_2(norm h) / deg phi, Newton polygons of U, K and
#    S = 2K - 1, and the 2-adic residual of all 2d equations (+Infinity = zero to the working precision).
# 4. (U2) per orbit: the first segment of the Newton polygon of U has length 1, that is
#    v(u_j) > j v(u_1) for all j = 2..d.
# Output lines per orbit use the format of ../all-n-structure/padic_clusters_d7.log.
#
# usage: sage -python kappa_padic.py d kappa sols.txt.gz digits padic_prec outdir [nproc]
import sys, os, gzip, json, time
from multiprocessing import Pool
from sage.all import (ComplexField, RealField, ComplexBallField, PolynomialRing, ZZ, QQ, pari, matrix, vector,
                      gcd, lcm, infinity)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'all-n-structure'))
from padic_clusters import newton_radii


def equations(u, k, d, a, b):
    """E_m, m = 1..2d: coefficient of r^m in b (K^2 - K - r) - a U (rU - r)'; u[0] = k[0] = 1."""
    E = []
    for m in range(1, 2 * d + 1):
        s = k[m] if m <= d else 0
        s += sum(k[i] * k[m - i] for i in range(max(1, m - d), min(m - 1, d) + 1))
        if m == 1:
            s -= 1
        t = sum((j + 1) * u[j] * u[m - j] for j in range(max(1, m - d), min(m, d) + 1))
        E.append(b * s - a * t)
    return E


def jacobian(u, k, d, a, b, C):
    J = matrix(C, 2 * d, 2 * d)
    for m in range(1, 2 * d + 1):
        for l in range(1, d + 1):
            i = m - l
            if 0 <= i <= d:
                w = (i + 1) * u[i] if i >= 1 else 0
                J[m - 1, l - 1] = -a * (w + (l + 1) * u[i])
                J[m - 1, d + l - 1] = b * (2 * k[i] - (1 if i == 0 else 0))
    return J


def unpack(x, d, C):
    return [C(1)] + list(x[:d]), [C(1)] + list(x[d:])


def refine(args):
    x0, d, a, b, bits = args
    prec, x = 106, list(x0)
    while True:
        C = ComplexField(prec)
        x = [C(z) for z in x]
        steps = 3 if prec == 106 else (1 if prec < bits else 2)
        for _ in range(steps):
            u, k = unpack(x, d, C)
            dx = jacobian(u, k, d, a, b, C).solve_right(vector(C, equations(u, k, d, a, b)))
            x = [p - q for p, q in zip(x, dx)]
        if prec >= bits:
            break
        prec = min(2 * prec, bits)
    C = ComplexField(bits)
    u, k = unpack(x, d, C)
    res = max(abs(e) for e in equations(u, k, d, a, b))
    corr = max(abs(q) for q in dx)
    return x, float(res.log(10)) if res else -1e9, float(corr.log(10)) if corr else -1e9


def recover(cs, bits, digits):
    """rational numbers from complex balls cs with one common denominator; None if not possible."""
    RF = RealField(bits)
    re = [RF(c.real().mid()) for c in cs]
    rad = [RF(c.real().rad()) for c in cs]
    im = max(abs(RF(c.imag().mid())) + RF(c.imag().rad()) for c in cs)
    margin = digits // 8
    tol = RF(10) ** (-margin)
    L = ZZ(1)
    for c in reversed(re):
        y = L * c
        if abs(y - y.round()) < tol:
            continue
        q = pari.bestappr(pari(y), pari(10) ** ((digits - margin) // 2))
        L *= ZZ(pari.denominator(q))
        if abs(L * c - (L * c).round()) >= tol:
            return None, 'no rational coefficient within precision'
    if max(L * e for e in rad) >= tol:
        return None, 'precision: L * ball radius too large'
    gap = min(-float((abs(L * c - (L * c).round()) + L * e).log(10)) for c, e in zip(re, rad))
    return [QQ(ZZ((L * c).round())) / L for c in re], dict(den_digits=len(str(L)), gap_digits=gap,
                                                            imag_log10=float(im.log(10)) if im else None)


def tree(args):
    """(name, list of values c(s) or None) -> rational coefficients of V_c (or of w for None)."""
    name, xs, cv, bits, digits, log10_eps = args
    t0 = time.time()
    B = ComplexBallField(bits)
    R = PolynomialRing(B, 'x'); x = R.gen()
    eps = RealField(bits)(10) ** log10_eps
    P = [x - B(v).add_error(eps) for v in xs]
    N = [R(B(c).add_error(eps)) for c in cv] if cv is not None else None
    while len(P) > 1:
        P2, N2 = [], []
        for i in range(0, len(P), 2):
            if i + 1 < len(P):
                P2.append(P[i] * P[i + 1])
                if N is not None:
                    N2.append(N[i] * P[i + 1] + N[i + 1] * P[i])
            else:
                P2.append(P[i])
                if N is not None:
                    N2.append(N[i])
        P, N = P2, (N2 if N is not None else None)
    poly = P[0] if cv is None else N[0]
    co, info = recover(poly.list(), bits, digits)
    if co is None:
        return dict(name=name, ok=False, reason=info)
    h = max(max(len(str(abs(c.numerator()))), len(str(c.denominator()))) for c in co)
    info.update(name=name, ok=True, degree=len(co) - 1, height_digits=h, seconds=time.time() - t0,
                coeffs=[str(c) for c in co])
    return info


def val(h, m):
    if pari.lift(h) == 0:
        return infinity
    n = pari.norm(h)
    if n == 0:
        return infinity
    return QQ(pari.valuation(n, 2)) / m


def main():
    d, kap, path, digits, N2 = int(sys.argv[1]), QQ(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    out = sys.argv[6]; nproc = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    os.makedirs(out, exist_ok=True)
    a, b = kap.numerator(), kap.denominator()
    bits = int(digits * 3.3220) + 64
    tag = 'd%d_kappa%s_%d' % (d, str(kap).replace('/', 'o'), digits)
    C53 = ComplexField(53)
    sols = []
    for line in gzip.open(path, 'rt'):
        v = [float(s) for s in line.split()]
        sols.append([C53(v[2 * j], v[2 * j + 1]) for j in range(2 * d)])
    t0 = time.time()
    with Pool(nproc) as pool:
        ref = pool.map(refine, [(s, d, a, b, bits) for s in sols], chunksize=2)
    xs = [r[0] for r in ref]
    n = len(xs)
    u1 = [x[0] for x in xs]
    sep = min(abs(u1[i] - u1[j]) for i in range(n) for j in range(i + 1, n))
    log_eps = max(r[2] for r in ref) + 1
    print('d = %d, kappa = %s (v_2 = %s): %d solutions, %d digits; refinement %.0f s; max log10 residual %.0f, '
          'max log10 last correction %.0f; min |u_1(s) - u_1(t)| = %.2e; min |u_d| = %.2e'
          % (d, kap, kap.valuation(2), n, digits, time.time() - t0, max(r[1] for r in ref),
             max(r[2] for r in ref), float(sep), float(min(abs(x[d - 1]) for x in xs))), flush=True)
    coords = [('u%d' % j, j - 1) for j in range(2, d + 1)] + [('k%d' % j, d + j - 1) for j in range(2, d + 1)]
    jobs = [('w', u1, None, bits, digits, log_eps)] + [(nm, u1, [x[i] for x in xs], bits, digits, log_eps) for nm, i in coords]
    t1 = time.time()
    with Pool(min(nproc, len(jobs))) as pool:
        res = pool.map(tree, jobs, chunksize=1)
    S = {r['name']: r for r in res}
    for r in res:
        print('  %s: %s' % (r['name'], json.dumps({k: v for k, v in r.items() if k != 'coeffs'})), flush=True)
    print('  parametrization %.0f s' % (time.time() - t1), flush=True)
    with gzip.open(os.path.join(out, 'param_%s.json.gz' % tag), 'wt') as f:
        json.dump({k: v.get('coeffs') for k, v in S.items()}, f)
    if not all(r['ok'] for r in res):
        print('RECOVERY FAILED'); return
    P = PolynomialRing(QQ, 'x')
    w = P([QQ(c) for c in S['w']['coeffs']])
    W = (w * lcm([c.denominator() for c in w.list()])).change_ring(ZZ)
    W = W // gcd(W.list())
    print('  w: degree %d, squarefree %s, integer height %d digits' % (w.degree(), w.gcd(w.derivative()).degree() == 0,
                                                                       max(len(str(abs(c))) for c in W.list())))
    t2 = time.time()
    fac = pari.factorpadic(pari(W), 2, N2)
    print('  factorpadic %.0f s, %d factors' % (time.time() - t2, len(fac[0])), flush=True)
    V = {nm: P([QQ(c) for c in S[nm]['coeffs']]) for nm, _ in coords}
    wp = w.derivative()
    rows = []
    for i in range(len(fac[0])):
        phi = fac[0][i]; m = int(pari.poldegree(phi))
        X = pari.Mod(pari('x'), phi)
        ev = lambda poly: pari.subst(pari(poly), 'x', X)
        wpX = ev(wp)
        u = [X * 0 + 1, X] + [ev(V['u%d' % j]) / wpX for j in range(2, d + 1)]
        k = [X * 0 + 1, 1 + 2 * pari(kap) * X] + [ev(V['k%d' % j]) / wpX for j in range(2, d + 1)]
        E = equations(u, k, d, pari(a), pari(b))
        scale = min([val(y, m) for y in u[1:] + k[1:]] + [QQ(0)])
        resv = min(val(e, m) for e in E) - 2 * scale
        vu = [val(y, m) for y in u]; vk = [val(y, m) for y in k]
        Sk = [2 * k[0] - 1] + [2 * y for y in k[1:]]
        vs = [val(y, m) for y in Sk]
        q = kap * (d + 1)
        if q.is_square():
            rho = k[d] / u[d]; sq = q.sqrt()
            sgn = '+' if pari.lift(rho - pari(sq)) == 0 or val(rho - pari(sq), m) > N2 / 2 else '-'
        else:
            sgn = 'both signs, half each'
        u2 = all(vu[j] > j * vu[1] for j in range(2, d + 1))
        rows.append((m, vu, vk, vs, resv, u2, sgn))
        print('  factor of degree %d (sign %s): v(u_j) %s | v(k_j) %s   [equation residual valuation >= %s]' % (
            m, sgn, [str(y) for y in vu[1:]], [str(y) for y in vk[1:]], resv))
        print('      zeros (v(r), mult): U %s  K %s  S %s   (U2) %s' % (
            [(str(y), c) for y, c in newton_radii(vu)], [(str(y), c) for y, c in newton_radii(vk)],
            [(str(y), c) for y, c in newton_radii(vs)], 'holds' if u2 else 'FAILS'), flush=True)
    tot = sum(r[0] for r in rows)
    nfail = sum(r[0] for r in rows if not r[5])
    print('SUMMARY d = %d kappa = %s v_2(kappa) = %s: %d solutions in %d orbits; (U2) fails on %d; '
          'min v_2 of the innermost zero of U = %s; min equation residual valuation %s; total %.0f s' % (
              d, kap, kap.valuation(2), tot, len(rows), nfail, min(newton_radii(r[1])[0][0] for r in rows),
              min(r[4] for r in rows), time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
