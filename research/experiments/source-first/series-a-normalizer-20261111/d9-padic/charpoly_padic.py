# 2-adic Newton polygons of the characteristic polynomials of g_1 = u_1 - k_1 and u_1, ..., u_d over all
# solutions of (III) of exact degree d, from the complete homotopy solution list (../homotopy).
#
# Exact algebra (msolve over Q) is out of reach at d = 9, so the rational polynomials are recovered from the
# numerical solutions: Newton refinement to `digits` decimal digits, the product of (x - f(sol)) over all
# solutions in arb ball arithmetic, then recovery of the rational coefficients with one common denominator.
# The test (T): min over solutions of v_2(u_j) > j * max over solutions of v_2(u_1) for j >= 2 implies
# (U2) for every solution (v(u_j/u_1^j) > 0 for all j >= 2: the first Newton segment of U has length 1).
# Mode `ratios` decides (U2) per solution instead: the polynomials of q_j = u_j / u_1^j, j = 2..d, whose
# Newton polygons give the multiset of v_2(q_j(s)); (U2) fails exactly on solutions with some v_2(q_j) <= 0.
#
# usage: sage -python charpoly_padic.py d sols.txt.gz digits outdir [nproc [coords|ratios [parallel [jmin]]]]
import sys, os, gzip, json, time
from concurrent.futures import ProcessPoolExecutor   # a crashed worker raises instead of hanging
from sage.all import (ComplexField, RealField, ComplexBallField, PolynomialRing, ZZ, QQ, pari, matrix,
                      vector, gcd, infinity)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'all-n-structure'))
from padic_clusters import newton_radii

QPRIME = ZZ(2 ** 62 - 57)   # prime


def equations(u, k, d):
    """E_m, m = 1..2d: coefficient of r^m in 3(K^2 - K - r) - 2U(rU - r)'; u[0] = k[0] = 1."""
    E = []
    for m in range(1, 2 * d + 1):
        s = k[m] if m <= d else 0
        s += sum(k[i] * k[m - i] for i in range(max(1, m - d), min(m - 1, d) + 1))
        if m == 1:
            s -= 1
        t = sum((j + 1) * u[j] * u[m - j] for j in range(max(1, m - d), min(m, d) + 1))
        E.append(3 * s - 2 * t)
    return E


def jacobian(u, k, d, C):
    """d E_m / d (u_1..u_d, k_1..k_d)."""
    J = matrix(C, 2 * d, 2 * d)
    for m in range(1, 2 * d + 1):
        for l in range(1, d + 1):
            a = 0
            if l <= m and m - l <= d:
                a += (l + 1) * u[m - l]
            if 1 <= m - l <= d:
                a += (m - l + 1) * u[m - l]
            J[m - 1, l - 1] = -2 * a
            b = 3 if l == m else 0
            if 1 <= m - l <= d and l <= m - 1:
                b += 6 * k[m - l]
            J[m - 1, d + l - 1] = b
    return J


def unpack(x, d, C):
    return [C(1)] + list(x[:d]), [C(1)] + list(x[d:])


def refine(args):
    """Newton with precision doubling from the double-precision solution to `bits` bits."""
    x0, d, bits = args
    prec, x = 106, list(x0)
    while True:
        C = ComplexField(prec)
        x = [C(z) for z in x]
        steps = 1 if prec < bits else 3       # the third correction bounds the error of the second
        for _ in range(steps):
            u, k = unpack(x, d, C)
            dx = jacobian(u, k, d, C).solve_right(vector(C, equations(u, k, d)))
            x = [a - b for a, b in zip(x, dx)]
        if prec >= bits:
            break
        prec = min(2 * prec, bits)
    C = ComplexField(bits)
    u, k = unpack(x, d, C)
    res = max(abs(e) for e in equations(u, k, d))
    corr = max(abs(b) for b in dx)
    return x, float(res.log(10)) if res else -1e9, float(corr.log(10)) if corr else -1e9


def charpoly(args):
    """Worker wrapper: return plain data only, so no PARI object crosses the process boundary."""
    try:
        return charpoly_body(args)
    except Exception as ex:
        return dict(name=args[0], ok=False, reason='%s: %s' % (type(ex).__name__, str(ex)[:300]))


