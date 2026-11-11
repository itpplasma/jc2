# Chart variant of the modular decision (faster; see notes.md, "Method", variant C).
# usage: python3 decide_charts.py n p workdir [threads] [timeout_s] [m_from] [m_to]
# For m = 1..n substitute b_1 = ... = b_(m-1) = 0, b_m = 1 in the weighted-homogeneous conditions
# u_k(b, lam), 2n+2 <= k <= 4n+2, and test with msolve (exact F4 over GF(p)) whether the ideal in
# GF(p)[b_(m+1), ..., b_n, lam] is the unit ideal.  If all n charts give the unit ideal and
# u_k(0, lam) = c_k lam^k has c_k != 0 mod p for some k, the conditions have only the zero solution
# over the algebraic closure of GF(p), which implies: no solution over C.
# The free variables are written as powers x^e of new variables (function sub below); the ring is free over
# the subring of these powers, so this changes neither the ideal membership of 1 nor the rigor.
import sys, os, re, time, subprocess
from sage.all import GF, PolynomialRing, TermOrder
from common import series_u
n = int(sys.argv[1]); p = int(sys.argv[2]); wd = sys.argv[3]
thr = sys.argv[4] if len(sys.argv) > 4 else '1'
tmo = int(sys.argv[5]) if len(sys.argv) > 5 else 570
m_from = int(sys.argv[6]) if len(sys.argv) > 6 else 1
m_to = int(sys.argv[7]) if len(sys.argv) > 7 else n
assert p > 8 * n + 3
os.makedirs(wd, exist_ok=True)
CAP = '/home/ert/code/prompts/scripts/local-cap.sh'
F = GF(p); N = 4 * n + 2

def chart(m):
    names = ['b%d' % i for i in range(m + 1, n + 1)] + ['lam']
    w = list(range(1, n - m + 1)) + [1]
    R = PolynomialRing(F, len(names), names, order=TermOrder('wdegrevlex', tuple(w)))
    gs = R.gens(); lam = gs[-1]
    be = [R(0)] * m + [R(1)] + list(gs[:n - m])
    g = [R(0)] * (N + 1)
    for i, x in enumerate(be):
        for j, y in enumerate(be):
            g[i + j + 1] += x * y
    u = series_u(g, lam, N, F)
    gens = [u[k] for k in range(2 * n + 2, N + 1)]
    def sub(f):
        out = []
        for e, c in f.dict().items():
            mon = '*'.join('%s^%d' % (names[i], e[i] * w[i]) for i in range(len(names)) if e[i]) or '1'
            out.append('%d*%s' % (int(c), mon))
        return '+'.join(out)
    fn = os.path.join(wd, 'chart_n%d_m%d_p%d.ms' % (n, m, p))
    with open(fn, 'w') as fh:
        fh.write(','.join(names) + '\n%d\n' % p + ',\n'.join(sub(f) for f in gens) + '\n')
    return fn, len(names)

# b = 0: u_k(0, lam) = c_k lam^k
R0 = PolynomialRing(F, 1, ['lam']); lam0 = R0.gen()
u0 = series_u([R0(0)], lam0, N, F)
ck = [u0[k].coefficients()[0] if u0[k] != 0 else F(0) for k in range(2 * n + 2, N + 1)]
ok0 = any(c != 0 for c in ck)
print('n=%d p=%d b=0: u_k(0,lam)=c_k lam^k, some c_k nonzero mod p for 2n+2<=k<=4n+2: %s' % (n, p, ok0)); sys.stdout.flush()
allok = ok0; ttot = 0.0
for m in range(m_from, m_to + 1):
    fn, nv = chart(m)
    out = fn[:-3] + '.out'
    if os.path.exists(out): os.remove(out)
    t0 = time.time()
    cmd = ['/usr/bin/time', '-f', 'maxrss_kB %M', 'timeout', str(tmo), CAP, '--mem', '15G', 'msolve', '-g', '2', '-t', thr, '-f', fn, '-o', out]
    pr = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0; ttot += dt
    mm = re.search(r'maxrss_kB (\d+)', pr.stderr); rss = int(mm.group(1)) / 1e6 if mm else float('nan')
    if pr.returncode != 0 or not os.path.exists(out):
        print('n=%d p=%d chart m=%d (%d variables): NOT DECIDED (exit code %d: timeout or memory limit) after %.0fs, %.2f GB' % (n, p, m, nv, pr.returncode, dt, rss))
        allok = None if allok is not False else False
    else:
        body = [l.strip() for l in open(out) if not l.startswith('#') and l.strip()]
        unit = (body == ['[1]:'])
        print('n=%d p=%d chart m=%d (%d variables): unit ideal: %s (%.1fs, %.2f GB)' % (n, p, m, nv, unit, dt, rss))
        if not unit: allok = False
    sys.stdout.flush()
if m_from == 1 and m_to == n:
    if allok: print('n=%d p=%d VERDICT: no solution over C (rigorous; all %d charts unit ideal mod p; total %.1fs)' % (n, p, n, ttot))
    elif allok is False: print('n=%d p=%d VERDICT: the conditions have a nonzero solution mod p; nothing follows over QQ from this prime' % (n, p))
    else: print('n=%d p=%d VERDICT: undecided (resource limit)' % (n, p))
