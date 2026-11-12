"""Deformation of the constants: K^2 - K - r = kappa U (r U - r)'  (kappa = 2/3 is (III)).

For rational kappa and small d: all solutions of exact degree d via msolve (rational
parametrization by one coordinate), the roots of the eliminant at PREC bits, every coordinate
from the parametrization, and the relative residual of the equation (reported, so that
inaccurate roots are visible).  k1 = 1 + 2 kappa u1, g1 = u1 - k1, and
2 kappa g1^2 - 1 = (2 kappa - 1) Q with Q = k1^2 - 2 kappa u1^2 (verify_identities.py).
Degree 1: g1 = +-1/sqrt(2 kappa), Q = 0.
Prints per kappa and d: number of solutions, max residual, min over solutions of
|g1| sqrt(2 kappa) - 1 (Conjecture D_kappa: > 0 for d >= 2), min Re Q, max |arg Q|/pi.
usage: python3 kappa_family.py dmax workdir kappas(e.g. 1/4,2/3) [dmin]
"""
import sys, os, ast, subprocess
from sage.all import QQ, PolynomialRing, ComplexField, sqrt, catalan_number

CAP = '/home/ert/code/prompts/scripts/local-cap.sh'
PREC = 1000
CC = ComplexField(PREC)
Px = PolynomialRing(QQ, 'x')


def residuals(U, K, d, kap):
    """coefficients of r^m, m = 1..2d, of K^2 - K - r - kap U (rU - r)'"""
    out = []
    for m in range(1, 2 * d + 1):
        K2 = sum(K[i] * K[m - i] for i in range(max(0, m - d), min(m, d) + 1))
        UW = sum(U[i] * (m - i + 1) * U[m - i] for i in range(max(0, m - d), min(m - 1, d) + 1))
        out.append(K2 - (K[m] if m <= d else 0) - (1 if m == 1 else 0) - kap * UW)
    return out


def system(d, kap):
    """Variables t, k_d..k_2, u_d..u_1; k_1 = 1 + 2 kap u_1 (coefficient of r)."""
    names = ['t'] + ['k%d' % j for j in range(d, 1, -1)] + ['u%d' % j for j in range(d, 0, -1)]
    R = PolynomialRing(QQ, names)
    v = dict(zip(names, R.gens()))
    U = [R(1)] + [v['u%d' % j] for j in range(1, d + 1)]
    K = [R(1), 1 + 2 * kap * v['u1']] + [v['k%d' % j] for j in range(2, d + 1)]
    eqs = [R(e * e.denominator()) for e in residuals(U, K, d, kap)[1:]]
    eqs.append(v['t'] * U[d] - 1)
    return names, eqs


def solutions(d, kap, wd):
    names, eqs = system(d, kap)
    tag = 'k%s_%s_d%d' % (kap.numerator(), kap.denominator(), d)
    fn = os.path.join(wd, tag + '.ms'); out = fn[:-3] + '.out'
    open(fn, 'w').write(','.join(names) + '\n0\n' + ',\n'.join(str(f).replace(' ', '') for f in eqs) + '\n')
    if os.path.exists(out):
        os.remove(out)
    pr = subprocess.run(['timeout', '115', CAP, '--mem', '4G', 'msolve', '-P', '2', '-t', '2', '-f', fn, '-o', out],
                        capture_output=True, text=True)
    if pr.returncode != 0 or not os.path.exists(out):
        return None, 'msolve did not finish'
    data = ast.literal_eval(open(out).read().strip().rstrip(':'))
    par = data[1]
    names = par[3]          # msolve may reorder the variables; it parametrizes by the last one
    if data[0] != 0 or par[4] != [0] * (len(names) - 1) + [1]:
        return None, 'no parametrization by a coordinate'
    f = Px(par[5][1][0][1]); den = Px(par[5][1][1][1])
    nums = [(Px(n[0][1]), QQ(n[1])) for n in par[5][1][2]]
    rows = []
    for x, e in f.roots(CC):
        vals = {names[-1]: x}
        for (num, c), nm in zip(nums, names[:-1]):
            vals[nm] = -num(x) / (c * den(x))
        U = [CC(1)] + [vals['u%d' % j] for j in range(1, d + 1)]
        K = [CC(1), 1 + 2 * kap * U[1]] + [vals['k%d' % j] for j in range(2, d + 1)]
        scale = max([abs(z) for z in U + K] + [1])
        res = max(abs(z) for z in residuals(U, K, d, kap)) / scale ** 2
        rows.append((U, K, res))
    return rows, None


if __name__ == '__main__':
    dmax = int(sys.argv[1]); wd = sys.argv[2]; os.makedirs(wd, exist_ok=True)
    kappas = [QQ(x) for x in sys.argv[3].split(',')]
    dmin = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    for kap in kappas:
        for d in range(dmin, dmax + 1):
            rows, err = solutions(d, kap, wd)
            if rows is None:
                print('kappa=%5s d=%d  %s' % (kap, d, err)); sys.stdout.flush(); continue
            s2k = sqrt(CC(2 * kap))
            g1 = [U[1] - K[1] for U, K, _ in rows]
            Q = [K[1] ** 2 - 2 * kap * U[1] ** 2 for U, K, _ in rows]
            print('kappa=%5s d=%d  #sol %3d (2Cat %3d)  max res %.0e  min(|g1|sqrt(2k)-1) %+.4e  min Re Q %+.4e  max|arg Q|/pi %.3f' % (
                kap, d, len(rows), 2 * catalan_number(d - 1), max(r[2] for r in rows),
                min(abs(g) * s2k - 1 for g in g1), min(q.real() for q in Q),
                max(abs(q.arg()) for q in Q) / CC.pi()))
            sys.stdout.flush()
