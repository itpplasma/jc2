# Second kind of GGV's normal form (mu3 != 0), exact over QQ with a weighted ordering.
# Conditions as in kindS.sage (GGV 2013, equations (3.8), (3.9), mu3 = 2): unknowns mu2, mu1, a3, c3..c_(n+1);
# a_k = 0 for 2n+3 <= k <= 4n+4.  Scaling y -> t y makes a_k weighted homogeneous of weight k for the weights
# mu2: 1, mu1: 2, a3: 3, c_i: i.  Since mu0 = -mu1 mu2/2, a Keller-relevant solution needs mu1 != 0.
# The script asks Singular for a standard basis G of the ideal I of the conditions up to weight 2N (for a
# weighted homogeneous ideal this decides membership in weight <= 2N) and tests mu1^N in I, mu1^(N-1) in I.
# mu1^N in I proves that mu1 = 0 on every polynomial solution.
# usage: python3 kindS_weighted.py n N [std|modstd] [timeout_seconds] [characteristic] [--free-c2]   (n = 1, 2, 3: N = 4, 8, 14)
# With a prime characteristic the result is evidence only: membership modulo p does not lift to QQ.
import sys, subprocess, time
from sage.all import QQ, PolynomialRing, TermOrder

def conditions(n, base=QQ, free_c2=False):
    # free_c2: keep c2 = q1''(0)/2 as an unknown of weight 2. GGV's printed (3.9) forces c2 = 0, but its own
    # derivation from (3.5), (3.6) gives mu3 A''(0) = -6 mu1 without the q1'' term (independent/review.md).
    N = 4 * n + 4
    lo = ['mu2', 'mu1', 'c2', 'a3'] if free_c2 else ['mu2', 'mu1', 'a3']
    names = lo + ['c%d' % i for i in range(3, n + 2)]
    wts = ([1, 2, 2, 3] if free_c2 else [1, 2, 3]) + list(range(3, n + 2))
    S = PolynomialRing(base, names, order=TermOrder('wdegrevlex', wts)); g = S.gens_dict()
    mu2, mu1, a3 = g['mu2'], g['mu1'], g['a3']; mu3 = S(2); mu0 = -mu1 * mu2 / 2
    q = [S(2), S(0), g['c2'] if free_c2 else S(0)] + [g['c%d' % i] for i in range(3, n + 2)] + [S(0)] * (N + 2)
    a = [S(-1), mu2, -3 * mu1 / 2, a3]
    def conv(f, h, k): return sum(f[i] * h[k - i] for i in range(0, k + 1) if i < len(f) and k - i < len(h))
    def coeff_k(k, ak):
        A = a + [ak]
        def Wc(i): return (A[i] if i < len(A) else 0) - conv(q, q, i) / 4 + mu3 * q[i] / 4 - (mu2 / 6 if i == 1 else 0)
        def Tc(i): return mu3 * q[i] / 4 - (mu2 / 6 if i == 1 else 0)
        lhs = 6 * sum(Wc(i) * Wc(k - i) for i in range(0, k + 1))
        yaa = 4 * sum((A[i] if i < len(A) else 0) * (k - i) * (A[k - i] if k - i < len(A) else 0) for i in range(0, k + 1))
        rhs = yaa + 6 * sum(Tc(i) * Tc(k - i) for i in range(0, k + 1)) - mu2 * conv(q, q, k - 1) \
            + (3 * mu1 * q[k - 2] if k >= 2 else 0) - (6 * mu0 if k == 3 else 0)
        return lhs - rhs
    for k in range(4, N + 1):
        e0 = coeff_k(k, S(0)); e1 = coeff_k(k, S(1)) - e0      # linear in a_k
        assert e1 == 4 * (k - 3)
        a.append(-e0 / e1)
    return S, wts, names, [a[k] for k in range(2 * n + 3, N + 1)]

if __name__ == '__main__':
    free_c2 = '--free-c2' in sys.argv
    argv = [a for a in sys.argv if not a.startswith('--')]
    n = int(argv[1]); N = int(argv[2])
    modstd = len(argv) > 3 and argv[3] == 'modstd'
    tmo = argv[4] if len(argv) > 4 else '110'
    char = int(argv[5]) if len(argv) > 5 else 0
    S, wts, names, conds = conditions(n, free_c2=free_c2)
    for k, f in zip(range(2 * n + 3, 4 * n + 5), conds):       # weighted homogeneity
        assert {sum(w * e for w, e in zip(wts, m.exponents()[0])) for m in f.monomials()} == {k}
    prog = 'LIB "modstd.lib";\n' if modstd else ''
    prog += 'ring R=%d,(%s),wp(%s);\noption(redSB);%s\n' % (char, ','.join(names), ','.join(map(str, wts)), '' if modstd else ' degBound=%d;' % (2 * N))
    prog += 'ideal I=\n' + ',\n'.join(str(f * f.denominator()) for f in conds) + ';\n'
    prog += 'ideal G=%s(I);\n' % ('modStd' if modstd else 'std')
    prog += 'printf("basis: %s elements, largest weight %s", size(G), deg(G[size(G)]));\n'
    prog += 'printf("mu1^%d in I: %%s;  mu1^%d in I: %%s", reduce(mu1^%d,G)==0, reduce(mu1^%d,G)==0);\n' % (N, N - 1, N, N - 1)
    prog += 'int k; for (k = 1; k <= %d; k++) { if (reduce(mu1^k,G)==0) { break; } } printf("least k <= %d with mu1^k in I: %%s", k);\nquit;\n' % (N, N)
    t0 = time.time()
    pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
    out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
    print('n=%d%s: %d conditions of weights %d..%d in %s, weights %s; %s over %s%s: %s  (exit %d, %.0fs)' % (
        n, ', c2 free' if free_c2 else '', len(conds), 2 * n + 3, 4 * n + 4, names, wts, 'modStd' if modstd else 'std', 'QQ' if char == 0 else 'GF(%d), evidence only' % char, '' if modstd else ' up to weight %d' % (2 * N),
        out if out else 'no result', pr.returncode, time.time() - t0))
