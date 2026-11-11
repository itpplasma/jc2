# Independent cross-check of one chart of decide_charts.py with other Groebner engines.
# usage: python3 crosscheck_chart.py n m p engine workdir     engine: singular (std, weighted order) | maple (Groebner:-Basis, tdeg)
# Chart m: b_1 = ... = b_(m-1) = 0, b_m = 1; ideal of u_k, 2n+2 <= k <= 4n+2, in GF(p)[b_(m+1..n), lam]; expected: unit ideal.
import sys, os, time, subprocess
from sage.all import GF, PolynomialRing, TermOrder
from common import series_u
n = int(sys.argv[1]); m = int(sys.argv[2]); p = int(sys.argv[3]); engine = sys.argv[4]; wd = sys.argv[5]
assert p > 8 * n + 3
F = GF(p); N = 4 * n + 2
names = ['b%d' % i for i in range(m + 1, n + 1)] + ['lam']
w = list(range(1, n - m + 1)) + [1]
R = PolynomialRing(F, len(names), names, order=TermOrder('wdegrevlex', tuple(w)))
gs = R.gens(); lam = gs[-1]
be = [R(0)] * m + [R(1)] + list(gs[:n - m])
g = [R(0)] * (N + 1)
for i, x in enumerate(be):
    for j, y in enumerate(be): g[i + j + 1] += x * y
u = series_u(g, lam, N, F)
gens = [u[k] for k in range(2 * n + 2, N + 1)]
t0 = time.time()
if engine == 'singular':
    G = R.ideal(gens).groebner_basis('libsingular:std')
    print('n=%d chart m=%d GF(%d) Singular std (weighted degrevlex): unit ideal: %s (%.1fs)' % (n, m, p, list(G) == [R(1)], time.time() - t0))
else:
    os.makedirs(wd, exist_ok=True)
    fn = os.path.join(wd, 'chart_n%d_m%d_p%d.mpl' % (n, m, p))
    def sub(f):
        return '+'.join('%d*%s' % (int(c), '*'.join('%s^%d' % (names[i], e[i] * w[i]) for i in range(len(names)) if e[i]) or '1') for e, c in f.dict().items())
    with open(fn, 'w') as fh:
        fh.write('with(Groebner):\nF := [%s]:\n' % ',\n'.join(sub(f) for f in gens))
        fh.write('G := Basis(F, tdeg(%s), characteristic=%d):\nprintf("RESULT %%a\\n", G);\n' % (','.join(names), p))
    pr = subprocess.run(['maple', '-q', fn], capture_output=True, text=True)
    res = [l for l in pr.stdout.split('\n') if l.startswith('RESULT')]
    print('n=%d chart m=%d GF(%d) Maple Groebner:-Basis (tdeg, variables as weighted powers): %s -> unit ideal: %s (%.1fs)'
          % (n, m, p, res[0][:40] if res else 'no result: ' + pr.stderr[:200], bool(res) and res[0].strip() == 'RESULT [1]', time.time() - t0))
