# 2-adic orbit data of the limit equation
#     (L)  K^2 - K - r = mu r V (r^2 V)',   V(0) = K(0) = 1,   deg V = d - 1,   deg K = d   (k_1 = 1),
# obtained from the solutions of the kappa family at a small kappa (track.py), without msolve.
# 1. For each solution (U, K) at kappa: rho = zero of U of smallest modulus, V = U / (1 - r/rho),
#    mu = kappa / rho^2; Newton on (L) in the unknowns v_1..v_(d-1), k_2..k_d, mu; duplicates removed.
# 2. Refinement to `digits` digits, shape-lemma parametrization in x = mu, rational recovery, pari factorpadic,
#    as in kappa_padic.py. Printed per orbit: size, v_2(mu), zeros of V and K as (v_2(r), multiplicity), the
#    2-adic residual of (L), and the predicted radius v_2(rho_1) = (v_2(kappa) - v_2(mu))/2 of the innermost
#    zero of U for small kappa.
# usage: sage -python limit_padic.py d kappa_small sols.txt.gz digits padic_prec [nproc]
import sys, os, gzip, json, time
from multiprocessing import Pool
import numpy as np
from sage.all import ComplexField, QQ, ZZ, PolynomialRing, pari, matrix, vector, gcd, lcm, infinity
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'all-n-structure'))
from kappa_padic import tree, val
from padic_clusters import newton_radii


def eqs_L(v, k, mu, d):
    """coefficients r^2..r^2d of K^2 - K - r - mu r V (r^2 V)'; v[0] = k[0] = k[1] = 1."""
    E = []
    for m in range(2, 2 * d + 1):
        s = k[m] if m <= d else 0
        s += sum(k[i] * k[m - i] for i in range(max(1, m - d), min(m - 1, d) + 1))
        t = sum((j + 2) * v[i] * v[m - 2 - i] for i in range(max(0, m - 2 - (d - 1)), min(m - 2, d - 1) + 1)
                for j in [m - 2 - i])
        E.append(s - mu * t)
    return E


def jac_L(v, k, mu, d, C):
    n = 2 * d - 1
    J = matrix(C, n, n)
    for m in range(2, 2 * d + 1):
        row = m - 2
        for l in range(1, d):
            i = m - 2 - l
            if 0 <= i <= d - 1:
                J[row, l - 1] = -mu * (m + 2) * v[i]
        for l in range(2, d + 1):
            i = m - l
            if 0 <= i <= d:
                J[row, d - 1 + l - 2] = 2 * k[i] - (1 if i == 0 else 0)
        J[row, n - 1] = -sum((j + 2) * v[i] * v[m - 2 - i] for i in range(max(0, m - 2 - (d - 1)), min(m - 2, d - 1) + 1)
                             for j in [m - 2 - i])
    return J


def unpack(x, d, C):
    return [C(1)] + list(x[:d - 1]), [C(1), C(1)] + list(x[d - 1:2 * d - 2]), x[2 * d - 2]


def refine(args):
    x0, d, bits = args
    prec, x = 53, list(x0)
    while True:
        C = ComplexField(prec)
        x = [C(z) for z in x]
        steps = 8 if prec == 53 else (1 if prec < bits else 2)
        for _ in range(steps):
            v, k, mu = unpack(x, d, C)
            dx = jac_L(v, k, mu, d, C).solve_right(vector(C, eqs_L(v, k, mu, d)))
            x = [p - q for p, q in zip(x, dx)]
        if prec >= bits:
            break
        prec = min(2 * prec, bits)
    C = ComplexField(bits)
    v, k, mu = unpack(x, d, C)
    res = max(abs(e) for e in eqs_L(v, k, mu, d))
    corr = max(abs(q) for q in dx)
    return x, float(res.log(10)) if res else -1e9, float(corr.log(10)) if corr else -1e9


def start_points(path, d, kap):
    A = np.array([[float(s) for s in line.split()] for line in gzip.open(path, 'rt')])
    X = A[:, 0:4 * d:2] + 1j * A[:, 1:4 * d:2]
    out = []
    for x in X:
        U = np.concatenate([[1], x[:d]]); K = np.concatenate([[1], x[d:]])
        roots = np.roots(U[::-1])
        rho = roots[np.argmin(np.abs(roots))]
        V = [0j] * d                         # U = (1 - r/rho) V, deflated from the top (stable for small rho)
        V[d - 1] = -rho * U[d]
        for j in range(d - 1, 0, -1):
            V[j - 1] = rho * (V[j] - U[j])
        V = [v / V[0] for v in V]
        out.append(list(V[1:]) + list(K[2:]) + [kap / rho ** 2])
    return out


