"""Series A (first member (64,48)): compute the pencil of class F explicitly.
Polynomials of degree <=16 with pole order <= r_j on the 15 boundary curves."""
import sys
import sympy as sp
x, y, t, w, e, th = sp.symbols('x y t w e th')

def run(a2, a3):
    mons = [(i, j) for i in range(17) for j in range(17 - i)
            if i <= 12 and i - j <= 8 and j <= 4 and i - j >= -1 and i - 2*j >= -2
            and i - 3*j >= -3 and i - 4*j >= -4]
    rows = []
    def cond(sub, var, par, bound, series=None):
        # coefficients of var^k par^l with k < bound must vanish
        table = {}
        for n, (i, j) in enumerate(mons):
            ex = sp.expand(sub(i, j))
            for term, cf in sp.Poly(ex * var**200, var, par).terms():
                k = term[0] - 200
                if k < bound:
                    table.setdefault((k, term[1]), {})[n] = cf
        for key, d in table.items():
            row = [0] * len(mons)
            for n, cf in d.items():
                row[n] = cf
            rows.append(row)
    # Efree2: x=1/t, y=a2 t + w t^2, order >= -4
    cond(lambda i, j: t**(-i) * (a2*t + w*t**2)**j, t, w, -4)
    # D~ = T(1,1): y = a2 t + a3 t^2 + w t^3, order >= 0
    cond(lambda i, j: t**(-i) * (a2*t + a3*t**2 + w*t**3)**j, t, w, 0)
    # Z(a,b): x=e^a, y = e^(-4a)/(1+th e^b), order >= -r
    for (a, b, r) in [(1, 1, 1), (1, 2, 0), (2, 3, 0), (3, 4, 0), (4, 5, 1)]:
        def sub(i, j, a=a, b=b, r=r):
            base = a * (i - 4 * j)
            out = 0
            k = 0
            while base + b * k < -r:
                out += sp.binomial(-j, k) * th**k * e**(base + b * k)
                k += 1
            return out
        cond(sub, e, th, -r)
    M = sp.Matrix(rows) if rows else sp.zeros(1, len(mons))
    ns = M.nullspace()
    print(f'alpha=({a2},{a3}): monomials {len(mons)}, conditions {M.shape[0]}, dim of the space = {len(ns)}')
    polys = [sp.expand(sum(v[n] * x**i * y**j for n, (i, j) in enumerate(mons))) for v in ns]
    for f in polys:
        if sp.total_degree(f) > 0:
            f = sp.expand(f / sp.Poly(f, x, y).LC())
            print('  rho =', sp.factor(f) if len(sp.factor_list(f)[1]) > 1 else f)
            return f
    return None

if __name__ == '__main__':
    for a2, a3 in [(0, 1), (2, 5), (0, 0)]:
        f = run(sp.Integer(a2), sp.Integer(a3))
        if f is not None:
            c = sp.Rational(3, 7)
            open(f'rhoA_{a2}_{a3}.mpl', 'w').write(
                'with(algcurves):\nf := ' + str(f - c).replace('**', '^') + ':\n'
                'printf("alpha=(%d,%d): irreducible=%a genus=%d degree=%d\\n", '
                f'{a2}, {a3}, evalb(nops(factors(f)[2])=1), genus(f,x,y), degree(f,{{x,y}}));\n')
