# Exact data over QQ for the conditions u_k(b), lam = 1 (Singular std over QQ, deterministic):
#  - the square subsystem of the first n conditions: number of solutions, eliminant of b_1^2, its factorization
#  - the norm (product over these solutions) of every further condition u_k, factored
#  - scan of primes: for which p (8n+3 < p < pmax) does the full system have a solution mod p
# usage: python3 structure_b_exact.py nmax pmax [nmax_norm]   (norms over QQ only for n <= nmax_norm, default 2)
import sys, time
from sage.all import QQ, GF, PolynomialRing, matrix, factor, primes, gcd, ZZ
from common import conditions_beta
nmax = int(sys.argv[1]); pmax = int(sys.argv[2]); nmax_norm = int(sys.argv[3]) if len(sys.argv) > 3 else 2
for n in range(1, nmax + 1):
    t0 = time.time()
    R, w, u, gens = conditions_beta(n, QQ, homog=False)
    ks = list(range(2 * n + 2, 4 * n + 3))
    if n == 1:
        for k, f in zip(ks, gens):
            print('n=1: u_%d = %s' % (k, f.factor()))
    if n <= nmax_norm:
        I = R.ideal(R.ideal(gens[:n]).groebner_basis('libsingular:std'))
        Bm = I.normal_basis(); nb = len(Bm); idx = {m: i for i, m in enumerate(Bm)}
        def mulmat(f):
            M = matrix(QQ, nb, nb)
            for i, m in enumerate(Bm):
                h = I.reduce(f * m)
                for c, mon in zip(h.coefficients(), h.monomials()): M[i, idx[mon]] = c
            return M
        b1 = R.gens()[0]
        cp = mulmat(b1 * b1).charpoly('B')
        fac = cp.factor()
        print('n=%d: first %d conditions (k=%d..%d): %d solutions with multiplicity over QQ; characteristic polynomial of b_1^2: factor (degree, multiplicity) %s'
              % (n, n, ks[0], ks[n - 1], nb, sorted((f.degree(), e) for f, e in fac)))
        norms = []
        for k, f in zip(ks[n:], gens[n:]):
            N = mulmat(f).det(); norms.append(N)
            print('   norm of u_%d on these solutions: %s' % (k, factor(N) if N != 0 else 0))
        num_gcd = gcd([ZZ(N.numerator()) for N in norms])
        print('   gcd of the numerators of these norms: %s' % (factor(num_gcd),))
    bad = []
    for p in primes(8 * n + 4, pmax):
        Rp, wp, up, gp = conditions_beta(n, GF(p), homog=False)
        if list(Rp.ideal(gp).groebner_basis('libsingular:std')) != [Rp(1)]: bad.append(p)
    print('n=%d: primes 8n+3 < p < %d for which the full system has a solution mod p: %s' % (n, pmax, bad))
    print('   (%.1fs)' % (time.time() - t0)); sys.stdout.flush()