def main():
    d, kap, path, digits, N2 = int(sys.argv[1]), float(QQ(sys.argv[2])), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    nproc = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    bits = int(digits * 3.3220) + 64
    st = start_points(path, d, kap)
    t0 = time.time()
    with Pool(nproc) as pool:
        ref = pool.map(refine, [(s, d, 200) for s in st], chunksize=2)
    C = ComplexField(200)
    uniq = []
    for x, res, corr in ref:
        if res > -40:
            continue
        if all(max(abs(p - q) / max(abs(p), abs(q), 1e-30) for p, q in zip(x, y)) > 1e-20 for y in uniq):
            uniq.append(x)
    print('d = %d, kappa = %s: %d starting points, %d distinct solutions of (L) after Newton (%d did not converge)'
          % (d, sys.argv[2], len(st), len(uniq), sum(1 for r in ref if r[1] > -40)), flush=True)
    with Pool(nproc) as pool:
        ref = pool.map(refine, [(x, d, bits) for x in uniq], chunksize=2)
    xs = [r[0] for r in ref]; n = len(xs)
    mus = [x[2 * d - 2] for x in xs]
    sep = min(abs(mus[i] - mus[j]) for i in range(n) for j in range(i + 1, n))
    log_eps = max(r[2] for r in ref) + 1
    print('  refinement to %d digits: %.0f s, max log10 residual %.0f, min |mu(s) - mu(t)| = %.2e'
          % (digits, time.time() - t0, max(r[1] for r in ref), float(sep)), flush=True)
    coords = [('v%d' % j, j - 1) for j in range(1, d)] + [('k%d' % j, d - 1 + j - 2) for j in range(2, d + 1)]
    jobs = [('w', mus, None, bits, digits, log_eps)] + [(nm, mus, [x[i] for x in xs], bits, digits, log_eps) for nm, i in coords]
    with Pool(min(nproc, len(jobs))) as pool:
        res = pool.map(tree, jobs, chunksize=1)
    S = {r['name']: r for r in res}
    for r in res:
        print('  %s: %s' % (r['name'], json.dumps({k: v for k, v in r.items() if k not in ('coeffs',)})), flush=True)
    if not all(r['ok'] for r in res):
        print('RECOVERY FAILED'); return
    P = PolynomialRing(QQ, 'x')
    w = P([QQ(c) for c in S['w']['coeffs']])
    W = (w * lcm([c.denominator() for c in w.list()])).change_ring(ZZ); W = W // gcd(W.list())
    fac = pari.factorpadic(pari(W), 2, N2)
    wp = w.derivative()
    rows = {}
    for i in range(len(fac[0])):
        phi = fac[0][i]; m = int(pari.poldegree(phi)); X = pari.Mod(pari('x'), phi)
        ev = lambda poly: pari.subst(pari(poly), 'x', X)
        wpX = ev(wp)
        V = [X * 0 + 1] + [ev(P([QQ(c) for c in S['v%d' % j]['coeffs']])) / wpX for j in range(1, d)]
        K = [X * 0 + 1, X * 0 + 1] + [ev(P([QQ(c) for c in S['k%d' % j]['coeffs']])) / wpX for j in range(2, d + 1)]
        resv = min(val(e, m) for e in eqs_L(V, K, X, d))
        vv = [val(y, m) for y in V]; vk = [val(y, m) for y in K]; vm = val(X, m)
        key = (str(vm), str([(str(y), c) for y, c in newton_radii(vv)]), str([(str(y), c) for y, c in newton_radii(vk)]))
        rows.setdefault(key, [0, infinity]); rows[key][0] += m; rows[key][1] = min(rows[key][1], resv)
    print('  %d solutions of (L) in %d orbits; total %.0f s' % (sum(r[0] for r in rows.values()), len(fac[0]), time.time() - t0))
    for (vm, zv, zk), (cnt, resv) in sorted(rows.items(), key=lambda t: -t[1][0]):
        print('   %3d solutions: v(mu) = %s, zeros of V (v(r), mult) = %s, zeros of K = %s, residual valuation >= %s'
              % (cnt, vm, zv, zk, resv), flush=True)


if __name__ == '__main__':
    main()
