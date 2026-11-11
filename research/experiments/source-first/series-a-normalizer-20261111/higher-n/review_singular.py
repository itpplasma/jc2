# Reviewer's reproduction with the standalone Singular binary (own generator review_gen.py, not common.py).
# usage: python3 review_singular.py p n [n ...]        output -> review_singular.log
# For each n: (A) the n charts b_1..b_(m-1) = 0, b_m = 1 (lam free), plain dp order, original variables,
#             unit ideal  <=>  reduce(1, std(I)) == 0;
#             (B) the weighted-homogeneous ideal J_p itself in wp(3,5,..,2n+1,2): dim, vdim, top weight of the quotient.
# Positive controls (must report a solution):
#   P1 (n as given): planted solution.  Choose beta0, U0 (U0(0) = 1), define V0 by (II) and
#      D = U0 V0 - 1 + beta0^2 + r beta0^4, so (U0, V0, beta0) solves (I)+D(r), (II).  D_j enters with lam^(j+1),
#      which keeps the family weighted homogeneous; chart 1 must then be a proper ideal and J_p must have dim 1.
#   P2 (n = 1): constants c1 = -121/3, c2 = -88/3 in (II) (notes.md, controls (B)); chart 1 must be proper.
import sys, os, time, subprocess
from sage.all import QQ, GF, PolynomialRing
from review_gen import series, conditions

WD = '/var/tmp/ert-claude/claude-1000/-home-ert-proj-jc2/17d64f8f-1676-4cb5-a2d1-5a03da97701c/scratchpad/sing'
os.makedirs(WD, exist_ok=True)
CAP = '/home/ert/code/prompts/scripts/local-cap.sh'

def singular(text, tag, tmo=120):
    fn = os.path.join(WD, tag + '.sing')
    open(fn, 'w').write(text + '\nquit;\n')
    t0 = time.time()
    pr = subprocess.run(['timeout', str(tmo), CAP, '--mem', '8G', 'Singular', '-q', fn], capture_output=True, text=True)
    dt = time.time() - t0
    res = [l[7:] for l in pr.stdout.splitlines() if l.startswith('RESULT ')]
    return (res if pr.returncode == 0 else ['FAILED rc=%d %s' % (pr.returncode, pr.stderr[-200:])]), dt

def chart_polys(n, m, F, gens):
    R = gens[0].parent()
    names = ['b%d' % i for i in range(m + 1, n + 1)] + ['lam']
    Rm = PolynomialRing(F, names)
    img = [Rm(0)] * (m - 1) + [Rm(1)] + list(Rm.gens())
    phi = R.hom(img, Rm)
    return names, [phi(f) for f in gens]

def chart_test(n, m, p, gens, tag):
    names, polys = chart_polys(n, m, GF(p), gens)
    txt = 'ring R = %d,(%s),dp;\nideal I = %s;\nideal G = std(I);\n' % (p, ','.join(names), ',\n'.join(str(f) for f in polys))
    txt += 'print("RESULT unit=" + string(reduce(poly(1), G) == 0) + " dim=" + string(dim(G)) + " size=" + string(size(G)));'
    return singular(txt, tag)

def hom_test(n, p, gens, tag):
    names = ['b%d' % i for i in range(1, n + 1)] + ['lam']
    w = [2 * i + 1 for i in range(1, n + 1)] + [2]
    txt = 'ring R = %d,(%s),wp(%s);\nideal I = %s;\nideal G = std(I);\nint d = dim(G);\n' % (
        p, ','.join(names), ','.join(map(str, w)), ',\n'.join(str(f) for f in gens))
    txt += 'int v = -1; int top = -1; int i;\nif (d == 0) { v = vdim(G); ideal K = kbase(G); for (i = 1; i <= size(K); i++) { if (deg(K[i]) > top) { top = deg(K[i]); } } }\n'
    txt += 'print("RESULT dim=" + string(d) + " vdim=" + string(v) + " top_weight_of_quotient=" + string(top));'
    return singular(txt, tag)

def planted(n):
    T = PolynomialRing(QQ, 'r'); r = T.gen()
    b0 = [1, 2, -1, 3, -2, 1, 2][:n]                     # b0_1 = 1, so the planted point lies in chart 1 with lam = 1
    beta0 = sum(b0[i - 1] * r**i for i in range(1, n + 1))
    U0 = 1 - 3 * r + sum(((j % 3) - 1) * r**j for j in range(2, 2 * n + 2))
    V0 = (U0 - 2 * r * U0.derivative() - 6 * r * beta0**2 - 1) // (3 * r)
    assert V0 * 3 * r == U0 - 2 * r * U0.derivative() - 6 * r * beta0**2 - 1
    D = U0 * V0 - 1 + beta0**2 + r * beta0**4
    return b0, [D[j] for j in range(D.degree() + 1)]

if __name__ == '__main__':
    p = int(sys.argv[1]); ns = [int(a) for a in sys.argv[2:]]
    F = GF(p)
    for n in ns:
        assert p > 8 * n + 3
        R, gens = conditions(n, F)
        z = {x: 0 for x in R.gens()[:n]}
        print('n=%d p=%d b=0: c_(2n+2) mod p = %s (nonzero: %s)' % (n, p, gens[0].subs(z), gens[0].subs(z) != 0)); sys.stdout.flush()
        tot = 0.0; allunit = True
        for m in range(1, n + 1):
            res, dt = chart_test(n, m, p, gens, 'chart_n%d_m%d' % (n, m)); tot += dt
            allunit = allunit and res == ['unit=1 dim=-1 size=1']
            print('n=%d p=%d chart m=%d: %s (%.1fs)' % (n, p, m, res, dt)); sys.stdout.flush()
        print('n=%d p=%d all charts unit: %s (total %.1fs)' % (n, p, allunit, tot)); sys.stdout.flush()
        res, dt = hom_test(n, p, gens, 'hom_n%d' % n)
        print('n=%d p=%d homogeneous J_p, wp order: %s (%.1fs)' % (n, p, res, dt)); sys.stdout.flush()
        # positive control P1
        b0, D = planted(n)
        Rq, uq = series(n, QQ, delta=D)
        pt = {x: QQ(v) for x, v in zip(Rq.gens(), b0 + [1])}
        print('P1 n=%d planted b0=%s: u_k(b0,1) = 0 over QQ for 2n+2<=k<=4n+2: %s' % (n, b0, all(uq[k].subs(pt) == 0 for k in range(2 * n + 2, 4 * n + 3))))
        Rp, gp = conditions(n, F, delta=D)
        res, dt = chart_test(n, 1, p, gp, 'ctrl_planted_n%d_m1' % n)
        print('P1 n=%d p=%d planted, chart m=1: %s (%.1fs)' % (n, p, res, dt))
        res, dt = hom_test(n, p, gp, 'ctrl_planted_hom_n%d' % n)
        print('P1 n=%d p=%d planted, homogeneous J_p: %s (%.1fs)' % (n, p, res, dt)); sys.stdout.flush()
    # positive control P2
    Rc, gc = conditions(1, F, c1=QQ(-121) / 3, c2=QQ(-88) / 3)
    res, dt = chart_test(1, 1, p, gc, 'ctrl_consts_n1_m1')
    print('P2 n=1 p=%d c1=-121/3, c2=-88/3, chart m=1: %s (%.1fs)' % (p, res, dt))
    Rc, gc = conditions(1, F, c1=3, c2=7)
    res, dt = chart_test(1, 1, p, gc, 'ctrl_c2eq7_n1_m1')
    print('   (for comparison n=1 c1=3, c2=7, chart m=1: %s (%.1fs))' % (res, dt))
