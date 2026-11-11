# Equation (III) alone, solutions of exact degree d over QQ (msolve rational parametrization;
# msolve reconstructs rationals from modular images without a final proof, so this file is
# structural evidence, cross-checked against the exact norms of structure_g_norm.py for d <= 4).
# For each d: number of solutions of exact degree d, the eliminant F_d of g_1 = U'(0) - K'(0),
# its factorization over QQ, and the p-adic valuations of its roots for p = 2, 3.
# usage: python3 structure_g_exact.py dmax workdir [dmin] [threads] [reuse]   (reuse: keep an existing msolve output)
import sys, os, re, ast, subprocess, time
from sage.all import QQ, ZZ, PolynomialRing, catalan_number, factor, binomial
from common import conditions_g
if __name__ == '__main__':
    dmax = int(sys.argv[1]); wd = sys.argv[2]; os.makedirs(wd, exist_ok=True)
    dmin = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    thr = sys.argv[4] if len(sys.argv) > 4 else '1'
    reuse = len(sys.argv) > 5
CAP = '/home/ert/code/prompts/scripts/local-cap.sh'
P = PolynomialRing(QQ, 'x'); x = P.gen()

def newton_slopes(f, p):
    """valuations of the roots of f at p, as list of (valuation, number of roots)."""
    pts = [(i, c.valuation(p)) for i, c in enumerate(f.list()) if c != 0]
    hull = []
    for pt in pts:                               # lower convex hull
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (pt[0] - hull[-2][0]) >= (pt[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(pt)
    return [(-QQ(b[1] - a[1]) / (b[0] - a[0]), b[0] - a[0]) for a, b in zip(hull, hull[1:])]

def main():
  for d in range(dmin, dmax + 1):
      t0 = time.time()
      R, w, u, gens = conditions_g(d, QQ, homog=False)
      gens = [f * f.denominator() for f in gens]
      names = ['t'] + ['g%d' % j for j in range(d, 0, -1)]
      fn = os.path.join(wd, 'g_exact_d%d.ms' % d); out = fn[:-3] + '.out'
      open(fn, 'w').write(','.join(names) + '\n0\n' + ',\n'.join(str(f).replace(' ', '') for f in gens) + ',\nt*g%d-1\n' % d)
      if os.path.exists(out) and not reuse: os.remove(out)
      pr = subprocess.CompletedProcess([], 0) if os.path.exists(out) else subprocess.run(['timeout', '560', CAP, '--mem', '12G', 'msolve', '-P', '2', '-t', thr, '-f', fn, '-o', out], capture_output=True, text=True)
      if pr.returncode != 0 or not os.path.exists(out):
          print('d=%d: msolve did not finish (exit code %d: timeout or memory limit) after %.0fs' % (d, pr.returncode, time.time() - t0)); continue
      data = ast.literal_eval(open(out).read().strip().rstrip(':'))
      assert data[0] == 0
      par = data[1]; lin = par[4]
      assert lin == [0] * d + [1], 'parametrizing form is not g_1: %s' % lin
      F = P(par[5][1][0][1])
      fac = F.factor()
      line = 'd=%d: %d solutions of exact degree d (2*Catalan(d-1) = %d; C(2d,d) = %d); eliminant F_d of g_1: degree %d, factor degrees over QQ %s, squarefree %s' % (
          d, par[2], 2 * catalan_number(d - 1), binomial(2 * d, d), F.degree(), sorted(f.degree() for f, e in fac), F.is_squarefree())
      print(line)
      c0 = F(0) / F.leading_coefficient()
      print('   F_d(0)/lc = (%s) / (%s)   [trial division up to 10^6; the last factor of numerator and denominator may be composite]' % (ZZ(c0.numerator()).factor(limit=10**6), ZZ(c0.denominator()).factor(limit=10**6)))
      print('   2-adic valuations of the roots g_1 (valuation, count): %s;  3-adic: %s' % (newton_slopes(F, 2), newton_slopes(F, 3)))
      # U'(0) = -3 - 3 g_1 and K'(0) = -3 - 4 g_1 (coefficient of r in (III) with lam = 1)
      Fu = F((-x - 3) / 3); Fk = F((-x - 3) / 4)
      print("   2-adic valuations of U'(0) = -3 - 3 g_1: %s;  of K'(0) = -3 - 4 g_1: %s" % (newton_slopes(Fu, 2), newton_slopes(Fk, 2)))
      if d <= 3: print('   F_d = %s' % F)
      print('   (%.1fs)' % (time.time() - t0)); sys.stdout.flush()

if __name__ == '__main__':
    main()
