# Check of (U2) that uses neither the parametrization nor factorpadic of kappa_padic.py.
# (U2) for one solution <=> v_2(q_j) > 0 for j = 2..d, where q_j = u_j / u_1^j (the first Newton segment of U
# has length 1). For each j the characteristic polynomial prod_s (x - q_j(s)) over all solutions is recovered
# in Q[x] from the refined numerical solutions; its 2-adic Newton polygon gives the multiset of v_2(q_j(s)).
# Prints, per j, the multiset and the number of solutions with v_2(q_j) <= 0.
# usage: sage -python ratio_test.py d kappa sols.txt.gz digits [nproc]
import sys, os, time
from multiprocessing import Pool
from sage.all import ComplexField, QQ, ZZ, PolynomialRing, gcd, infinity
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'all-n-structure'))
from kappa_padic import refine, tree
from padic_clusters import newton_radii
import gzip


def main():
    d, kap, path, digits = int(sys.argv[1]), QQ(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    a, b = kap.numerator(), kap.denominator()
    bits = int(digits * 3.3220) + 64
    C53 = ComplexField(53)
    sols = [[C53(float(v[2 * j]), float(v[2 * j + 1])) for j in range(2 * d)]
            for v in (line.split() for line in gzip.open(path, 'rt'))]
    t0 = time.time()
    with Pool(nproc) as pool:
        ref = pool.map(refine, [(s, d, a, b, bits) for s in sols], chunksize=2)
    xs = [r[0] for r in ref]
    # relative error of q_j is at most (j + 1) times the relative error of the coordinates
    log_eps = max(r[2] for r in ref) + 1 + float(max(abs(x[j]) for x in xs for j in range(d)).log(10)) \
        - float(min(abs(x[j]) for x in xs for j in range(d)).log(10)) * (d + 1)
    print('d = %d, kappa = %s (v_2 = %s): %d solutions, %d digits, refinement %.0f s, ball error 10^%.0f'
          % (d, kap, kap.valuation(2), len(xs), digits, time.time() - t0, log_eps), flush=True)
    jobs = [('q%d' % j, [x[j - 1] / x[0] ** j for x in xs], None, bits, digits, log_eps) for j in range(2, d + 1)]
    with Pool(min(nproc, len(jobs))) as pool:
        res = pool.map(tree, jobs, chunksize=1)
    for r in res:
        if not r['ok']:
            print('  %s: recovery failed (%s)' % (r['name'], r['reason'])); continue
        co = [QQ(c) for c in r['coeffs']]
        den = 1
        for c in co: den = den * c.denominator() // gcd(den, c.denominator())
        N = [ZZ(c * den) for c in co]
        vals = [infinity if c == 0 else c.valuation(2) for c in N]
        rad = newton_radii(vals)
        bad = sum(m for v, m in rad if v <= 0)
        print('  %s: height %d digits, gap %.0f digits; v_2(q_j) over all solutions %s; solutions with v_2(q_j) <= 0: %d'
              % (r['name'], r['height_digits'], r['gap_digits'], [(str(v), m) for v, m in rad], bad), flush=True)


if __name__ == '__main__':
    main()
