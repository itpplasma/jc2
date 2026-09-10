"""Compute R(y)=Res_x(P_x,P_y) for a sector and dump its y-coefficients."""
import sys, time, json
import sympy as sp
x, y = sp.symbols('x y')


def build(alpha, beta, p):
    A, B = alpha * p, beta * p
    S = B - A
    cols = []
    names = []
    for i in range(A):
        dmax = min(B - 1, i + S)
        cf = [sp.Symbol('c%d_%d' % (i, j)) for j in range(dmax + 1)]
        names += [str(c) for c in cf]
        cols.append(sum(cf[j] * y**j for j in range(dmax + 1)))
    P = x**A * y**B + sum(x**i * cols[i] for i in range(A))
    return A, B, S, P, names, cols


def main(alpha, beta, p, outdir):
    t0 = time.time()
    A, B, S, P, names, cols = build(alpha, beta, p)
    Px = sp.expand(sp.diff(P, x)); Py = sp.expand(sp.diff(P, y))
    t1 = time.time()
    R = sp.resultant(sp.Poly(Px, x), sp.Poly(Py, x))
    t2 = time.time()
    Rp = sp.Poly(sp.expand(R), y)
    t3 = time.time()
    coeffs = {}
    for mon, c in zip(Rp.monoms(), Rp.coeffs()):
        coeffs[mon[0]] = c
    ms = sorted(coeffs)
    print('sector', (alpha, beta, p), 'A=%d B=%d N=%d' % (A, B, len(names)))
    print('R y-degrees %d..%d  (%d coefficients)' % (ms[0], ms[-1], len(ms)))
    print('timings: derivs %.1fs resultant %.1fs expand %.1fs' % (t1 - t0, t2 - t1, t3 - t2))
    for m in ms:
        c = coeffs[m]
        print('  m=%-3d nterms=%-6d  %s' % (m, len(sp.Add.make_args(sp.expand(c))),
              str(sp.factor(c))[:160] if len(str(c)) < 4000 else '(large)'))
    with open('%s/R_%d%d%d.txt' % (outdir, alpha, beta, p), 'w') as f:
        f.write('vars: %s\n' % ','.join(names))
        for m in ms:
            f.write('m=%d\n%s\n' % (m, sp.srepr(coeffs[m])[:0] or str(coeffs[m])))
    return


if __name__ == '__main__':
    a, b, p = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    main(a, b, p, sys.argv[4] if len(sys.argv) > 4 else '.')