def charpoly_body(args):
    """Product of (x - v) over all v, rational coefficients recovered with one common denominator."""
    name, vals, bits, digits, log10_eps, den = args
    t0 = time.time()
    B = ComplexBallField(bits)
    R = PolynomialRing(B, 'x'); x = R.gen()
    eps = RealField(bits)(10) ** log10_eps          # error of each refined value (last Newton correction)
    if den is None:
        ps = [x - B(v).add_error(eps) for v in vals]
    else:                                           # value v / w^j, error propagated by the ball arithmetic
        ws, j = den
        ps = [x - B(v).add_error(eps) / B(w).add_error(eps) ** j for v, w in zip(vals, ws)]
    while len(ps) > 1:
        ps = [ps[i] * ps[i + 1] if i + 1 < len(ps) else ps[i] for i in range(0, len(ps), 2)]
    cs = ps[0].list()
    RF = RealField(bits)
    re = [RF(c.real().mid()) for c in cs]
    rad = [RF(c.real().rad()) for c in cs]
    im_max = max(abs(RF(c.imag().mid())) for c in cs)
    margin = digits // 8
    tol = RF(10) ** (-margin)
    L = ZZ(1)
    for c in reversed(re[:-1]):          # constant-term side carries the largest denominators
        y = L * c
        if abs(y - y.round()) < tol:
            continue
        # PARI's bestappr on a real or an exact fraction overflowed a 32 GiB stack for q4..q9 at d = 9 (job 4589139).
        # The same best approximation follows from rational reconstruction (half-gcd, small memory): with
        # N = Q^K and M = round(N frac(y)), the denominator b of y satisfies b M = small (mod N). Q is a 62-bit prime,
        # so gcd(b, N) = 1 unless Q divides b, in which case no fraction is found and the run fails closed.
        kabs = bits - (int(abs(y).log2()) + 1 if abs(y) >= 1 else 0) - 64    # bits of y after the binary point
        N = QPRIME ** (kabs // 62)
        M = ZZ((N * (y - y.floor())).round()) % N
        q = pari.bestappr(pari.Mod(M, N))
        if q.type() not in ('t_INT', 't_FRAC'):
            return dict(name=name, ok=False, reason='no rational coefficient within precision')
        L *= ZZ(pari.denominator(q))
        if abs(L * c - (L * c).round()) >= tol:
            return dict(name=name, ok=False, reason='no rational coefficient within precision')
    if max(L * e for e in rad) >= tol:
        return dict(name=name, ok=False, reason='precision: L * ball radius %.1f >= tol' % float(max(L * e for e in rad).log(10)))
    N = [ZZ((L * c).round()) for c in re]
    gap = min(-float((abs(L * c - n) + L * e).log(10)) for c, n, e in zip(re, N, rad))   # certified distance bound
    g = gcd(N); N = [n // g for n in N]
    F = PolynomialRing(ZZ, 'x')(N)
    vals2 = [infinity if a == 0 else ZZ(a).valuation(2) for a in N]
    return dict(name=name, ok=True, degree=int(F.degree()), max_digits=int(max(len(str(abs(a))) for a in N)),
                integer_gap_digits=gap, max_abs_imag=float(im_max.log(10)) if im_max else None,
                radii=[(str(a), int(b)) for a, b in newton_radii(vals2)], seconds=time.time() - t0,
                coeffs=[str(a) for a in N])


def main():
    d, path, digits, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    mode = sys.argv[6] if len(sys.argv) > 6 else 'coords'
    par = int(sys.argv[7]) if len(sys.argv) > 7 else nproc     # concurrent polynomials (memory)
    jmin = int(sys.argv[8]) if len(sys.argv) > 8 else 2         # ratios mode: only q_j with j >= jmin
    os.makedirs(out, exist_ok=True)
    pari.allocatemem(2 ** 30, 2 ** 35, silent=True)   # bestappr at 10^5 digits needs a large PARI stack
    bits = int(digits * 3.3220) + 64
    C53 = ComplexField(53)
    sols = []
    for line in gzip.open(path, 'rt'):
        a = [float(s) for s in line.split()]
        sols.append([C53(a[2 * j], a[2 * j + 1]) for j in range(2 * d)])
    t0 = time.time()
    with ProcessPoolExecutor(nproc) as pool:
        ref = list(pool.map(refine, [(s, d, bits) for s in sols], chunksize=4))
    xs = [r[0] for r in ref]
    print('d = %d: %d solutions, %d digits; refinement %.0f s; max log10 residual %.0f, max log10 last '
          'correction %.0f' % (d, len(xs), digits, time.time() - t0, max(r[1] for r in ref),
                               max(r[2] for r in ref)), flush=True)
    if mode == 'ratios':
        u1 = [x[0] for x in xs]
        funcs = [('q%d' % j, [x[j - 1] for x in xs], (u1, j)) for j in range(jmin, d + 1)]
    else:
        funcs = [('g1', [x[0] - x[d] for x in xs], None)] + \
                [('u%d' % j, [x[j - 1] for x in xs], None) for j in range(1, d + 1)]
    log10_eps = max(r[2] for r in ref) + 1
    with ProcessPoolExecutor(min(par, len(funcs))) as pool:
        res = list(pool.map(charpoly, [(n, v, bits, digits, log10_eps, w) for n, v, w in funcs]))
    summary = {}
    for r in res:
        with gzip.open(os.path.join(out, 'charpoly_d%d_%s_%d.txt.gz' % (d, r['name'], digits)), 'wt') as f:
            f.write('\n'.join(r.pop('coeffs', [])) + '\n')
        summary[r['name']] = r
        print(json.dumps(r), flush=True)
    if mode == 'ratios':
        for r in res:
            if r['ok']:
                bad = sum(m for a, m in r['radii'] if QQ(a) <= 0)
                print('%s: solutions with v_2(q_j) <= 0: %d of %d' % (r['name'], bad, len(xs)))
        if all(r['ok'] for r in res) and jmin == 2:
            nbad = sum(m for r in res for a, m in r['radii'] if QQ(a) <= 0)
            print('(U2) %s' % ('holds for every solution' if nbad == 0 else 'FAILS (see the counts above)'))
    elif all(r['ok'] for r in res):
        vmax1 = max(QQ(a) for a, _ in summary['u1']['radii'])
        print('max v(u_1) = %s' % vmax1)
        for j in range(2, d + 1):
            vmin = min(QQ(a) for a, _ in summary['u%d' % j]['radii']) if summary['u%d' % j]['radii'] else infinity
            print('j = %d: min v(u_j) = %s, j * max v(u_1) = %s, (T) %s' % (j, vmin, j * vmax1,
                                                                            'holds' if vmin > j * vmax1 else 'FAILS'))
    with open(os.path.join(out, 'summary_d%d_%d%s.json' % (d, digits, '_ratios' if mode == 'ratios' else '')), 'w') as f:
        json.dump(summary, f, indent=1)


if __name__ == '__main__':
    main()
