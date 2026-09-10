"""For a sector: compute R(y)=Res_x(P_x,P_y), then emit a Singular script that,
for a chosen k, saturates the ideal (R_m : m != k) by R_k and computes the
minimal associated primes.  The good locus (off y=0) is the union over k of
V(R_m, m!=k) \ V(R_k); condition (I) on the line y=0 is handled separately.
"""
import sys, time
import sympy as sp
x, y = sp.symbols('x y')


def build(alpha, beta, p):
    A, B = alpha * p, beta * p
    S = B - A
    cols, names = [], []
    for i in range(A):
        dmax = min(B - 1, i + S)
        cf = [sp.Symbol('c%d_%d' % (i, j)) for j in range(dmax + 1)]
        names += [str(c) for c in cf]
        cols.append(sum(cf[j] * y**j for j in range(dmax + 1)))
    P = x**A * y**B + sum(x**i * cols[i] for i in range(A))
    return A, B, S, P, names, cols


def Rcoeffs(alpha, beta, p):
    A, B, S, P, names, cols = build(alpha, beta, p)
    Px = sp.expand(sp.diff(P, x)); Py = sp.expand(sp.diff(P, y))
    R = sp.Poly(sp.expand(sp.resultant(sp.Poly(Px, x), sp.Poly(Py, x))), y)
    co = {m[0]: c for m, c in zip(R.monoms(), R.coeffs())}
    return A, B, names, co, Px, Py


def sing(e):
    return str(e).replace('**', '^')


def emit(alpha, beta, p, k, out, extra=(), extranz=()):
    A, B, names, co, Px, Py = Rcoeffs(alpha, beta, p)
    ms = sorted(co)
    L = ['LIB "primdec.lib";', 'option(redSB);',
         'ring RR = 0,(%s),dp;' % ','.join(names)]
    gens = ['(%s)' % sing(co[m]) for m in ms if m != k] + ['(%s)' % sing(e) for e in extra]
    L.append('ideal J = %s;' % ','.join(gens))
    L.append('poly h = %s;' % sing(co[k]))
    for i, e in enumerate(extranz):
        L.append('poly hx%d = %s;' % (i, sing(e)))
    L.append('list ss = sat(J,h);')
    L.append('ideal Js = ss[1];')
    for i in range(len(extranz)):
        L.append('ss = sat(Js,hx%d);' % i)
        L.append('Js = ss[1];')
    L.append('"SATDIM: "+string(dim(std(Js)));')
    L.append('list pr = minAssGTZ(Js);')
    L.append('"NPRIMES: "+string(size(pr));')
    L.append('int i;')
    L.append('for(i=1;i<=size(pr);i++){ "=== PRIME "+string(i)+" dim "+string(dim(std(pr[i]))); pr[i]; }')
    L.append('"DONE"; exit;')
    open(out, 'w').write('\n'.join(L) + '\n')
    print('wrote %s : k=%d, %d equations, %d vars' % (out, k, len(gens), len(names)))


if __name__ == '__main__':
    a, b, p, k, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    emit(a, b, p, k, out)
